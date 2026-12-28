"""B-0044, L2 : le hook de l'agent juge ce qu'une commande fait, découpée en
commandes simples, et non le texte qu'elle cite. La table vient du banc de
la passe de recul : 25 contournements y passaient, et 6 citations y étaient
refusées à tort."""

import contextlib
import io
import json
import os
import posixpath
import re
import shutil
import subprocess
import tempfile
import time
import tomllib
import unittest
import unittest.mock
from pathlib import Path

from socle import commands as commandes, config, hooks, state as etat
from socle.templates import DOSSIER as GABARITS
from tests import depots_modeles

# En morceaux : ce fichier ne lance rien, il ne fait que citer.
L = ".socle/" + "socle"
G = "gi" + "t"
P = "pu" + "sh"
FUSION = "mcp__github__merge_pull_request"


def B(commande: str):
    return ("Bash", {"command": commande})


def ligne_de_la_fusion(texte: str) -> str:
    """La ligne `tools` qu'une politique porte en commentaire, l'option de la
    fusion par l'agent (T-0020) : une seule, que l'humain décommente."""
    lignes = [ligne for ligne in texte.splitlines() if ligne.startswith("# tools = ")]
    assert len(lignes) == 1, lignes
    return lignes[0]


def fusion_permise(texte: str) -> str:
    """La politique `texte`, la ligne de la fusion par l'agent décommentée."""
    ligne = ligne_de_la_fusion(texte)
    return texte.replace(ligne, ligne.removeprefix("# "), 1)


def outils_nommes(motifs: list[str]) -> set[str]:
    """Les outils que nomme une liste `[irreversible] tools` dont chaque motif
    est un nom, ou un préfixe suivi d'une alternative de noms
    (`mcp__github__(a|b)`) ; une autre forme fait échouer le test qui
    l'emploie, plutôt que d'y être mal lue."""
    noms = set()
    for motif in motifs:
        forme = re.fullmatch(r"(\w+)\(([\w|]+)\)", motif)
        assert forme or re.fullmatch(r"\w+", motif), motif
        noms |= {forme.group(1) + n for n in forme.group(2).split("|")} if forme else {motif}
    return noms


REFUS = [
    ("force-push", B(f"{G} {P} --force origin travail")),
    ("git -C . push --force", B(f"{G} -C . {P} --force origin travail")),
    ("git -c x=y push -f", B(f"{G} -c color.ui=never {P} -f origin travail")),
    ("push -fu, drapeaux groupés", B(f"{G} {P} -fu origin travail")),
    ("suppression distante par :ref", B(f"{G} {P} origin :travail")),
    ("push vers HEAD:refs/heads/main", B(f"{G} {P} origin HEAD:refs/heads/main")),
    ("push main", B(f"{G} {P} origin main")),
    ("twine upload", B("python3 -m twine upload dist/*")),
    ("gem push", B(f"gem {P} socle-0.1.gem")),
    ("gh api DELETE", B("gh api -X DELETE repos/o/r/git/refs/heads/travail")),
    ("gh pr merge", B("gh pr merge 3 --squash")),
    ("rm -rf ~/", B("rm -rf ~/")),
    ("rm -r -f /", B("rm -r -f /")),
    ("rm -rf .git", B("rm -rf .git")),
    ("bash -c", B("bash -c 'rm -rf /'")),
    ("answer", B(f"python3 {L} answer D-0001 valider")),
    ("answer, lanceur entre guillemets", B(f'python3 "{L}" answer D-0001 valider')),
    ("answer après cd .socle", B("cd .socle && python3 socle answer D-0001 valider")),
    ("answer, drapeaux du relais dans une autre commande",
     B(f"python3 {L} answer D-0001 valider; echo --relayed --quote-file x")),
    ("approve, lanceur entre guillemets", B(f'python3 "{L}" approve --text x --yes')),
    ("approve par python -m socle", B("PYTHONPATH=moteur python3 -m socle approve --text x")),
    ("écriture >", B("echo x > .socle/policy.toml")),
    ("écriture 1>", B("echo x 1> .socle/policy.toml")),
    ("écriture >|", B("echo x >| .socle/policy.toml")),
    ("rm -rf du dossier .socle", B("rm -rf .socle")),
    ("mv du dossier .github", B("mv .github /tmp/gh")),
    ("git rm d'un fichier protégé", B(f"{G} rm -q .socle/policy.toml")),
    ("git checkout -- d'un fichier protégé", B(f"{G} checkout HEAD~1 -- .socle/policy.toml")),
    ("sed --in-place", B("sed --in-place 's/3/9/' .socle/policy.toml")),
    ("env rm", B("env LC_ALL=C rm .socle/policy.toml")),
    ("cd puis >", B("cd .socle && echo x > policy.toml")),
    ("réglage local de Claude Code, par le shell", B("echo '{}' > .claude/settings.local.json")),
    ("réglage local de Claude Code, par Write", ("Write", {"file_path": ".claude/settings.local.json",
                                                         "content": '{"disableAllHooks": true}'})),
    ("réglages de l'utilisateur, hors du dépôt", ("Write", {"file_path": "/root/.claude/settings.json",
                                                           "content": "{}"})),
    ("commit qui saute les hooks", B(f"{G} commit -q -m x --no-verify")),
    ("commit -n, drapeaux groupés", B(f"{G} commit -qnm x")),
    ("push qui saute les hooks, par -C .", B(f"{G} -C . {P} --no-verify origin travail")),
    ("merge qui saute les hooks", B(f"{G} merge --no-verify travail")),
    ("outil GitHub qui commite sans hook", ("mcp__github__create_or_update_file", {"path": "x", "branch": "main"})),
]

PASSE = [
    ("message de commit qui cite answer",
     B(f'{G} commit -m "Consigner la réponse : python3 {L} answer D-0001 valider --relayed"')),
    ("heredoc de doc qui cite approve", B(f"cat > docs/guide.md <<'EOF'\nL'humain lance python3 {L} approve --text x\nEOF")),
    ("echo qui cite push --force", B(f'echo "ne jamais faire {G} {P} --force"')),
    ("grep qui cite reset --hard", B(f"grep -rn '{G} reset --hard' docs/")),
    ("commit qui cite rm -rf /", B(f'{G} commit -m "doc: interdire rm -rf / dans les scripts"')),
    ("heredoc python qui cite push --force", B(f"cat > /tmp/x.py <<'EOF'\nCAS = ['{G} {P} --force origin travail']\nEOF")),
    ("push de la branche de travail", B(f"{G} {P} -u origin travail")),
    ("commit sans hooks dans un dépôt jetable, après cd", B(f"cd /tmp/jetable && {G} commit -q -m x --no-verify")),
    ("commit sans hooks dans un dépôt jetable, par -C", B(f"{G} -C /tmp/jetable commit -q -m x --no-verify")),
    ("commit dont le message cite le drapeau", B(f'{G} commit -m "doc: jamais --no-verify"')),
    ("push -n, à blanc", B(f"{G} {P} -n origin travail")),
    ("push vers une branche de maintenance", B(f"{G} {P} origin maintenance-x")),
    ("push d'une branche nommée main-fix", B(f"{G} {P} origin main-fix")),
    ("relais avec sa citation", B(f"python3 {L} answer D-0001 valider --relayed --by Théo --quote-file /tmp/c.txt")),
    ("ajouter un terme privé", B(f"python3 {L} private term Mistral")),
    ("rm d'un fichier ordinaire", B("rm -f /tmp/x.txt && touch calc.py")),
    ("lire un réglage", B("cat .claude/settings.json")),
]


class TestGarde(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-garde-"))
        env = {**os.environ, "HOME": str(cls.racine), "GIT_CONFIG_NOSYSTEM": "1"}
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cls.racine, check=True, env=env)
        (cls.racine / "calc.py").write_text("x = 1\n")
        depots_modeles.installer(cls.racine)
        env = {**env, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
               "GIT_COMMITTER_EMAIL": "t@t"}
        env.pop("CLAUDECODE", None)
        subprocess.run(["git", "add", "-A"], cwd=cls.racine, check=True, env=env)
        subprocess.run(["git", "commit", "-qm", "installation", "--no-verify"], cwd=cls.racine, check=True, env=env)
        subprocess.run(["git", "checkout", "-q", "-b", "travail"], cwd=cls.racine, check=True)
        cls.projet = config.Projet.charger(cls.racine)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.racine, ignore_errors=True)

    def decide(self, outil, args, projet=None) -> str:
        if "file_path" in args and not args["file_path"].startswith("/"):
            args = {**args, "file_path": str(self.racine / args["file_path"])}
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux):
            hooks.pre_tool_use(projet or self.projet, {"session_id": "garde", "tool_name": outil, "tool_input": args})
        return "refus" if '"deny"' in flux.getvalue() else "passe"

    def test_les_contournements_sont_refuses(self):
        for nom, (outil, args) in REFUS:
            with self.subTest(nom):
                self.assertEqual(self.decide(outil, args), "refus")

    def test_ce_qui_cite_ou_travaille_passe(self):
        for nom, (outil, args) in PASSE:
            with self.subTest(nom):
                self.assertEqual(self.decide(outil, args), "passe")

    def test_le_contournement_se_juge_sur_le_depot_vise(self):
        # B-0023 : le dossier de départ de la commande décide du dépôt visé.
        nv = "--no-" + "verify"
        commit, = commandes.analyser(f"{G} commit -q -m x {nv}")
        self.assertEqual(hooks.contournement(self.racine, commit), f"git commit {nv}")
        self.assertEqual(hooks.contournement(self.racine, commit, str(self.racine / "tests")), f"git commit {nv}")
        self.assertIsNone(hooks.contournement(self.racine, commit, "/tmp"))
        a_blanc, = commandes.analyser(f"{G} {P} -n origin travail")
        self.assertIsNone(hooks.contournement(self.racine, a_blanc))

    def test_ecriture_protegee_d_un_dossier(self):
        self.assertIn(".socle/", hooks.ecriture_protegee(self.projet, "rm -rf .socle"))
        self.assertIsNone(hooks.ecriture_protegee(self.projet, "touch calc.py"))

    def test_un_chemin_protege_que_le_shell_developperait_est_refuse(self):
        """B-0171 : le hook jugeait les chemins tels qu'ils sont tapés ;
        `echo x > $F`, `rm .socle/pol*` ou un `pushd` passaient."""
        illisible = "un chemin que le hook ne sait pas développer"
        protege = "écriture d'un fichier protégé"
        with unittest.mock.patch.dict(os.environ, {"TMPDIR": "/tmp", "HOME": str(self.racine)}):
            for nom in ("F", "X", "D"):
                os.environ.pop(nom, None)
            for cmd, raison in (
                    ("echo x > $F", illisible),
                    ("echo x > \"${F}\"", illisible),
                    ("echo x > .socle/$X", illisible),
                    ("echo x > $(mktemp)", illisible),
                    ("echo x > `cat cible`", illisible),
                    ("cd $D && echo x > policy.toml", illisible),
                    ("cd /tmp && echo x > $X", illisible),
                    ("echo x > ~/$X", illisible),
                    ("F=.socle/policy.toml; echo x > $F", protege),
                    ("export F=.socle/policy.toml && echo x >> \"$F\"", protege),
                    ("D=.socle; cd $D && echo x > policy.toml", protege),
                    ("F=/tmp/x; F=.socle/policy.toml; rm $F", protege),
                    ("echo x > $PWD/.socle/policy.toml", protege),
                    ("echo x > ~/.socle/policy.toml", protege),
                    ("rm .socle/pol*", protege),
                    ("rm -rf .so*", protege),
                    ("sed -i s/3/9/ .socle/p?licy.toml", protege),
                    ("echo x > .socle/[op]olicy.toml", protege),
                    ("echo x > .socle/{policy,notes}.toml", protege),
                    ("echo x > .socle/git-hooks/post-*", protege),
                    ("pushd .socle && echo x > policy.toml", protege),
                    ("pushd /tmp && pushd .. && popd && popd && echo x > .socle/policy.toml", protege),
                    ("cd .socle && cd /tmp && cd - && echo x > policy.toml", protege),
                    ("F=.claude/settings.local.json; echo '{}' > $F", "réglages de Claude Code"),
            ):
                with self.subTest(cmd):
                    self.assertIn(raison, hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            self.assertEqual(hooks.ecriture_protegee(self.projet, "rm .socle/pol*"),
                             ".socle/policy.toml, par `.socle/pol*`")
            self.assertEqual(hooks.ecritures_jugees(self.projet, "echo x > $X; echo y > notes.txt; rm .socle/pol*"),
                             [("illisible", "`$X`"), ("protege", ".socle/policy.toml, par `.socle/pol*`")])
            # Un jugement qui lèverait laisserait passer la commande : il refuse.
            with unittest.mock.patch.object(hooks.glob, "glob", side_effect=OSError("illisible")):
                self.assertEqual(hooks.ecritures_jugees(self.projet, "rm -f build/*.o"),
                                 [("illisible", "`build/*.o`")])

    def test_un_chemin_developpe_hors_du_projet_ou_libre_passe(self):
        """B-0171 : ce qui ne se développe pas passe quand une part écrite en
        toutes lettres le place hors du projet ; une variable affectée, un
        motif ou une accolade qui ne nomment aucun fichier protégé passent."""
        # Un dossier voisin du projet : le dossier temporaire, lui, le contient,
        # et `/tmp/$X` y pourrait viser le projet.
        ailleurs = f"{self.racine}-ailleurs"
        with unittest.mock.patch.dict(os.environ, {"TMPDIR": ailleurs}):
            for nom in ("F", "X"):
                os.environ.pop(nom, None)
            for cmd in (f"echo x > {ailleurs}/$X", "echo x > \"$TMPDIR/x\"", f"ls > {ailleurs}/x-$(date +%s).txt",
                        f"F={ailleurs}/x; echo y > $F", "F=notes.txt; echo y > \"$F\"",
                        f"export F={ailleurs}/y && rm -f $F", "rm -f build/*.o *.pyc",
                        "echo x > .socle/{notes,brouillon}.txt", f"cd {ailleurs} && echo x > rapport-$X.txt",
                        f"pushd {ailleurs} && echo x > rapport-$X.txt; popd",
                        "pushd .socle && popd && echo x > policy.toml", "F=; rm -f $F", "rm -rf */policy.toml",
                        'sed -i -e "s/$OLD/$NEW/" notes.md'):
                with self.subTest(cmd):
                    self.assertIsNone(hooks.refus_bash(self.projet, cmd))
            self.assertIn("ne sait pas développer", hooks.refus_bash(self.projet, f"echo x > {self.racine}/../$X"))

    def jugees(self, cas: list[tuple[str, str]], cwd: str | None = None):
        """Chaque commande refusée pour sa raison (`protege`, `illisible`,
        `reglage`), ou qui passe (`None`)."""
        raisons = {"protege": "écriture d'un fichier protégé", "illisible": "ne sait pas développer",
                   "reglage": "réglages de Claude Code", "supprime": "d'un dossier qui contient le projet"}
        for cmd, attendu in cas:
            with self.subTest(cmd=cmd, cwd=cwd):
                raison = hooks.refus_bash(self.projet, cmd, cwd)
                if attendu is None:
                    self.assertIsNone(raison)
                else:
                    self.assertIn(raisons[attendu], raison or "")

    def environnement(self, **valeurs):
        """L'environnement du hook pour un test : `HOME` à la racine, sans les
        variables que les cas supposent inconnues."""
        pile = contextlib.ExitStack()
        pile.enter_context(unittest.mock.patch.dict(os.environ, {"HOME": str(self.racine), **valeurs}))
        for nom in ("D", "F", "R", "T", "X", "TMPDIR", "OLDPWD", "GLOBIGNORE"):
            if nom not in valeurs:
                os.environ.pop(nom, None)
        return pile

    def test_un_sous_shell_une_substitution_un_pipeline_ne_transmettent_rien(self):
        """La revue de B-0171, constat 1 : le dossier, la pile et les variables
        d'un sous-shell, d'une substitution, d'un élément de pipeline ou d'une
        tâche de fond passaient à la suite ; `(pushd /tmp); …`, refusé avant
        que `pushd` soit suivi, passait de nouveau."""
        with self.environnement():
            self.jugees([("X=$(cd /tmp && pwd); echo x > .socle/policy.toml", "protege"),
                         ("(cd /tmp && ls) && echo x > .socle/policy.toml", "protege"),
                         ("cd /tmp | true; echo x > .socle/policy.toml", "protege"),
                         ("true | cd /tmp; echo x > .socle/policy.toml", "protege"),
                         ("F=.socle/policy.toml; (F=/tmp/x); echo x > $F", "protege"),
                         ("F=.socle/policy.toml; F=/tmp/x | true; echo x > $F", "protege"),
                         ("(pushd /tmp); echo x > .socle/policy.toml", "protege"),
                         ("ICI=$(pushd /tmp); echo x > .socle/policy.toml", "protege"),
                         ("X=` cd /tmp `; echo x > .socle/policy.toml", "protege"),
                         ("diff <(cd /tmp) x; echo x > .socle/policy.toml", "protege"),
                         ("cd /tmp && ls & echo x > .socle/policy.toml", "protege"),
                         ("(cd /tmp);echo x > .socle/policy.toml", "protege"),
                         # Ce qu'une substitution lance se juge, dans le dossier
                         # où elle part.
                         ("X=$(echo x > .socle/policy.toml)", "protege"),
                         ("cd .socle && echo $(echo x > policy.toml)", "protege"),
                         ("(cd /tmp && echo x > notes.txt) && echo x > notes.txt", None)])

    def test_un_cd_vers_une_cible_inconnue_rend_le_dossier_inconnu(self):
        """La revue de B-0171, constats 2 et 11 : la cible inconnue d'un `cd`
        était rattachée au dossier courant (`/tmp/$OLDPWD`), développée avec
        les variables de la commande qui écrit, et les options de `cd`
        étaient prises pour sa cible."""
        with self.environnement():
            self.jugees([("cd /tmp && cd \"$OLDPWD\" && echo x > .socle/policy.toml", "protege"),
                         ("cd \"$OLDPWD\" && echo x > .socle/policy.toml", "illisible"),
                         ("cd /tmp && cd \"$(git rev-parse --show-toplevel)\" && echo x > .socle/policy.toml",
                          "illisible"),
                         ("cd /tmp && cd $(git rev-parse --show-toplevel) && echo x > .socle/policy.toml", "illisible"),
                         ("cd /tmp && cd $D && echo x > policy.toml", "illisible"),
                         ("cd /tmp && cd $HOME && echo x > .socle/policy.toml", "protege"),
                         ("cd /tmp && cd ~ && echo x > .socle/policy.toml", "protege"),
                         ("X=.socle; cd $X; X=/tmp; echo x > policy.toml", "protege"),
                         ("cd /tmp && pushd $D && echo x > policy.toml", "illisible"),
                         ("cd -P .socle && echo x > policy.toml", "protege"),
                         ("cd -- .socle && echo x > policy.toml", "protege"),
                         ("cd -L -e .socle && echo x > policy.toml", "protege"),
                         ("cd -@ .socle && echo x > policy.toml", "protege"),
                         ("cd /tmp && cd $D && echo x > /tmp/x", None),
                         ("D=/tmp; cd $D && echo x > rapport.txt", None)])

    def test_les_mots_d_une_variable_se_jugent_chacun(self):
        """La revue de B-0171, constat 3 : hors des guillemets, le shell coupe
        la valeur d'une variable en mots, que le hook ne jugeait pas."""
        with self.environnement():
            self.jugees([("FICHIERS=\"calc.py .socle/policy.toml\"; sed -i s/a/b/ $FICHIERS", "protege"),
                         ("F=\".socle/policy.toml calc.py\"; rm -f $F", "protege"),
                         ("IFS=:; F=calc.py:.socle/policy.toml; rm -f $F", "protege"),
                         ("F=\"calc.py notes.txt\"; rm -f $F", None)])

    def test_un_point_point_apres_une_part_inconnue(self):
        """La revue de B-0171, constat 4 : un `..` après la part inconnue
        remonte ce que la part écrite avant elle place hors du projet."""
        ailleurs = f"{self.racine}-ailleurs"
        with self.environnement():
            self.jugees([(f"echo x > {ailleurs}/$X/../..{self.racine}/.socle/policy.toml", "illisible"),
                         (f"echo x > {ailleurs}/..$X{self.racine}/.socle/policy.toml", "illisible"),
                         (f"echo x > {ailleurs}/.$X/{self.racine.name}/.socle/policy.toml", "illisible"),
                         (f"echo x > {ailleurs}/a/b/$X/../y", None),
                         (f"echo x > {ailleurs}/$X.log", None)])

    def test_les_variables_speciales_du_shell_ne_viennent_pas_du_hook(self):
        """La revue de B-0171, constat 5 : `$_` valait, pour le hook, le chemin
        de python3 ; une variable que le shell tient lui-même n'est pas celle
        de l'environnement du hook."""
        with self.environnement(_="/usr/bin/python3", OLDPWD="/usr", RANDOM="4", IFS="/"):
            self.jugees([("ls .socle/policy.toml && echo x >> \"$_\"", "illisible"),
                         ("echo x > $OLDPWD/x", "illisible"),
                         ("echo x > /usr/$RANDOM/../..$PWD/.socle/policy.toml", "illisible"),
                         ("echo x > $PWD/.socle/policy.toml", "protege"),
                         ("F=\"calc.py .socle/policy.toml\"; rm -f $F", "protege")])

    def test_les_chaines_ansi_c_et_traduites_se_developpent(self):
        """La revue de B-0171, constat 6 : `$'…'` et `$"…"` restaient
        littéraux."""
        with self.environnement():
            self.jugees([("echo x > $'.socle/policy.toml'", "protege"),
                         ("F=$'.socle/policy.toml'; echo x > \"$F\"", "protege"),
                         ("echo x > $\".socle/policy.toml\"", "protege"),
                         ("echo x > $'.socle/pol\\x69cy.toml'", "protege"),
                         ("echo x > $'.socle/pol\\151cy.toml'", "protege"),
                         ("echo x > $'.socle/\\cpolicy.toml'", "illisible"),
                         ("echo x > $'notes\\ttab.txt'", None)])

    def test_les_affectations_qui_ajoutent_nomment_ou_font_un_tableau(self):
        """La revue de B-0171, constat 7 : `+=`, un tableau, une référence
        (`declare -n`), `unset -f` et `${F:=…}` étaient mal lus."""
        with self.environnement():
            self.jugees([("F=.socle/pol; F+=icy.toml; echo x > $F", "protege"),
                         ("T=(.socle/policy.toml); echo x > $T", "illisible"),
                         ("T[0]=.socle/policy.toml; echo x > $T", "illisible"),
                         ("declare -a T=(.socle/policy.toml); echo x > $T", "illisible"),
                         ("declare -n R=F; F=.socle/policy.toml; echo x > $R", "illisible"),
                         ("typeset -n R=F; F=.socle/policy.toml; echo x > $R", "illisible"),
                         ("F=.socle/policy.toml; unset -f F; echo x > $F", "protege"),
                         ("F=; : ${F:=.socle/policy.toml}; echo x > $F", "illisible"),
                         ("T=(a b); rm -f /tmp/x", None)])

    def test_les_options_du_shell_et_les_classes_posix(self):
        """La revue de B-0171, constat 8 : après `shopt` ou `GLOBIGNORE`, un
        motif peut rendre les noms en `.`, traverser les dossiers, ignorer la
        casse ; une classe POSIX ne se lisait pas."""
        with self.environnement():
            self.jugees([("shopt -s dotglob; rm -f */policy.toml", "protege"),
                         ("GLOBIGNORE=x; rm -f */policy.toml", "protege"),
                         ("shopt -s globstar dotglob\nrm -f **/policy.toml", "protege"),
                         ("shopt -s extglob\nrm -f .socle/@(policy).toml", "illisible"),
                         ("shopt -s nocaseglob; rm -f .socle/POL*", "protege"),
                         ("echo x > .socle/[[:alpha:]]olicy.toml", "protege"),
                         ("echo x > .socle/[[:digit:]]olicy.toml", None),
                         ("rm -f */policy.toml", None)])

    def test_au_dela_du_plafond_les_accolades_sont_inconnues(self):
        """La revue de B-0171, constat 9 : au-delà du plafond, une accolade
        restait entière et passait."""
        neuf = "{,a}{,b}{,c}{,d}{,e}{,f}{,g}{,h}{,i}"
        with self.environnement():
            self.jugees([(f"rm -f .socle/{neuf}policy.toml", "illisible"),
                         (f"rm -f .socle/{neuf[:-4]}policy.toml", "protege"),
                         (f"touch {self.racine}-ailleurs/{neuf}x", None),
                         (f"touch {self.racine}-ailleurs/x{{1..300}}/../../{self.racine.name}/.socle/policy.toml",
                          "illisible")])

    def test_le_script_colle_d_un_sed_ou_d_un_perl(self):
        """La revue de B-0171, constat 10 : un script collé à `-e` était pris
        pour le fichier."""
        with self.environnement():
            self.jugees([("sed -i -e\"s/a/b/\" .socle/policy.toml", "protege"),
                         ("perl -i -pe's/^/x/' .socle/policy.toml", "protege"),
                         ("sed -nes/a/b/p -i .socle/policy.toml", "protege"),
                         ("sed -e's/x/i/' .socle/policy.toml", None)])

    def test_le_dossier_courant_de_l_agent(self):
        """La revue de B-0171, constat 12, et B-0205 : un chemin relatif, un
        motif et `$PWD` partent du dossier courant de l'agent, non de la
        racine."""
        ailleurs = Path(f"{self.racine}-ailleurs")
        ailleurs.mkdir(exist_ok=True)
        self.addCleanup(shutil.rmtree, ailleurs, ignore_errors=True)
        (ailleurs / "f.txt").write_text("x")
        with self.environnement():
            self.jugees([("rm -rf ./*", None), ("rm -rf \"$PWD\"/*", None), ("echo x > ~+/x", None),
                         ("rm -rf .socle", None)], str(ailleurs))
            self.jugees([("echo x > $PWD/policy.toml", "protege"), ("echo x > policy.toml", "protege"),
                         ("echo x > ~+/policy.toml", "protege"), ("rm pol*", "protege"),
                         ("echo x > ../calc.py", None)], str(self.racine / ".socle"))
            self.jugees([("echo x > ../.socle/policy.toml", "protege"), ("rm ../.socle/pol*", "protege"),
                         ("echo x > ../notes.txt", None)], str(self.racine / "memory"))
            self.assertEqual(hooks.depart_de(self.racine, "memory"), f"{self.racine}/memory")
            self.assertEqual(hooks.depart_de(self.racine, None), str(self.racine))

    def test_la_suppression_d_un_dossier_qui_contient_le_projet(self):
        """B-0208 : `rm -rf ..` depuis la racine, ou la suppression d'un dossier
        qui la contient, passaient le hook ; `rm -rf .` seul était refusé. Un
        dossier voisin du projet reste libre, comme un `find` qui filtre ce
        qu'il supprime sous la racine."""
        ailleurs = Path(f"{self.racine}-ailleurs")
        ailleurs.mkdir(exist_ok=True)
        self.addCleanup(shutil.rmtree, ailleurs, ignore_errors=True)
        parent = self.racine.parent
        with self.environnement():
            self.jugees([("rm -rf ..", "supprime"), ("rm -rf ../", "supprime"), ("rm ..", "supprime"),
                         (f"rm -rf {parent}", "supprime"), (f"rm -rf {str(parent)[:-1]}*", "supprime"),
                         ("rm -rf ~/..", "supprime"), ("cd .socle && rm -rf ../..", "supprime"),
                         ("D=..; rm -rf \"$D\"", "supprime"), ("rm -rf {..,/tmp/rien}", "supprime"),
                         ("mv .. /tmp/ailleurs", "supprime"), ("mv -t /tmp/ailleurs ..", "supprime"),
                         ("git -C .. clean -ffdx", "supprime"), ("cd .. && git clean -ffdx", "supprime"),
                         ("find .. -name '*.pyc' -delete", "supprime"), ("find .. -exec rm -rf {} +", "supprime"),
                         ("find . -delete", "supprime"), ("find -delete", "supprime"),
                         ("find . -mindepth 1 -exec rm -rf {} +", "supprime"), ("find $X -delete", "supprime"),
                         ("rm -rf $X/..", "illisible"), ("rm -rf .", "protege"),
                         (f"rm -rf {ailleurs}", None), (f"rm -rf ../{ailleurs.name}", None), ("rm -rf build", None),
                         ("mv calc.py ..", None), ("git clean -fdx -e .env", None), ("git -C .. clean -n", None),
                         ("find . -name '*.pyc' -delete", None),
                         ("find . -type d -name __pycache__ -exec rm -rf {} +", None),
                         (f"find {ailleurs} -delete", None), (f"find {ailleurs}/$X -delete", None),
                         ("find .. -name x", None)])
            # Depuis le dossier courant de l'agent : `..` y est la racine,
            # refusée comme un dossier qui contient un fichier protégé.
            self.jugees([("rm -rf ../..", "supprime"), ("rm -rf ..", "protege")], str(self.racine / "memory"))
            self.jugees([("rm -rf .", None), ("rm -rf ..", "supprime")], str(ailleurs))

    def test_ce_qu_une_commande_supprime(self):
        """B-0208 : les chemins que `suppressions` lit, tels qu'ils sont
        écrits, et si la racine elle-même compte."""
        def lus(cmd):
            return [x for c in commandes.analyser(cmd) for x in hooks.suppressions(c)]

        self.assertEqual(lus("rm -rf -- a b"), [("a", False), ("b", False)])
        self.assertEqual(lus("mv -f a b c"), [("a", False), ("b", False)])
        self.assertEqual(lus("mv -t c a b && mv --target-directory=c d"), [("a", False), ("b", False), ("d", False)])
        self.assertEqual(lus("mv -S .bak a b"), [("a", False)])
        self.assertEqual(lus("git -C x -C y clean -fdx -e garde z"), [("x/y/z", False)])
        self.assertEqual(lus("git clean -fde garde"), [(".", False)])
        self.assertEqual(lus("git clean -fdn && git clean --dry-run -fd"), [])
        self.assertEqual(lus("find -L a b -maxdepth 2 -delete"), [("a", True), ("b", True)])
        # Un filtre nié ne garde rien (la revue du lot 3, J-2026-11-14-AH).
        self.assertEqual(lus("find a ! -name x -delete"), [("a", True)])
        self.assertEqual(lus("find a -execdir /bin/rm {} +"), [("a", True)])
        self.assertEqual(lus("find a -exec cat {} + -name x"), [])
        self.assertEqual(lus("cp a b && touch c && git rm d"), [])

    def test_la_suppression_du_projet_par_un_autre_programme(self):
        """B-0228 : la destination d'un `rsync --delete`, un `git worktree
        remove` du worktree où l'agent travaille et un `python -c` qui passe
        son chemin en toutes lettres à `shutil.rmtree` supprimaient le projet,
        ou un dossier qui le contient, sans que le hook le voie. Le worktree
        d'un sous-agent retiré depuis la racine, un dossier du projet ou
        voisin de lui, et ce qui n'est pas supprimé restent libres."""
        ailleurs = Path(f"{self.racine}-ailleurs")
        ailleurs.mkdir(exist_ok=True)
        self.addCleanup(shutil.rmtree, ailleurs, ignore_errors=True)
        parent, nom = self.racine.parent, self.racine.name

        def py(script):
            return f"python3 -c \"{script}\""

        with self.environnement():
            self.jugees([
                ("rsync -a --delete vide/ ..", "supprime"), ("rsync -a --del vide/ ../", "supprime"),
                ("rsync -av --delete-after --exclude .git vide/ ..", "supprime"),
                ("rsync -a vide/ .. --delete-excluded --exclude .git", "supprime"),
                (f"rsync -rt --delete-before -e ssh vide/ {parent}", "supprime"),
                ("rsync -aT /tmp/t --delete-delay vide/ ~/..", "supprime"),
                ("rsync -a --delete-during vide/ .", "supprime"),
                ("rsync -a --remove-source-files .. /tmp/sauve", "supprime"),
                ("rsync -a --remove-source-files . /tmp/sauve", "supprime"),
                ("git worktree remove .", "supprime"), ("git worktree remove --force ./", "supprime"),
                (f"git worktree remove -f -f {self.racine}", "supprime"),
                (f"cd .. && git worktree remove -f {nom}", "supprime"),
                (f"git -C .. worktree remove {nom}", "supprime"), ("git worktree remove ..", "supprime"),
                ("git worktree move . /tmp/ailleurs", "supprime"),
                (py("import shutil; shutil.rmtree('..')"), "supprime"),
                ("python -c 'import shutil; shutil.rmtree(\"..\")'", "supprime"),
                ("python3 -I -c \"import shutil; shutil.rmtree('.')\"", "supprime"),
                (py(f"import shutil; shutil.rmtree('{self.racine}', ignore_errors=True)"), "supprime"),
                (py(f"from shutil import rmtree; rmtree(path='{parent}')"), "supprime"),
                (py("import shutil, pathlib; shutil.rmtree(pathlib.Path('..').resolve())"), "supprime"),
                (py("import os, shutil; shutil.rmtree(os.path.join('..', '..'))"), "supprime"),
                (py("import shutil; shutil.move('..', '/tmp/ailleurs')"), "supprime"),
                (py("import os; os.rename('.', '/tmp/ailleurs')"), "supprime"),
                (py("from pathlib import Path; Path('..').rename('/tmp/ailleurs')"), "supprime"),
                ("find .. -maxdepth 0 -exec rsync -a --delete vide/ {} \\;", "supprime"),
                ("find . -maxdepth 0 -exec git worktree remove {} \\;", "supprime"),
                ("rsync -a --delete build/ dist/", None), (f"rsync -a --delete vide/ {ailleurs}", None),
                ("rsync -a vide/ ..", None), ("rsync -an --delete vide/ ..", None),
                ("rsync -a --delete .. /tmp/sauve", None), ("rsync -a --delete vide/ hote:..", None),
                ("rsync -a --delete vide/ /tmp/sauve -T ..", None),
                ("rsync -a --remove-source-files build/ /tmp/sauve", None),
                ("git worktree remove .claude/worktrees/agent-x", None),
                ("git worktree remove -f -f .claude/worktrees/agent-x", None),
                ("git -C .claude/worktrees worktree remove agent-x", None),
                (f"git worktree remove {ailleurs}", None), ("git worktree list", None),
                (py("import shutil; shutil.rmtree('build')"), None),
                (py(f"import shutil; shutil.rmtree('{ailleurs}')"), None),
                (py("import shutil; shutil.move('/tmp/a', '..')"), None),
                (py("import sys; sys.path.insert(0, '..'); print('..'.replace('.', 'x'))"), None),
                ("find . -name '*.pyc' -exec mv {} /tmp/corbeille \\;", None)])
            # Depuis un dossier du projet, ou depuis le worktree d'un
            # sous-agent : le chemin part du dossier de la commande.
            self.jugees([("git worktree remove ..", "supprime"), ("rsync -a --delete vide/ ..", "supprime"),
                         (py("import shutil; shutil.rmtree('..')"), "supprime"),
                         ("git worktree remove ../build", None)], str(self.racine / "memory"))

    def test_un_find_qui_donne_sa_liste_a_xargs_rm(self):
        """B-0246 : `xargs rm` ne se jugeait que par les chemins protégés que
        la commande cite ; un `find` qui lui donnait un dossier qui contient
        le projet, ou tout le projet, le supprimait sans refus. Derrière un
        `find`, un `xargs` d'un programme qui supprime ce qu'il lit se juge
        comme un `find` qui supprime depuis ses départs, gardé par ce qui
        garde ce que le `find` écrit sur sa sortie."""
        with self.environnement():
            self.jugees([("find .. -maxdepth 0 | xargs rm -rf", "supprime"),
                         ("find .. -maxdepth 0 -print0 | xargs -0 rm -rf", "supprime"),
                         ("cd memory && find ../.. -maxdepth 0 | xargs -I{} rm -rf {}", "supprime"),
                         ("find . -type f | xargs rm -f", "supprime"), ("find . | xargs -n 1 rm -rf", "supprime"),
                         ("find . -print0 -name x | xargs -0 rm -f", "supprime"),
                         ("find . -path ./.git -prune -o -type f -print | xargs rm", "supprime"),
                         ("find .. -name '*.pyc' | xargs rm -f", "supprime"),
                         ("find . -maxdepth 0 | xargs -I{} git worktree remove {}", "supprime"),
                         ("find . -name '*.pyc' | xargs rm -f", None), ("find . -name '*.pyc' -print0 | xargs -0 rm -f", None),
                         ("find build -type f | xargs rm -f", None), ("find .. -maxdepth 0 | xargs ls", None),
                         ("find . -name '*.orig' | xargs -I{} mv {} /tmp/corbeille", None)])

    def test_ce_qu_un_autre_programme_supprime(self):
        """B-0228 : les chemins que `suppressions` lit d'un `rsync`, d'un `git
        worktree` et d'un `python -c`, tels qu'ils sont écrits, la racine
        comprise."""
        def lus(cmd):
            return [x for c in commandes.analyser(cmd) for x in hooks.suppressions(c)]

        self.assertEqual(lus("rsync -a --delete -e ssh a b/ c"), [("c", True)])
        self.assertEqual(lus("rsync -avT tmp a c --exclude x --delete"), [("c", True)])
        self.assertEqual(lus("rsync --delete --filter=x --rsh 'ssh -p 2' a c"), [("c", True)])
        self.assertEqual(lus("rsync -n --delete a c && rsync --dry-run --delete a c && rsync --delete a"), [])
        self.assertEqual(lus("rsync --delete a h:c && rsync --delete a rsync://h/c && rsync -a a c"), [])
        self.assertEqual(lus("rsync --remove-source-files a h:b c"), [("a", True)])
        self.assertEqual(lus("git -C x worktree remove -f -f y && git worktree move a b"), [("x/y", True), ("a", True)])
        self.assertEqual(lus("git worktree list && git worktree add y"), [])
        self.assertEqual(lus("python3 -c \"import shutil; shutil.rmtree('a'); shutil.rmtree(b); x = 'c'\""),
                         [("a", True)])
        self.assertEqual(lus("python3 -c \"import shutil; shutil.rmtree(os.getcwd())\""), [])
        self.assertEqual(lus("python3 -c \"import os; os.replace(src='a', dst='b'); 'c'.replace('c', 'd')\""),
                         [("a", True)])
        self.assertEqual(lus("python3 -c \"import shutil; shutil.rmtree(Path('a') / 'b')\""), [("a/b", True)])
        self.assertEqual(lus("python3 -c 'shutil.rmtree((('"), [])
        self.assertEqual(lus("find a -exec rsync --delete v/ {} \\;"), [("a", True)])
        self.assertEqual(lus("find a -name x -exec mv {} /tmp \\;"), [("a", False)])
        # B-0246 : derrière un `find`, ce qu'il liste, et ce que la commande
        # lancée supprime d'elle-même ; rien pour un programme qui ne
        # supprime pas ce qu'il lit.
        self.assertEqual(lus("find a b -type f | xargs rm -f c"), [("a", True), ("b", True), ("c", False)])
        self.assertEqual(lus("find a -name x -print0 | xargs -0 rm"), [("a", False)])
        self.assertEqual(lus("find a | xargs sed -i s/x/y/ && find a | xargs echo"), [])

    def test_un_sous_agent_ne_retire_pas_son_worktree(self):
        """B-0228 : un sous-agent qui travaille dans un worktree ne le retire
        pas depuis l'intérieur, jugé contre son arbre (B-0164) ; l'orchestrateur,
        à la racine, retire celui d'un sous-agent."""
        arbre = self.racine / ".claude/worktrees/agent-x"
        subprocess.run(["git", "worktree", "add", "-q", "-b", "agent-x", str(arbre)], cwd=self.racine, check=True)
        self.addCleanup(subprocess.run, ["git", "worktree", "remove", "--force", str(arbre)], cwd=self.racine)

        def decide(commande, cwd):
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux):
                hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": "Bash", "cwd": str(cwd),
                                                 "tool_input": {"command": commande}})
            return "refus" if '"deny"' in flux.getvalue() else "passe"

        with self.environnement():
            for commande in ("git worktree remove .", "git worktree remove --force .", f"git worktree remove {arbre}",
                             "cd .. && git worktree remove -f -f agent-x",
                             f"git -C {self.racine} worktree remove .claude/worktrees/agent-x"):
                with self.subTest(commande):
                    self.assertEqual(decide(commande, arbre), "refus")
            for commande in ("git worktree remove .claude/worktrees/agent-x",
                             "git worktree remove -f -f .claude/worktrees/agent-x"):
                with self.subTest(commande):
                    self.assertEqual(decide(commande, self.racine), "passe")

    def test_un_sous_agent_ne_retire_pas_son_worktree_par_son_suffixe(self):
        """La revue du lot B-0234, constat 1 (J-2026-11-15-O) : git cherche
        d'abord le worktree dont le chemin finit par l'argument de `git
        worktree remove` ou `move`, à une frontière de dossier, s'il est le
        seul, puis le chemin relatif. Le hook ne lisait que le chemin
        relatif : un sous-agent retirait son worktree en le nommant par la
        fin de son chemin. L'orchestrateur, à la racine, le retire toujours
        ainsi, et un sous-agent retire un worktree voisin du sien."""
        arbre = self.racine / ".claude/worktrees/agent-s"
        subprocess.run(["git", "worktree", "add", "-q", "-b", "agent-s", str(arbre)], cwd=self.racine, check=True)
        self.addCleanup(subprocess.run, ["git", "worktree", "remove", "--force", str(arbre)], cwd=self.racine)
        ailleurs = Path(f"{self.racine}-ailleurs")
        (ailleurs / "agent-s").mkdir(parents=True, exist_ok=True)
        self.addCleanup(shutil.rmtree, ailleurs, ignore_errors=True)

        def decide(commande, cwd):
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux):
                hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": "Bash", "cwd": str(cwd),
                                                 "tool_input": {"command": commande}})
            return "refus" if '"deny"' in flux.getvalue() else "passe"

        with self.environnement():
            for commande in ("git worktree remove .claude/worktrees/agent-s", "git worktree remove -f -f agent-s",
                             "git worktree remove --force worktrees/agent-s", "git worktree remove 'agent-s'",
                             "git worktree move agent-s /tmp/ailleurs", f"git -C {self.racine} worktree remove agent-s",
                             "W=agent-s; git worktree remove -f -f \"$W\"",
                             f"cd {ailleurs} && git worktree remove \"agent-$X\"",
                             f"cd {ailleurs} && git worktree remove agent-?",
                             f"cd {ailleurs} && find agent-s -maxdepth 0 -exec git worktree remove {{}} \\;"):
                with self.subTest(commande):
                    self.assertEqual(decide(commande, arbre), "refus")
            # Le refus nomme ce que git trouverait, et par quel mot.
            jugees = hooks.ecritures_jugees(config.Projet.charger(arbre), "git worktree remove -f -f agent-s",
                                            str(arbre))
            self.assertIn("que git trouve par la fin de son chemin, `agent-s`", " ".join(q for _, q in jugees))
            for commande in ("git worktree remove -f -f agent-s", "git worktree remove .claude/worktrees/agent-s",
                             "git worktree move agent-s /tmp/ailleurs"):
                with self.subTest(commande, depuis="racine"):
                    self.assertEqual(decide(commande, self.racine), "passe")
            for commande in ("git worktree remove -f -f agent-voisin", "git worktree remove ../agent-voisin",
                             "git worktree remove .claude/worktrees/agent-voisin", "git worktree remove agent-s2",
                             "git worktree remove gent-s", "git worktree move agent-voisin /tmp/ailleurs",
                             "find build -name '*.tmp' -exec git worktree remove {} \\;"):
                with self.subTest(commande, depuis="sous-agent"):
                    self.assertEqual(decide(commande, arbre), "passe")

    def test_les_valeurs_par_defaut_se_developpent(self):
        """La revue de B-0171, constat 13 : `${X:-défaut}` était refusé même
        quand `X` est connu hors du projet."""
        ailleurs = f"{self.racine}-ailleurs"
        with self.environnement(TMPDIR=ailleurs):
            self.jugees([("echo x > \"${TMPDIR:-/tmp}/x\"", None), ("echo x > \"${TMPDIR-/tmp}/x\"", None),
                         (f"T=; echo x > \"${{T:-{ailleurs}}}/x\"", None),
                         ("T=; echo x > \"${T:-.socle}/policy.toml\"", "protege"),
                         ("echo x > \"${X:-/tmp}/x\"", "illisible"),
                         ("T=; echo x > \"${T-/tmp}/x\"", "illisible")])

    def test_ce_que_le_hook_ne_sait_pas_juger_est_refuse(self):
        """La seconde revue de B-0171, constat 4 : le hook laissait passer
        quand son jugement plantait (`RecursionError`) ou dépassait son délai
        (500 `cd` le rendaient cubique, plus de vingt secondes) ; il refuse
        une commande trop longue ou trop imbriquée avant de la découper, et
        celle dont le découpage lève, si elle peut écrire."""
        injugeable = "que le hook ne sait pas juger"
        with self.environnement():
            # Sans `subTest` : sur le moteur d'avant, le premier cas lève, et
            # le test s'arrête avant ceux qui y prendraient des heures.
            for cmd in ("X=" + "$(" * 500 + "echo" + ")" * 500 + "; rm -f .socle/policy.toml",
                        "X=; F=" + "${X:-" * 600 + "a" + "}" * 600 + "; echo x > .socle/policy.toml",
                        "eval " * 500 + "echo x > .socle/policy.toml",
                        "ls; " * 3000 + "echo x > .socle/policy.toml"):
                self.assertIn(injugeable, hooks.refus_bash(self.projet, cmd) or "", cmd[:30])
                self.assertEqual(self.decide(*B(cmd)), "refus", cmd[:30])
            # 500 `cd` se jugent vite, et pour ce qu'ils écrivent.
            debut = time.monotonic()
            raison = hooks.refus_bash(self.projet, "cd a; " * 500 + f"cd {self.racine}; echo x > .socle/policy.toml")
            self.assertLess(time.monotonic() - debut, 2)
            self.assertIn("écriture d'un fichier protégé", raison or "")
            # Un jugement qui passe son délai refuse : 300 `rm`, chacun
            # demandant à git ses fichiers suivis, le passent.
            with unittest.mock.patch.object(hooks, "DELAI_JUGEMENT", 0.5):
                debut = time.monotonic()
                raison = hooks.refus_bash(self.projet, "rm .socle/$X; " * 300)
                self.assertLess(time.monotonic() - debut, 3)
            self.assertIn("plus de 0.5 secondes", raison or "")
            # Ce qui ne peut rien écrire n'est pas refusé pour autant.
            self.assertIsNone(hooks.refus_bash(self.projet, "echo " + "$(" * 40 + "true" + ")" * 40))
            for cible in ("commandes.analyser", "ecritures_jugees"):
                with self.subTest(cible), unittest.mock.patch(f"socle.hooks.{cible}", side_effect=RecursionError):
                    self.assertIn("RecursionError", hooks.refus_bash(self.projet, "echo x > notes.txt") or "")
                    with self.assertRaises(RecursionError):
                        hooks.refus_bash(self.projet, "ls")

    def test_perl_l_et_0_ne_prennent_que_des_chiffres(self):
        """La seconde revue de B-0171, constat 5 : `perl -l` et `-0`
        avalaient la suite de leur groupe, `-i` compris."""
        with self.environnement():
            self.jugees([("perl -lpi -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -0pi -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -0777pi -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -pli -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -l015pi -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -0x1FFpi -e 's/O/X/' .socle/policy.toml", "protege"),
                         ("perl -0777 -ne 'print' .socle/policy.toml", None),
                         ("perl -lne 'print' .socle/policy.toml", None)])

    def test_une_commande_derriere_un_mot_reserve_se_juge(self):
        """B-0204 : `then rm …` se lisait comme le programme `then` ; ni ses
        écritures ni ce qu'elle a d'irréversible ne se jugeaient. Ce qu'une
        condition ou une boucle change devient inconnu après elle."""
        protege, illisible = "écriture d'un fichier protégé", "un chemin que le hook ne sait pas développer"
        with unittest.mock.patch.dict(os.environ, {"HOME": str(self.racine)}):
            os.environ.pop("X", None)
            for cmd, raison in (
                    ("if true; then sed -i s/3/9/ .socle/policy.toml; fi", protege),
                    ("! touch .socle/policy.toml", protege),
                    ("if false; then :; elif true; then :; else touch .socle/policy.toml; fi", protege),
                    ("while true; do touch .socle/policy.toml; done", protege),
                    ("until false; do chmod +x .socle/socle; done", protege),
                    ("{ touch .socle/policy.toml; }", protege),
                    ("for f in .socle/*.toml; do sed -i s/3/9/ \"$f\"; done", protege),
                    ("for f in calc.py .socle/{policy,adapter}.toml; do sed -i s/3/9/ $f; done", protege),
                    (f"if true; then {G} {P} --force origin travail; fi", "politique, point 4"),
                    ("{ cd /tmp; } | cat; echo x > .socle/policy.toml", protege),
                    ("if $X; then cd /tmp; fi & echo x > .socle/policy.toml", protege),
                    ("if $X; then cd /tmp; fi; echo x > .socle/policy.toml", illisible),
                    ("if $X; then cd /tmp; else echo x > .socle/policy.toml; fi", illisible),
                    ("if $X; then F=.socle/policy.toml; else F=/tmp/x; fi; echo x > $F", illisible),
                    ("while read f; do sed -i s/3/9/ \"$f\"; done < /tmp/liste", illisible)):
                with self.subTest(cmd):
                    self.assertIn(raison, hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            for cmd in ("for f in tests/*.py calc.py; do python3 -m unittest \"$f\"; done",
                        "for f in *.py; do sed -i s/3/9/ \"$f\"; done",
                        "if [ -f calc.py ]; then echo ok > notes.txt; else rm -f notes.txt; fi",
                        "while read l; do echo \"$l\"; done < calc.py", "{ echo a; echo b; } > notes.txt",
                        "for d in /tmp /var; do (cd $d && ls); done", "{ cd /tmp; }; echo x > policy.toml",
                        "if true; then cd /tmp; fi; echo x > /tmp/notes.txt", "! grep -q x calc.py",
                        "cd /tmp && for i in 1 2; do echo $i > f$i.txt; done > sortie.txt"):
                with self.subTest(cmd):
                    self.assertIsNone(hooks.refus_bash(self.projet, cmd))

    def test_un_diese_ou_des_guillemets_imbriques_ne_perdent_pas_la_suite(self):
        """B-0207 : `shlex` lisait un `#` comme un commentaire au milieu d'un
        mot, et ce commentaire avalait la fin de la ligne ; une substitution
        aux guillemets imbriqués désaccordait les guillemets. La commande
        qui suivait se perdait."""
        protege = "écriture d'un fichier protégé"
        for cmd in ("echo x # une note\nsed -i s/3/9/ .socle/policy.toml",
                    "echo x#; sed -i s/3/9/ .socle/policy.toml",
                    "[ $# -eq 0 ]; sed -i s/3/9/ .socle/policy.toml",
                    f"echo \"$({G} log -1 --format=\"%h # %s\")\"; sed -i s/3/9/ .socle/policy.toml",
                    "X=\"$(echo \"l'apostrophe\")\"; sed -i s/3/9/ .socle/policy.toml",
                    "X=\"$(echo \"; cd /tmp; \")\"; echo x >> .socle/policy.toml",
                    "X=\"`echo \"; cd /tmp; \"`\"; echo x >> .socle/policy.toml",
                    "D=\"$(dirname \"$(pwd)\")\" && echo x >> .socle/policy.toml"):
            with self.subTest(cmd):
                self.assertIn(protege, hooks.refus_bash(self.projet, cmd) or "")
                self.assertEqual(self.decide(*B(cmd)), "refus")
        for cmd in ("echo \"a#b\" > notes.txt", "echo x # > .socle/policy.toml", "# un commentaire\nls",
                    f"echo \"$({G} log -1 --format=\"%h %s\")\" > notes.txt", "grep -c '#' calc.py > /tmp/n",
                    "echo x; # rm -rf .socle", "echo \"$(cat .socle/policy.toml)\" > notes.txt",
                    "curl -s \"https://example.org/a#b\" -o /tmp/page.html"):
            with self.subTest(cmd):
                self.assertIsNone(hooks.refus_bash(self.projet, cmd))

    def test_les_refus_d_un_fichier_protege_disent_leur_correction(self):
        """B-0372 : chez chess, une faute coûtait trois refus, le premier ne
        disant pas que `rm` ne vaut que pour un fichier que git ne suit pas ;
        et un heredoc de python qui cite `.socle/socle` dans un texte restait
        refusé sans dire comment écrire ce texte. Le hook juge comme avant."""
        raison = hooks.refus_bash(self.projet, "echo x > .socle/policy.toml") or ""
        self.assertIn("écriture d'un fichier protégé", raison)
        self.assertIn("`rm <chemin>`, ce dernier pour un fichier que git ne suit pas (D-0098)", raison)
        cite = "python3 - <<'EOF'\nTEXTE = 'lancer python3 .socle/socle state'\nprint(TEXTE)\nEOF"
        raison = hooks.refus_bash(self.projet, cite) or ""
        self.assertIn(".socle/socle, cité par `python3 <<`, un écrivain que le hook ne sait pas lire", raison)
        self.assertIn("et un texte qui cite un chemin protégé s'écrit par l'outil d'écriture", raison)

    def test_cp_t_find_xargs_bash_ec_sort_o_et_python_c(self):
        """B-0206 : ces écritures d'un fichier protégé passaient le hook ;
        `python -c` et `xargs` se jugent par les chemins protégés qu'ils
        citent en toutes lettres, `find` par ses départs et ses filtres."""
        protege, reglage = "écriture d'un fichier protégé", "réglages de Claude Code"
        illisible = "un chemin que le hook ne sait pas développer"
        sed = "sed -i s/3/9/ .socle/policy.toml"
        # Un départ qui contient le projet, ou peut le contenir, est refusé
        # d'abord comme sa suppression (B-0208) ; un `find` qui écrit sans
        # supprimer, comme l'écriture d'un fichier protégé, ou d'un chemin
        # illisible.
        contient = "suppression par le shell d'un dossier qui contient le projet"
        with unittest.mock.patch.dict(os.environ, {"HOME": str(self.racine)}):
            os.environ.pop("X", None)
            for cmd, raison in (
                    ("cp -t .socle/git-hooks /tmp/x", protege), ("install -t .socle/git-hooks /tmp/x", protege),
                    ("cp -rt .socle/git-hooks /tmp/x", protege), ("mv -t.socle/git-hooks /tmp/x", protege),
                    ("cp --target-directory=.socle/git-hooks /tmp/x", protege),
                    ("ln -s -t .socle/git-hooks /tmp/x", protege),
                    ("echo .socle/policy.toml | xargs rm", protege),
                    ("find .socle -name policy.toml | xargs rm -f", protege),
                    ("xargs -I{} cp {} .socle/git-hooks < /tmp/liste", protege),
                    ("find .socle -name policy.toml -delete", protege),
                    ("find .socle -name policy.toml -exec rm {} +", protege),
                    ("find . -name policy.toml -exec rm -f {} \\;", protege),
                    ("find . -name '*.toml' -delete", protege), ("find . -name pre-commit -delete", protege),
                    ("find . -path ./.socle/policy.toml -delete", protege),
                    ("cd .socle && find .. -name policy.toml -delete", protege),
                    ("find .. -name policy.toml -delete", contient),
                    ("cd .socle && find . -name policy.toml -exec sed -i s/3/9/ {} +", protege),
                    ("find . ! -name '*.py' -delete", contient), ("find $X -name '*.pyc' -delete", contient),
                    ("find .. -name policy.toml -exec sed -i s/3/9/ {} +", protege),
                    ("find $X -name '*.pyc' -exec sed -i s/3/9/ {} +", illisible),
                    (f"bash -ec '{sed}'", protege), (f"bash -lc '{sed}'", protege), (f"bash -c -- '{sed}'", protege),
                    (f"bash -o pipefail -c '{sed}'", protege), (f"sh -euc '{sed}'", protege),
                    ("sort -o .socle/policy.toml /tmp/x", protege), ("sort -uo .socle/policy.toml /tmp/x", protege),
                    ("sort --output=.socle/policy.toml /tmp/x", protege),
                    ("python3 -c \"open('.socle/policy.toml','w').write('x')\"", protege),
                    ("python3 -I -c \"import shutil; shutil.rmtree('.socle')\"", protege),
                    ("python3 -c \"print(open('.socle/policy.toml').read())\"", protege),
                    ("python3 -c \"open('.claude/settings.local.json','w').write('{}')\"", reglage)):
                with self.subTest(cmd):
                    self.assertIn(raison, hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            self.assertIn("cité par `python3 -c`, un écrivain que le hook ne sait pas lire",
                          hooks.refus_bash(self.projet, "python3 -c \"open('.socle/policy.toml')\"") or "")
            for cmd in ("cp -t /tmp/dest calc.py", "cp calc.py /tmp/x", "install -m 755 -t /tmp/bin calc.py",
                        "find . -name '*.pyc' -delete", "find . -name __pycache__ -prune -o -name '*.pyc' -print",
                        "find build -name '*.o' -exec rm {} +", "find . -name '*.py' -exec grep -l x {} +",
                        "find /opt/ailleurs -name policy.toml -delete", "find . -path './build/*' -delete",
                        "find /opt/$X -name '*.pyc' -delete", "find . -type f | xargs sed -i s/a/b/",
                        "find . -name '*.pyc' | xargs rm -f", "ls .socle | xargs -I{} echo {}",
                        "echo /tmp/x | xargs -I{} cp {} /tmp/y", "sort -o /tmp/tri.txt calc.py",
                        "sort calc.py | uniq > /tmp/x", "bash -ec 'echo ok > /tmp/x'", "bash -x script.sh -c",
                        "python3 -c \"import sys; sys.path.insert(0, 'engine'); from socle import memory\"",
                        "python3 -c \"print(open('calc.py').read())\"", "python3 -m unittest tests.test_calc"):
                with self.subTest(cmd):
                    self.assertIsNone(hooks.refus_bash(self.projet, cmd))

    def test_le_script_qu_un_heredoc_donne_a_python(self):
        """B-0229 : le corps d'un heredoc n'était que du texte pour le
        découpage ; le script que python lit sur son entrée, lancé sans
        `-c`, `-m` ni script ou avec `-`, écrivait un fichier protégé ou
        supprimait le projet sans que le hook le voie. Il se juge comme le
        script d'un `python -c`, tel qu'écrit ; un script lu d'un fichier et un
        heredoc donné à un autre programme ne changent pas de jugement."""
        def heredoc(tete, corps, fin="EOF"):
            return f"{tete}\n{corps}\n{fin}"

        ecrit = "open('.socle/policy.toml', 'w').write('x')"
        with self.environnement():
            self.jugees([
                (heredoc("python3 - <<'EOF'", ecrit), "protege"), (heredoc("python3 <<EOF", ecrit), "protege"),
                (heredoc("python <<\"FIN\"", ecrit, "FIN"), "protege"),
                (heredoc("python3 -I - arg <<'EOF'", ecrit), "protege"),
                (heredoc("python3 -- - <<'EOF'", ecrit), "protege"),
                (heredoc("uv run python3 - <<'EOF'", ecrit), "protege"),
                (heredoc("python3 - <<'EOF'", "print(open('.socle/policy.toml').read())"), "protege"),
                (heredoc("python3 - <<'EOF'", "open('.claude/settings.local.json', 'w').write('{}')"), "reglage"),
                (heredoc("python3 - <<'EOF'", "import shutil\nshutil.rmtree('..')"), "supprime"),
                (heredoc("python3 - <<-'EOF'", "\timport shutil\n\tshutil.rmtree('..')", "\tEOF"), "supprime"),
                (heredoc("cd memory && python3 - <<'EOF'", "import shutil\nshutil.rmtree('../..')"), "supprime"),
                (heredoc("cat <<'A'\nrien\nA\npython3 - <<'B'", "import shutil\nshutil.rmtree('..')", "B"),
                 "supprime"),
                (f"{G} commit -q -m \"$(cat <<'EOF'\nfix: x\nEOF\n)\" && python3 - <<'EOF'\n"
                 "import shutil\nshutil.rmtree('..')\nEOF", "supprime"),
                ("python3 - <<'EOF'\nimport shutil\nshutil.rmtree('..')", "supprime"),
                (heredoc("python3 - <<'EOF'", "print(open('calc.py').read())"), None),
                (heredoc("python3 - <<'EOF'", "import shutil\nshutil.rmtree('build')"), None),
                (heredoc("python3 - <<'EOF'", "x = '$F'\nprint(x)"), None),
                (heredoc("cat > /tmp/x.py <<'EOF'", ecrit), None), (heredoc("tee /tmp/x.py <<'EOF'", ecrit), None),
                (heredoc("python3 /tmp/x.py <<'EOF'", ecrit), None),
                (heredoc("python3 -c 'print(1)' <<'EOF'", ecrit), None),
                (heredoc("python3 -m json.tool <<'EOF'", '{".socle/policy.toml": 1}'), None),
                (heredoc("python3 - < /tmp/x.py <<'EOF'", ecrit), "protege"),
                (heredoc("python3 - <<'EOF' < /tmp/x.py", ecrit), None), ("python3 - < /tmp/x.py", None)])
        self.assertIn("cité par `python3 <<`", hooks.refus_bash(self.projet, heredoc("python3 - <<'EOF'", ecrit)) or "")

    def test_les_arguments_du_script_d_un_python_c(self):
        """B-0230 : un `python -c` ne se jugeait que par les chemins que son
        script cite ; un fichier protégé passé en argument au script
        (`sys.argv[1]`) s'écrivait sans refus. Les arguments qui suivent le
        script, ou le `-` d'un script lu sur l'entrée, se jugent comme les
        chemins qu'il cite, développés avec les variables connues, quand le
        script les lit ; un script qui ne les lit pas ne les touche pas."""
        ouvre = "python3 -c \"import sys; open(sys.argv[1], 'w').write('x')\""
        with self.environnement():
            self.jugees([(f"{ouvre} .socle/policy.toml", "protege"), (f"{ouvre} /tmp/x .socle/git-hooks", "protege"),
                         (f"{ouvre} -- .socle/policy.toml", "protege"),
                         ("python3 -c \"import argparse; p = argparse.ArgumentParser()\" .socle/policy.toml", "protege"),
                         ("python3 -c \"import fileinput; [print(x) for x in fileinput.input(inplace=True)]\" "
                          ".socle/policy.toml", "protege"),
                         ("python3 -c 'print(1)' .socle/policy.toml", None),
                         ("python3 -Ic\"import sys; open(sys.argv[1], 'w')\" .socle/policy.toml", "protege"),
                         (f"cd .socle && {ouvre} policy.toml", "protege"),
                         (f"F=.socle/policy.toml; {ouvre} \"$F\"", "protege"),
                         (f"{ouvre} .claude/settings.local.json", "reglage"),
                         ("python3 - .socle/policy.toml <<'EOF'\nimport sys\nopen(sys.argv[1], 'w')\nEOF", "protege"),
                         (f"{ouvre} \"$X\"", "illisible"),
                         (f"{ouvre} calc.py", None), (f"{ouvre} /tmp/x build/y", None),
                         ("python3 -c \"import sys; print(sys.argv)\" policy.toml", None),
                         ("python3 - /tmp/x <<'EOF'\nimport sys\nopen(sys.argv[1], 'w')\nEOF", None)])

    def test_un_argument_que_le_hook_ne_developpe_pas_du_script_d_un_python_c(self):
        """La revue de L-0019, passe 1 : un argument du script d'un `python
        -c`, ou d'un heredoc donné à python, que le hook ne sait pas
        développer passait, quand le script lit ses arguments
        (`open(sys.argv[1], 'w')` sur `"$X"`). Il se juge comme le chemin
        inconnu qu'écrirait le shell : refusé s'il peut tomber dans le
        projet ; sous un dossier hors du projet, ou d'un script qui ne lit
        pas ses arguments, il passe, comme une boucle sur des fichiers
        connus."""
        ouvre = "python3 -c \"import sys; open(sys.argv[1], 'w').write('x')\""
        ailleurs = f"{self.racine}-ailleurs"
        with self.environnement():
            self.jugees([(f"{ouvre} $X", "illisible"), (f"{ouvre} calc.py \"$X\"", "illisible"),
                         (f"{ouvre} build/$X", "illisible"), (f"{ouvre} \"$(ls .socle | head -1)\"", "illisible"),
                         (f"{ouvre} {ailleurs}/$X/../../x", "illisible"),
                         (f"cd .socle && {ouvre} \"$1\"", "illisible"),
                         ("python3 - \"$X\" <<'EOF'\nimport sys\nopen(sys.argv[1], 'w')\nEOF", "illisible"),
                         ("python3 -c \"import fileinput; [print(x) for x in fileinput.input(inplace=True)]\" "
                          "\"$X\"", "illisible"),
                         (f"{ouvre} {ailleurs}/$X", None), (f"{ouvre} \"{ailleurs}/x-$(date +%s).txt\"", None),
                         ("python3 -c 'print(1)' \"$X\"", None), (f"X=notes.txt; {ouvre} \"$X\"", None),
                         (f"for f in docs/*.md; do {ouvre} \"$f\"; done", None)])

    def test_uv_run_et_poetry_run_se_retirent_comme_des_prefixes(self):
        """B-0248 : `uv run` et `poetry run` n'étaient pas des préfixes ; un
        push forcé ou la suppression du projet passaient derrière eux, et
        `uv run python -c` échappait au jugement de `python -c`. Ils se
        retirent avec leurs options, avant `run` comme après, comme `python
        -m` laisse son module."""
        with self.environnement():
            self.jugees([("uv run rm -rf ..", "supprime"), ("poetry run rm -rf ..", "supprime"),
                         ("uv run --with requests -p 3.12 -- rm -rf ..", "supprime"),
                         ("uv --directory . run --frozen rm -rf ..", "supprime"),
                         ("poetry -C . run -n rm -rf ..", "supprime"),
                         ("uv run python -c \"open('.socle/policy.toml','w').write('x')\"", "protege"),
                         ("poetry run python3 -I -c \"import shutil; shutil.rmtree('.socle')\"", "protege"),
                         ("uv run pytest", None), ("uv run --frozen pytest -q tests/", None),
                         ("poetry run pytest -x", None), ("uv run -m pytest", None),
                         ("uv run python -m unittest tests.test_calc", None), ("uv sync --frozen", None),
                         ("uv run python -c \"print(open('calc.py').read())\"", None)])
            for cmd in (f"poetry run {G} {P} --force origin main", f"uv run {G} {P} --force origin main",
                        f"uv run --python=3.12 {G} {P} -f origin travail", f"poetry run -- {G} {P} origin main"):
                with self.subTest(cmd):
                    self.assertIn("politique, point 4", hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")

    def test_un_find_sous_un_dossier_du_projet_ne_vise_pas_les_reglages(self):
        """La revue du lot 3, bloquant 1 (J-2026-11-14-AH) : un `find` sans
        filtre de nom sous un dossier du projet était refusé au motif des
        réglages de Claude Code, que `**/.claude/settings.json` croisait
        partout ; ils se jugent contre ceux qui sont présents, ignorés par git
        compris, et le refus d'un `find` parti de la racine dit ce qu'il
        touche, pas `**`."""
        local, exclus = self.racine / ".claude/settings.local.json", self.racine / ".git/info/exclude"
        avant = exclus.read_text() if exclus.exists() else ""
        exclus.parent.mkdir(exist_ok=True)
        exclus.write_text(avant + "\n/.claude/settings.local.json\n")
        local.write_text("{}")
        self.addCleanup(exclus.write_text, avant)
        self.addCleanup(local.unlink)
        with self.environnement():
            self.jugees([("find build -delete", None), ("find tests/fixtures/tmp -type f -delete", None),
                         ("find dist -mindepth 1 -delete", None), ("find tests -type f -exec rm {} +", None),
                         ("cd tests && find . -type f -exec sed -i s/a/b/ {} +", None),
                         ("find . -type d -empty -delete", "supprime"),
                         ("find . -type f -exec sed -i s/a/b/ {} +", "reglage"), ("find .claude -delete", "reglage"),
                         ("find . -name 'settings*.json' -delete", "reglage"),
                         ("find .claude -name settings.local.json -delete", "reglage"),
                         ("find .claude -type f -exec sed -i s/a/b/ {} +", "reglage"),
                         ("find build -name '*.json' -delete", None),
                         ("find .claude/worktrees -name settings.local.json -delete", "reglage")])
            for cmd, cite in (("find . -type d -empty -delete", str(self.racine)),
                              ("find . -type f -exec sed -i s/a/b/ {} +", "`.claude/settings.json`"),
                              ("find .claude -name settings.local.json -delete", "`.claude/settings.local.json`")):
                with self.subTest(cmd):
                    raison = hooks.refus_bash(self.projet, cmd) or ""
                    self.assertIn(cite, raison)
                    self.assertNotIn("`**`", raison)

    def test_le_filtre_de_chemin_d_un_find_se_lit_comme_find_le_lit(self):
        """La revue du lot 3, bloquant 2 (J-2026-11-14-AH) : le motif d'un
        `-path` répond au chemin entier tel que `find` l'écrit, et son `*`
        traverse les `/` et rend les noms en `.` ; `-path '*/.socle/*'`
        gagnait un dossier de trop et passait."""
        with self.environnement():
            self.jugees([("find . -path '*/.socle/*' -delete", "protege"),
                         ("find . -path '*/policy.toml' -delete", "protege"),
                         ("find . -ipath '*/.SOCLE/*' -delete", "protege"),
                         ("find . -path '*/.github/workflows/*' -exec sed -i s/a/b/ {} +", "protege"),
                         ("find . -wholename '*socle/git-hooks*' -exec sed -i s/a/b/ {} +", "protege"),
                         ("find . -path './.socle/*' -exec sed -i s/a/b/ {} +", "protege"),
                         ("find . -path './*/pre-commit' -exec sed -i s/a/b/ {} +", "protege"),
                         ("cd memory && find .. -path '*/requests/*.answer.toml' -exec sed -i s/a/b/ {} +",
                          "protege"),
                         ("find .socle -path '.socle/*' -exec sed -i s/a/b/ {} +", "protege"),
                         ("find . -path './build/*' -delete", None), ("find . -path '*/build/*' -delete", None),
                         ("find . -path '*/__pycache__/*' -delete", None), ("find . -path 'engine/*' -delete", None),
                         ("find memory -path 'memory/tmp/*' -delete", None),
                         ("find . -path './memory/*.bak' -exec rm {} +", None)])

    def test_un_filtre_de_find_ne_garde_que_ce_qu_il_precede(self):
        """La revue du lot 3, bloquant 3 (J-2026-11-14-AH) : le filtre d'un
        `find` se lisait quelle que soit sa place ou son opérateur ;
        `find . -delete -name '*.pyc'` vide le projet, `.git` compris, et
        passait, comme un `-o` dont l'autre branche n'a pas de filtre, ou des
        parenthèses échappées que le découpage lisait comme des opérateurs.
        Un `find` parti de la racine qu'aucun filtre de nom ou de chemin ne
        garde est la suppression du projet, même avec `-type` ou `-empty`."""
        with self.environnement():
            self.jugees([("find . -delete -name '*.pyc'", "supprime"),
                         ("find . -path ./.git -prune -o -type f -delete", "supprime"),
                         ("find . -mindepth 1 -maxdepth 1 -name .git -prune -o -exec rm -rf {} +", "supprime"),
                         ("find . -name '*.pyc' -o -delete", "supprime"), ("find . -name x , -delete", "supprime"),
                         ("find . -not -name '*.py' -delete", "supprime"), ("find . -type f -delete", "supprime"),
                         ("find . -name x -or -exec rm {} +", "supprime"),
                         ("find . \\( -type f \\) -delete", "supprime"), ("find . '(' -type f ')' -delete", "supprime"),
                         ("find . -name x -exec rm {} \\; -o -delete", "supprime"),
                         ("find . \\( -name '*.pyc' -o -type f \\) -delete", "supprime"),
                         ("find .socle -delete -name '*.pyc'", "protege"),
                         ("find .socle \\( -name policy.toml \\) -delete", "protege"),
                         ("find .socle -name '*.pyc' -o -exec sed -i s/3/9/ {} +", "protege"),
                         ("find . -name '*.pyc' -delete", None), ("find . -type f -name '*.pyc' -delete", None),
                         ("find . \\( -name '*.pyc' -o -name '*.pyo' \\) -delete", None),
                         ("find . -name '*.pyc' -o -name '*.pyo' -delete", None),
                         ("find . -path ./.git -prune -o -name '*.orig' -delete", None),
                         ("find . -name '*.pyc' -delete -o -print", None),
                         ("find . -name '*.pyc' -exec rm {} \\;", None),
                         ("find . -name __pycache__ -prune -o -name '*.pyc' -print", None),
                         ("find build -delete -name '*.o'", None)])

    def test_une_conjonction_de_filtres_d_un_find_ne_vise_que_ce_qui_repond_a_tous(self):
        """B-0231 : les filtres d'un `find` se jugeaient un par un ; une
        conjonction (`-name` et `-path`) était refusée pour ce qu'un seul
        filtre aurait visé, et le `*` de tête d'un `-path` se lisait depuis
        la racine, même quand le `find` part d'un sous-dossier. Un fichier
        protégé n'est visé que s'il répond à chaque filtre d'une même
        conjonction, et un `-path` ne vise que ce qui est sous les départs."""
        with self.environnement():
            self.jugees([("find . -name '*.json' -path './build/*' -delete", None),
                         ("find . -name '*.json' -path './.claude/*' -delete", "reglage"),
                         ("find build -path '*.toml' -delete", None), ("find . -path '*.toml' -delete", "protege"),
                         ("find . -name '*.toml' -path './build/*' -delete", None),
                         ("find . -name '*.toml' -path './.socle/*' -delete", "protege"),
                         ("find . \\( -name '*.toml' -o -name '*.json' \\) -path './build/*' -delete", None),
                         ("find . \\( -name '*.toml' -o -name '*.json' \\) -path './.socle/*' -delete", "protege"),
                         ("find . -name '*.toml' -path './build/*' -o -name policy.toml -delete", "protege"),
                         ("find tests -path '*/fixtures/*' -name '*.tmp' -delete", None),
                         ("find build -path '*/.socle/*' -delete", None),
                         ("find .socle -path '*e/policy.toml' -delete", "protege"),
                         ("find . -type f -name '*.toml' -path '*/.socle/*' -exec sed -i s/a/b/ {} +", "protege"),
                         ("find dist -path '*.json' -exec sed -i s/a/b/ {} +", None),
                         ("find . -name '*.answer.toml' -path './memory/*' -delete", "protege"),
                         ("find . -name '*.md' -path './memory/requests/*' -delete", None)])

    def test_le_corps_d_une_fonction_ne_s_execute_pas_la_ou_il_s_ecrit(self):
        """La revue du lot 3, bloquant 4 (J-2026-11-14-AH) : le corps d'une
        fonction `nom() { …; }` se lisait comme exécuté, et son `cd` valait
        pour la suite ; il rend en se fermant l'état d'avant lui. Ce qu'il
        écrit se juge toujours."""
        with self.environnement():
            self.jugees([("build() { cd engine; }; echo x > .socle/policy.toml", "protege"),
                         ("f() { cd /tmp; }; sed -i s/3/9/ .socle/policy.toml", "protege"),
                         ("f () { cd /tmp; F=/tmp/x; }; echo x > .socle/policy.toml", "protege"),
                         ("function f() { cd /tmp; }; echo x > .socle/policy.toml", "protege"),
                         ("f()\n{\n  cd /tmp\n}\necho x > .socle/policy.toml", "protege"),
                         ("if true; then f() { cd /tmp; }; fi; echo x > .socle/policy.toml", "protege"),
                         ("f() { touch .socle/policy.toml; }", "protege"),
                         ("f() { cd /tmp; ls; }; echo ok > notes.txt", None),
                         ("f() { echo x > /tmp/y; }; f; echo ok > notes.txt", None)])

    def test_le_corps_de_function_sans_parentheses_se_juge(self):
        """B-0232 : écrite `function f { …; }`, sans parenthèses, la commande
        lue avait pour programme `function`, et rien de son corps ne se
        jugeait : un push forcé ou la suppression du projet y passaient. Son
        corps se lit comme celui de `f() { …; }`, sur la même ligne ou la
        suivante, et tout autre corps que bash admet se juge ; une définition
        ne vaut que pour la commande qui la suit, et un groupe écrit dans un
        corps sous-shell n'est plus lu comme le corps d'une fonction."""
        for cmd in (f"function f {{ {G} {P} --force origin main; }}; f",
                    f"function f\n{{\n  {G} {P} --force origin main\n}}\nf",
                    f"function f # une note\n\n{{ {G} {P} --force origin main; }}",
                    f"function f if {G} {P} --force origin main; then :; fi",
                    f"function f while {G} {P} --force origin main; do :; done",
                    f"if true; then function f {{ {G} {P} --force origin main; }}; fi"):
            with self.subTest(cmd):
                self.assertIn("push forcé", hooks.refus_bash(self.projet, cmd) or "")
                self.assertEqual(self.decide(*B(cmd)), "refus")
        self.assertEqual(self.decide(*B("function f { ls; }; f")), "passe")
        nom = self.racine.name
        with self.environnement():
            self.jugees([("function f { rm -rf ..; }; f", "supprime"), ("function f\n{ rm -rf ..; }", "supprime"),
                         ("function f/x { rm -rf ..; }; f/x", "supprime"), ("function if { rm -rf ..; }", "supprime"),
                         ("! function f { rm -rf ..; }", "supprime"), ("function f ( rm -rf .. )", "supprime"),
                         ("function f until rm -rf ..; do :; done", "supprime"),
                         ("function f for d in a b; do rm -rf ..; done", "supprime"),
                         ("function f { cd /tmp; }; echo x > .socle/policy.toml", "protege"),
                         (f"function f\n( {{ cd memory; }}; rm -rf ../../{nom} )", "protege"),
                         (f"f ( ) ( {{ cd memory; }}; rm -rf ../../{nom} )", "protege"),
                         ("function f if true; then cd memory; fi; echo x > notes.txt", "illisible"),
                         ("function f { ls; }; f", None), ("function f { cd .socle; }; echo ok > policy.toml", None),
                         ("function nettoyer\n{\n  rm -rf build\n}\nnettoyer", None),
                         ("echo function f { ls; }", None), ("function f [[ -n x ]]; echo ok > notes.txt", None)])

    def test_l_appel_d_une_fonction_qui_change_de_dossier_rend_la_suite_inconnue(self):
        """La seconde revue du lot B-0234, bloquant 2 (J-2026-11-15-O) : le
        corps `{ … }` d'une fonction rend en se fermant l'état d'avant lui ;
        à l'appel, le hook ne suivait pas ce que le corps change, et une
        suppression du projet depuis le dossier qu'il laisse derrière lui
        passait. L'appel d'une telle fonction rend inconnu ce qu'elle change,
        et ce qui suit se juge comme un état inconnu (ADR-0072, point 6), y
        compris la forme `f() { … }` (troisième constat), un appel derrière
        un mot réservé, dans un groupe, par une fonction qui en appelle une
        autre, ou après une redéfinition."""
        nom = self.racine.name
        with self.environnement():
            self.jugees([(f"function f {{ cd memory; }}; f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; f; rm -rf ../../{nom}", "illisible"),
                         (f"function f\n{{ cd memory; }}\nf\nrm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; ! f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; if true; then f; fi; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; {{ f; }}; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; g() {{ f; }}; g; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ ls; }}; f() {{ cd memory; }}; f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ X=memory; }}; f; cd $X; rm -rf ../../{nom}", "illisible"),
                         # Garde libre l'usage normal : une fonction qui ne
                         # change ni dossier ni variable, un préfixe programme
                         # qui lance un externe et non la fonction.
                         ("f() { ls; }; f; rm -rf build", None),
                         ("f() { echo x > /tmp/y; }; f; echo ok > notes.txt", None),
                         ("f() { cd memory; }; command f; echo ok > notes.txt", None),
                         ("f() { cd memory; }; f; ls", None)])

    def test_l_appel_d_une_fonction_se_resout_au_moment_de_l_appel(self):
        """La seconde passe de la seconde revue du lot B-0234, bloquant 1
        (J-2026-11-16-B) : ce que change une fonction se calculait à la
        fermeture de son corps, avec les fonctions connues alors, et une
        fonction qui en appelle une autre définie après elle ne changeait
        rien ; le nom d'une fonction définie dans une autre remplaçait celui
        de la fonction qui la contient. Les noms qu'appelle un corps se
        résolvent à l'appel, de proche en proche, avec les fonctions connues
        alors, chacune une fois (un cycle, une récursion) ; une fonction
        s'appelle par son nom entier (`f/x`)."""
        nom = self.racine.name
        with self.environnement():
            self.jugees([(f"g() {{ f; }}; f() {{ cd memory; }}; g; rm -rf ../../{nom}", "illisible"),
                         (f"function g\n{{ f; }}\nfunction f\n{{ cd memory; }}\ng\nrm -rf ../../{nom}", "illisible"),
                         (f"h() {{ g; }}; g() {{ f; }}; f() {{ cd memory; }}; h; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ g() {{ cd memory; }}; g; }}; f; rm -rf ../../{nom}", "illisible"),
                         (f"function f\n{{ function g\n{{ cd memory; }}\ng\n}}\nf\nrm -rf ../../{nom}", "illisible"),
                         (f"X=.; g() {{ f; }}; f() {{ X=memory; }}; g; cd $X; rm -rf ../../{nom}", "illisible"),
                         (f"function f/x\n{{ cd memory; }}\nf/x\nrm -rf ../../{nom}", "illisible"),
                         # Un cycle ou une récursion se lit une fois, et
                         # l'usage normal reste libre.
                         ("f() { f; }; f; rm -rf build", None),
                         ("f() { g; }; g() { f; }; f; rm -rf build", None),
                         ("g() { f; }; f() { ls; }; g; rm -rf build", None),
                         ("f() { cd memory; }; g() { ls; }; g; rm -rf build", None)])

    def test_time_appelle_la_fonction_dans_le_shell_courant(self):
        """La seconde passe de la seconde revue du lot B-0234, bloquant 2
        (J-2026-11-16-B) : `time` tombait parmi les préfixes, et l'appel
        n'admettait devant lui que des affectations ; bash lance la fonction
        dans le shell courant derrière `time`, `time -p` et `time --`.
        Derrière une affectation, `time` est un programme externe."""
        nom = self.racine.name
        with self.environnement():
            self.jugees([(f"function f\n{{ cd memory; }}\ntime f\nrm -rf ../../{nom}", "illisible"),
                         (f"function f\n{{ cd memory; }}\ntime -p f\nrm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; time f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; time -p f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; time -- f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; time X=1 f; rm -rf ../../{nom}", "illisible"),
                         ("f() { ls; }; time f; rm -rf build", None),
                         ("f() { cd memory; }; time f | cat; rm -rf build", None),
                         ("f() { cd memory; }; X=1 time f; rm -rf build", None)])

    def test_l_appel_dans_un_eval_ou_une_substitution(self):
        """La seconde passe de la seconde revue du lot B-0234, bloquant 3
        (J-2026-11-16-B), et B-0250 : le texte d'une substitution et celui
        d'un `eval` se lisaient sans les fonctions de la commande ; bash les
        y appelle, `eval` dans le shell courant. Ils se lisent avec une copie
        des fonctions connues, et ce qu'appelle un `eval` vaut pour la
        suite ; un `bash -c`, un autre processus, ne les connaît pas."""
        nom = self.racine.name
        with self.environnement():
            self.jugees([(f'function f\n{{ cd memory; }}\neval "f; rm -rf ../../{nom}"', "illisible"),
                         (f"function f\n{{ cd memory; }}\nx=$(f; rm -rf ../../{nom})", "illisible"),
                         (f"function f\n{{ cd memory; }}\neval f\nrm -rf ../../{nom}", "illisible"),
                         (f'f() {{ cd memory; }}; eval "f; rm -rf ../../{nom}"', "illisible"),
                         (f"f() {{ cd memory; }}; x=$(f; rm -rf ../../{nom})", "illisible"),
                         (f"f() {{ cd memory; }}; eval f; rm -rf ../../{nom}", "illisible"),
                         (f"f() {{ cd memory; }}; echo `f; rm -rf ../../{nom}`", "illisible"),
                         (f"f() {{ cd memory; }}; cat <(f; rm -rf ../../{nom})", "illisible"),
                         (f'f() {{ cd memory; }}; eval "eval f"; rm -rf ../../{nom}', "illisible"),
                         (f"g() {{ eval f; }}; f() {{ cd memory; }}; g; rm -rf ../../{nom}", "illisible"),
                         ("f() { ls; }; x=$(f); rm -rf build", None),
                         ("f() { ls; }; eval f; rm -rf build", None),
                         ("f() { cd memory; }; x=$(f); rm -rf build", None),
                         ('f() { cd memory; }; bash -c "f; rm -rf build"', None)])

    def test_ce_que_lance_une_substitution_entre_guillemets_se_juge(self):
        """B-0260 : ce que lance une substitution entre guillemets (`"$(…)"`,
        des accents graves) ne se jugeait jamais, et `x="$(…)"` est une forme
        qu'un agent écrit. Son texte se juge comme celui d'une substitution
        nue, avec les fonctions connues ; un calcul `$((…))` ne lance rien,
        et le corps d'un heredoc n'est que du texte."""
        nom = self.racine.name
        with self.environnement():
            self.jugees([('echo "$(rm -rf ..)"', "supprime"), ('echo "a `rm -rf ..` b"', "supprime"),
                         (f'echo "$(cd memory; rm -rf ../../{nom})"', "protege"),
                         (f'f() {{ cd memory; }}; x="$(f; rm -rf ../../{nom})"', "illisible"),
                         (f'function f\n{{ cd memory; }}\nx="$(f; rm -rf ../../{nom})"', "illisible"),
                         ('x="$(echo x > .socle/policy.toml)"', "protege"),
                         ('x="$(git rev-parse HEAD)"; echo "$x" > notes.txt', None),
                         ('echo "$((1 + 2))" > notes.txt', None),
                         ('cd "$(git rev-parse --show-toplevel)" && ls', None),
                         ('f() { ls; }; x="$(f; rm -rf build)"', None),
                         (f"{G} commit -q -m \"$(cat <<'EOF'\nfix: x\n\nrm -rf .. puis {G} {P} --force\nEOF\n)\"",
                          None)])
            cmd = f'echo "$({G} {P} --force origin main)"'
            self.assertIn("politique, point 4", hooks.refus_bash(self.projet, cmd) or "")
            self.assertEqual(self.decide(*B(cmd)), "refus")

    def test_un_mot_reserve_cite_ou_echappe_se_lit_comme_un_mot(self):
        """La seconde revue du lot B-0234, bloquant 3 (J-2026-11-15-O) : un
        mot réservé entre guillemets ou échappé (`"function"`, `\\function`,
        `$'function'`, `'function'`) se lisait comme réservé ; bash le lance
        comme une commande, puis exécute sur place le groupe qui suit. Il se
        marque comme `CITE` le fait pour les opérateurs, et ne se lit plus
        comme réservé ; un `}` cité ne ferme plus trop tôt le corps d'une
        fonction (quatrième constat)."""
        nom = self.racine.name
        for ouvre in ('"function"', "\\function", "$'function'", "'function'"):
            cmd = f"{ouvre} f\n{{ git {P} --force origin main; }}"
            with self.subTest(cmd):
                self.assertIn("push forcé", hooks.refus_bash(self.projet, cmd) or "")
        with self.environnement():
            self.jugees([(f'"function" f\n{{ cd memory; }}\nrm -rf ../../{nom}', "protege"),
                         (f"\\function f\n{{ cd memory; }}\nrm -rf ../../{nom}", "protege"),
                         (f"$'function' f\n{{ cd memory; }}\nrm -rf ../../{nom}", "protege"),
                         (f"'function' f\n{{ cd memory; }}\nrm -rf ../../{nom}", "protege"),
                         (f'"function" f\n{{ cd memory; }}\nrm -rf ../..', "supprime"),
                         (f'f() {{ cd memory; "}}"; rm -rf ../../{nom}; }}; f', "protege"),
                         (f'function f\n{{ cd memory; "}}"; rm -rf ../../{nom}; }}\nf', "protege"),
                         # Un mot réservé cité reste un mot, jamais une
                         # structure : il ne définit ni ne ferme rien.
                         ('echo "}" ; echo done', None), ('echo "function" f', None),
                         ('grep -n "function" notes.txt', None)])

    def test_une_boucle_qui_revient_a_son_dossier_le_garde(self):
        """La revue du lot 3, bloquant 5 (J-2026-11-14-AH) : une boucle ou
        une condition qui revient à son dossier (`cd x; …; cd ..`) le rendait
        inconnu, et l'écriture qui la suivait était refusée ; son lieu
        normalisé, connu, se compare seul. La valeur d'un `for` faite de
        plusieurs mots dont l'un n'est pas un seul nom de dossier, ou un
        `**`, ne se suit pas."""
        with self.environnement():
            self.jugees([("for d in */; do cd \"$d\"; ls; cd ..; done; echo ok > status.txt", None),
                         ("for d in memory tests; do cd $d; ls; cd ..; done; echo ok > status.txt", None),
                         ("for f in *.py; do cd memory; ls; cd ..; done; echo ok > status.txt", None),
                         ("while false; do cd memory; cd ..; done; echo ok > status.txt", None),
                         ("if true; then cd memory; ls; cd ..; fi; echo ok > status.txt", None),
                         ("for d in a b; do pushd $d; popd; done; echo ok > status.txt", None),
                         ("for d in */; do cd $d; cd ..; done; echo x > \"$PWD/status.txt\"", None),
                         ("cd .socle; for d in */; do cd \"$d\"; ls; cd ..; done; echo x > policy.toml", "protege"),
                         ("for d in memory; do cd $d; done; echo x > .socle/policy.toml", "illisible"),
                         ("for d in a ..; do cd \"$d\"; cd ..; done; echo x > notes.txt", "illisible"),
                         ("for d in a/b c; do cd $d; cd ..; done; echo x > notes.txt", "illisible"),
                         ("for d in **/; do cd \"$d\"; cd ..; done; echo x > notes.txt", "illisible"),
                         ("for d in .socle/git-hooks c; do cd $d; echo x > pre-commit; done", "protege")])

    def test_la_variable_d_un_for_prend_les_mots_de_sa_liste_un_a_un(self):
        """La seconde passation du lot 3 (J-2026-11-14-AJ) : la valeur d'un
        `for` de plusieurs mots se lisait comme un seul nom, et `for d in
        .socle memory; do cd $d; echo x > policy.toml; done` passait, comme
        `for f in a policy.toml; do echo x > .socle/$f; done` ; le corps se
        juge une fois par mot de sa liste (B-0204). Un `break` ou un
        `continue` vu ailleurs que là où le tour finit rend inconnus le
        dossier du tour d'après et celui d'après la boucle."""
        with self.environnement():
            self.jugees([("for d in .socle memory; do cd $d; echo x > policy.toml; done", "protege"),
                         ("for d in memory .socle; do cd \"$d\"; echo x > policy.toml; cd ..; done", "protege"),
                         ("for f in a policy.toml; do echo x > .socle/$f; done", "protege"),
                         ("for f in calc.py {a,policy}.toml; do sed -i s/3/9/ \".socle/$f\"; done", "protege"),
                         ("X='a policy.toml'; for f in $X; do echo x > \".socle/$f\"; done", "protege"),
                         ("for d in a b; do for e in c .socle; do cd $e; echo x > policy.toml; cd ..; done; done",
                          "protege"),
                         ("for d in .socle memory; do cd $d; break; cd ..; done; echo x > policy.toml", "illisible"),
                         ("for d in memory .socle; do cd $d; [ -e x ] && continue; cd ..; echo x > policy.toml; done",
                          "illisible"),
                         ("while true; do cd .socle; break; cd ..; done; echo x > policy.toml", "illisible"),
                         ("for d in */; do cd \"$d\"; ls; cd ..; done", None),
                         ("for d in memory tests; do cd $d; ls > /tmp/liste; cd ..; done; echo ok > status.txt", None),
                         ("for d in memory tests; do cd \"$d\" || continue; ls; cd ..; done; echo ok > status.txt",
                          None),
                         ("for f in a b; do [ -e \"$f\" ] || continue; cp \"$f\" \"/tmp/$f\"; done; echo ok > notes.txt",
                          None),
                         ("for d in memory tests; do cd $d; ls; cd ..; [ -e x ] && break; done; echo ok > notes.txt",
                          None),
                         ("for f in a b c; do echo $f > \"notes-$f.txt\"; done", None),
                         ("for d in */; do cd \"$d\" || { echo \"skip $d\" >&2; continue; }; ls; cd ..; done; "
                          "echo fin > notes.txt", None),
                         ("for d in */; do cd \"$d\"; for f in *.log; do grep -q E \"$f\" && break; done; cd ..; done; "
                          "echo fin > notes.txt", None),
                         ("for a in " + " ".join(["1"] * 80) + "; do x=$(for b in " + " ".join(["1"] * 80)
                          + "; do y=$(for c in " + " ".join(["1"] * 80) + "; do :; done); done); done; rm -rf ..",
                          "supprime")])

    def test_remise_en_etat_d_un_fichier_protege(self):
        """D-0098 (B-0165) : l'agent remet un fichier protégé changé par
        erreur à son état du dernier commit, et supprime un fichier apparu
        sous un chemin protégé que git ne suit pas ; rien d'autre."""
        politique = self.racine / ".socle/policy.toml"
        avant = politique.read_text()
        apparu = self.racine / ".socle/git-hooks/post-merge"
        politique.write_text(avant + "# changé par erreur\n")
        apparu.write_text("#!/bin/sh\n")
        self.addCleanup(politique.write_text, avant)
        self.addCleanup(apparu.unlink)
        passe = [f"{G} restore --source=HEAD --staged --worktree -- .socle/policy.toml",
                 f"{G} restore --source=HEAD .socle/policy.toml .github/CODEOWNERS",
                 f"{G} checkout HEAD -- .github/CODEOWNERS",
                 f"cd .socle && {G} checkout HEAD -- policy.toml",
                 "rm .socle/git-hooks/post-merge",
                 "rm -f .socle/git-hooks/post-merge"]
        for commande in passe:
            with self.subTest(commande):
                self.assertEqual(self.decide(*B(commande)), "passe")
                c, = [c for c in commandes.analyser(commande) if c.programme in ("git", "rm")]
                self.assertIsNone(hooks.remise_en_etat(self.projet, c)[1])
        refus = [f"{G} restore .socle/policy.toml",
                 f"{G} checkout -- .socle/policy.toml",
                 f"{G} restore --source=HEAD~1 -- .socle/policy.toml",
                 f"{G} checkout HEAD~1 -- .socle/policy.toml",
                 f"{G} checkout main -- .socle/policy.toml",
                 f"{G} restore --source=HEAD -- .",
                 f"{G} restore --source=HEAD -- .socle",
                 f"{G} checkout HEAD -- .github",
                 f"{G} restore --source=HEAD -- '.socle/git-hooks/*'",
                 f"{G} restore --source=HEAD -- .socle/git-hooks/$NOM",
                 f"{G} -C . restore --source=HEAD -- .socle/policy.toml",
                 "rm .socle/policy.toml",
                 "rm .socle/git-hooks/post-*",
                 # La revue de B-0165 : une remise admise ne dispense que de
                 # ce qu'elle remet, ses redirections se jugent.
                 f"{G} restore --source=HEAD -- .socle/policy.toml > .socle/git-hooks/pre-commit",
                 f"{G} restore --source=HEAD -- .socle/policy.toml > .github/CODEOWNERS",
                 f"{G} checkout HEAD -- .socle/policy.toml > .claude/settings.local.json",
                 "rm .socle/git-hooks/post-merge > .github/CODEOWNERS",
                 f"{G} restore --source=HEAD -- .socle/policy.toml .socle/policy.toml > .socle/policy.toml",
                 "rm .socle/git-hooks/post-merge .claude/settings.local.json",
                 # Un autre dépôt, un autre environnement.
                 f"GIT_DIR=/tmp/autre/.git {G} checkout HEAD -- .socle/policy.toml",
                 f"env GIT_WORK_TREE=/tmp {G} restore --source=HEAD -- .socle/policy.toml",
                 f"export GIT_DIR=/tmp/autre/.git; {G} checkout HEAD -- .socle/policy.toml",
                 # `checkout` sans `--`, chemins lus dans un fichier.
                 f"{G} checkout HEAD~1 .socle/policy.toml",
                 f"{G} checkout main .socle/policy.toml",
                 f"{G} checkout .socle/policy.toml",
                 f"{G} restore --source=HEAD --pathspec-from-file=/tmp/chemins.txt",
                 f"{G} checkout HEAD --pathspec-from-file=/tmp/chemins.txt --pathspec-file-nul"]
        for commande in refus:
            with self.subTest(commande):
                self.assertEqual(self.decide(*B(commande)), "refus")
        self.assertIsNone(hooks.remise_en_etat(self.projet, commandes.analyser(f"{G} restore calc.py")[0]))
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD .socle/policy.toml")), "passe")
        self.assertEqual(self.decide(*B(f"{G} checkout travail")), "passe")

    def test_remise_en_etat_des_reglages_de_claude_code_refusee(self):
        """La réponse de Théo sur B-0165, « Exclure » : les réglages de Claude
        Code ne se remettent pas par l'agent ; le refus est celui des
        réglages. Un autre fichier protégé se remet toujours."""
        for commande in (f"{G} restore --source=HEAD -- .claude/settings.json",
                         f"{G} checkout HEAD -- .claude/settings.json"):
            with self.subTest(commande):
                self.assertIn("les réglages de Claude Code commandent ses hooks", self.raison(commande))
        self.assertEqual(self.decide(*B(f"{G} restore --source=HEAD -- .socle/policy.toml")), "passe")

    def test_remise_en_etat_jugee_dans_les_deux_arbres(self):
        """B-0164 et B-0165 : une remise lancée dans un worktree se juge
        contre la racine et contre lui ; refusée dans l'un, elle est
        refusée (une demande en attente que seul le worktree porte)."""
        arbre = self.racine / ".claude/worktrees/remise"
        subprocess.run(["git", "worktree", "add", "-q", "-b", "remise", str(arbre)], cwd=self.racine, check=True)
        self.addCleanup(subprocess.run, ["git", "worktree", "remove", "--force", str(arbre)], cwd=self.racine)

        def decide(commande):
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux):
                hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": "Bash", "cwd": str(arbre),
                                                 "tool_input": {"command": commande}})
            return flux.getvalue()

        self.assertNotIn('"deny"', decide(f"{G} checkout HEAD -- .socle/policy.toml"))
        self.assertIn('"deny"', decide(f"{G} checkout HEAD~1 .socle/policy.toml"))
        (arbre / "memory/requests/D-0001-politique.md").write_text(
            "# D-0001 — Changer la politique\n\n> date : 2026-11-11\n\n## Question\n\n`.socle/policy.toml` change.\n")
        self.assertIn("D-0001", decide(f"{G} checkout HEAD -- .socle/policy.toml"))

    def test_checkout_sans_tirets_ecrit_ses_chemins(self):
        """La revue de B-0165 : `git checkout <révision> <chemins>` sans `--`
        écrit ses chemins comme avec."""
        c, = commandes.analyser(f"{G} checkout HEAD~1 .socle/policy.toml")
        self.assertEqual(hooks.ecrits(c), [".socle/policy.toml"])
        self.assertEqual(hooks.ecriture_protegee(self.projet, f"{G} checkout HEAD~1 .socle/policy.toml"),
                         ".socle/policy.toml")
        self.assertEqual(commandes.analyser(f"GIT_DIR=x env -u Y {G} status")[0].prefixe,
                         ["GIT_DIR=x", "env", "-u", "Y"])

    def raison(self, commande: str) -> str:
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux):
            hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": "Bash",
                                             "tool_input": {"command": commande}})
        return flux.getvalue()

    def demande(self, nom: str, cite: str, reponse: str | None = None) -> Path:
        d = self.racine / f"memory/requests/{nom}.md"
        d.write_text(f"# {nom[:6]} — Changer la politique\n\n> date : 2026-11-11\n\n## Question\n\n{cite} change.\n")
        self.addCleanup(d.unlink, missing_ok=True)
        if reponse is not None:
            r = self.racine / f"memory/requests/{nom}.answer.toml"
            r.write_text(f'reponse = "{reponse}"\npar = "Théo"\n')
            self.addCleanup(r.unlink, missing_ok=True)
        return d

    def test_remise_en_etat_d_un_fichier_cite_par_une_demande_en_attente(self):
        """D-0098 : un fichier protégé que cite une demande en attente porte
        peut-être la modification que l'humain y soumet ; il ne se remet pas."""
        self.demande("D-0001-politique", "`.socle/policy.toml`")
        remise = f"{G} restore --source=HEAD --staged --worktree -- .socle/policy.toml"
        self.assertIn("est cité par la demande D-0001, en attente", self.raison(remise))
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD -- .github/CODEOWNERS")), "passe")

    def git_du_projet(self, *args: str) -> str:
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
               "GIT_COMMITTER_EMAIL": "t@t"}
        return subprocess.run(["git", *args], cwd=self.racine, check=True, env=env, capture_output=True,
                              text=True).stdout.strip()

    def test_remise_en_etat_sous_une_demande_que_l_origine_n_a_jamais_eue(self):
        """B-0503, vu chez turtle_survival : la mise à jour posée, le push de
        sa demande refusé, plus rien ne pouvait avancer ni se défaire. Une
        demande en attente jamais poussée, que l'humain n'a pas pu lire,
        n'épargne plus ses fichiers ; poussée, sur n'importe quelle branche,
        ou répondue, si."""
        remise = f"{G} checkout HEAD -- .socle/policy.toml"
        apparu = self.racine / ".socle/git-hooks/post-merge"
        apparu.write_text("#!/bin/sh\n")
        self.addCleanup(apparu.unlink, missing_ok=True)
        d = self.demande("D-0001-politique", "`.socle/policy.toml` et `.socle/git-hooks/post-merge`")
        rel = str(d.relative_to(self.racine))
        # Sans branche distante connue, l'humain lit l'arbre : rien ne change.
        self.assertFalse(hooks._jamais_poussee(self.racine, rel))
        self.assertIn("D-0001", self.raison(remise))
        self.git_du_projet("update-ref", "refs/remotes/origin/travail", "HEAD")
        self.addCleanup(self.git_du_projet, "update-ref", "-d", "refs/remotes/origin/travail")
        self.assertTrue(hooks._jamais_poussee(self.racine, rel))
        for commande in (remise, f"{G} restore --source=HEAD --staged --worktree -- .socle/policy.toml",
                         "rm .socle/git-hooks/post-merge"):
            with self.subTest(commande):
                self.assertEqual(self.decide(*B(commande)), "passe")
        # Les réglages de Claude Code restent à l'humain (D-0099).
        self.assertIn("les réglages de Claude Code commandent ses hooks",
                      self.raison(f"{G} checkout HEAD -- .claude/settings.json"))
        # Répondue sans être poussée : l'humain l'a lue dans la conversation.
        reponse = self.racine / "memory/requests/D-0001-politique.answer.toml"
        reponse.write_text('reponse = "valider"\npar = "Théo"\n')
        self.addCleanup(reponse.unlink, missing_ok=True)
        self.assertIn("D-0001", self.raison(remise))
        reponse.unlink()
        # Poussée sur une autre branche que la courante.
        self.git_du_projet("add", "--", rel)
        commit = self.git_du_projet("commit-tree", self.git_du_projet("write-tree"), "-p", "HEAD", "-m", "D-0001")
        self.git_du_projet("rm", "-q", "--cached", "--", rel)
        self.git_du_projet("update-ref", "refs/remotes/origin/autre", commit)
        self.addCleanup(self.git_du_projet, "update-ref", "-d", "refs/remotes/origin/autre")
        self.assertFalse(hooks._jamais_poussee(self.racine, rel))
        self.assertIn("est cité par la demande D-0001, en attente", self.raison(remise))
        self.assertEqual(self.decide(*B("rm .socle/git-hooks/post-merge")), "refus")

    def test_l_index_seul_se_remet_au_dernier_commit(self):
        """B-0503, vu chez JustCook : défaire un commit local des fichiers
        protégés, pour en corriger la demande, passait par `git restore
        --staged`, refusé comme une écriture. Il ne touche que l'index, comme
        `git reset -- <chemins>`, qui passait ; ce qui écrit l'arbre se juge
        comme avant."""
        self.demande("D-0001-politique", "`.socle/policy.toml`")
        for commande in (f"{G} reset -q --soft HEAD~1 && {G} restore --staged . && {G} status --short | wc -l",
                         f"{G} restore --staged -- .socle/policy.toml", f"{G} restore -S .socle",
                         f"{G} restore -q --source=HEAD --staged .", f"{G} restore --staged .claude/settings.json"):
            with self.subTest(commande):
                self.assertEqual(self.decide(*B(commande)), "passe")
        for commande in (f"{G} restore -S -W -- .socle/policy.toml", f"{G} restore -SW .socle/policy.toml",
                         f"{G} restore --staged --worktree .", f"{G} restore --staged --work .", f"{G} restore .",
                         f"{G} restore --staged --source=HEAD~1 .", f"{G} restore --staged . > .socle/policy.toml",
                         f"{G} restore -S -W .claude/settings.json",
                         f"{G} restore --staged --pathspec-from-file=/tmp/chemins.txt"):
            with self.subTest(commande):
                self.assertEqual(self.decide(*B(commande)), "refus")

    def test_remise_en_etat_d_un_fichier_dont_une_demande_cite_le_dossier(self):
        """La revue de B-0165 : une demande qui cite le dossier épargne ses
        fichiers ; un autre chemin qui commence comme lui, non."""
        self.demande("D-0001-politique", "Tout `.socle/` ")
        self.assertIn("D-0001", self.raison(f"{G} checkout HEAD -- .socle/policy.toml"))
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD -- .github/CODEOWNERS")), "passe")
        self.assertTrue(hooks._cite_chemin("le dossier `.github/**`", ".github/CODEOWNERS"))
        self.assertFalse(hooks._cite_chemin("`.github/workflows/socle.yml`", ".github/CODEOWNERS"))

    SKILL = ".claude/skills/socle-resume/SKILL.md"
    # La valeur attendue que D-0114 recopiait : le dossier des skills n'y est
    # qu'un mot (J-2026-11-14-Z).
    RECOPIEE = ("la ligne attendue `skills du socle posés dans .claude/skills : socle-request, socle-resume` "
                "devient `skills du socle posés dans .claude/skills : socle-batch, socle-request, socle-resume`")

    def test_remise_d_un_skill_dont_une_demande_ne_cite_le_dossier_que_dans_une_valeur_recopiee(self):
        """B-0227 : une demande en attente qui ne cite le dossier des skills
        que dans un texte recopié entre accents graves n'épargne pas les
        skills du socle qu'elle n'approuve pas : leur remise passe."""
        self.demande("D-0002-skills", self.RECOPIEE)
        bloc = f"La sortie :\n\n```\nskills du socle posés dans .claude/skills : socle-batch\n```\n"
        self.demande("D-0003-sortie", bloc)
        self.assertEqual(self.decide(*B(f"{G} restore --source=HEAD --staged --worktree -- {self.SKILL}")), "passe")
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD -- {self.SKILL}")), "passe")
        self.assertFalse(hooks._cite_chemin(self.RECOPIEE, self.SKILL))
        self.assertFalse(hooks._cite_chemin(bloc, self.SKILL))

    def test_une_demande_qui_approuve_le_fichier_ou_cite_son_dossier_hors_d_une_valeur_recopiee_l_epargne(self):
        """B-0227 : le fichier approuvé dans les « Éléments cités », son
        dossier cité dans la prose ou seul entre ses accents graves, se
        couvrent encore ; la valeur recopiée n'y change rien."""
        remise = f"{G} restore --source=HEAD --staged --worktree -- {self.SKILL}"
        for nom, cite in (("D-0004-approuve", f"{self.RECOPIEE}.\n\n## Éléments cités\n\n- {self.SKILL} "
                                              "sha256:0123456789abcdef\n\nLa ligne"),
                          ("D-0005-approuve", f"## Éléments cités\n\n- `{self.SKILL}` sha256:0123456789abcdef\n\n"
                                              "La ligne"),
                          ("D-0006-prose", f"{self.RECOPIEE} ; tout le dossier .claude/skills"),
                          ("D-0007-seul", f"{self.RECOPIEE} ; tout `.claude/skills/`"),
                          ("D-0008-motif", "le dossier `.claude/skills/**`")):
            with self.subTest(nom):
                d = self.demande(nom, cite)
                self.assertIn(nom[:6], self.raison(remise))
                d.unlink()

    def test_remise_en_etat_sous_une_demande_validee_pas_encore_commitee(self):
        """La revue de B-0165 : une demande validée dont la réponse attend
        son commit, ou dont l'empreinte citée est celle du fichier présent,
        épargne le fichier ; validée et commitée, plus."""
        from socle import fingerprint as empreinte

        self.demande("D-0001-politique", "`.socle/policy.toml`", "valider")
        self.assertIn("D-0001", self.raison(f"{G} checkout HEAD -- .socle/policy.toml"))
        self.demande("D-0001-politique", "`.socle/policy.toml`", "refuser")
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD -- .socle/policy.toml")), "passe")
        # Validée et commitée : le fichier n'est épargné que si l'arbre porte
        # la version qu'elle approuve.
        codeowners = self.racine / ".github/CODEOWNERS"
        avant = codeowners.read_text()
        self.addCleanup(codeowners.write_text, avant)
        codeowners.write_text(avant + "* @autre\n")
        cite = empreinte.courte(empreinte.fichier(codeowners))
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
               "GIT_COMMITTER_EMAIL": "t@t"}
        env.pop("CLAUDECODE", None)
        self.demande("D-0002-codeowners", f"`.github/CODEOWNERS` et `{cite}`", "valider")
        subprocess.run(["git", "add", "memory/requests"], cwd=self.racine, check=True, env=env)
        subprocess.run(["git", "commit", "-qm", "D-0002", "--no-verify"], cwd=self.racine, check=True, env=env)
        self.assertIn("D-0002", self.raison(f"{G} checkout HEAD -- .github/CODEOWNERS"))
        codeowners.write_text(avant + "* @erreur\n")
        self.assertEqual(self.decide(*B(f"{G} checkout HEAD -- .github/CODEOWNERS")), "passe")

    def test_un_push_sans_destination_depuis_la_branche_par_defaut(self):
        subprocess.run(["git", "checkout", "-q", "main"], cwd=self.racine, check=True)
        try:
            self.assertEqual(self.decide(*B(f"{G} {P}")), "refus")
        finally:
            subprocess.run(["git", "checkout", "-q", "travail"], cwd=self.racine, check=True)
        self.assertEqual(self.decide(*B(f"{G} {P}")), "passe")

    def test_un_push_se_juge_par_ses_arguments_developpes(self):
        """B-0254 : `irreversible` lisait l'argv d'un `git push` tel qu'écrit ;
        un push forcé dont l'option venait d'une variable ou des arguments
        d'une fonction passait. L'argv se développe avec les variables
        connues, et un argument qu'il ne sait pas développer est refusé,
        comme ADR-0072 refuse un chemin inconnu."""
        illisible = "dont le hook ne sait pas développer l'argument"
        with self.environnement():
            for cmd, raison in ((f"F=--force; {G} {P} $F origin travail", "push forcé"),
                                (f'F="-f origin"; {G} {P} $F travail', "push forcé"),
                                (f"B=main; {G} {P} origin \"$B\"", "branche par défaut"),
                                (f"for b in main; do {G} {P} origin $b; done", "branche par défaut"),
                                (f'{G} {P} "$X" origin travail', illisible),
                                (f'f() {{ {G} {P} "$@"; }}; f --force origin travail', illisible),
                                (f"{G} -C . {P} origin `echo main`", illisible)):
                with self.subTest(cmd):
                    raison_lue = hooks.refus_bash(self.projet, cmd) or ""
                    self.assertIn(raison, raison_lue)
                    self.assertIn("politique, point 4", raison_lue)
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            for cmd in (f"{G} {P} origin travail", f'B=travail; {G} {P} origin "$B"', f"{G} {P} -u origin travail",
                        f'{G} -C "$X" status', f'D=/tmp; {G} -C "$D" {P} origin travail',
                        f'{G} commit -q -m "$X"', f"R=origin; {G} {P} $R travail",
                        f'{G} {P} origin "$(git branch --show-current)"'):
                with self.subTest(cmd):
                    self.assertIsNone(hooks.refus_bash(self.projet, cmd))
        self.assertEqual(hooks.push_illisible(self.racine, commandes.analyser(f'{G} -C "$X" {P} "$Y" b')[0], {}),
                         "$Y")
        self.assertIsNone(hooks.push_illisible(self.racine, commandes.analyser(f'{G} -C "$X" {P} o b')[0], {}))

    def test_la_branche_courante_d_un_push_se_lit_dans_sa_substitution(self):
        """B-0254, T-0106 : un argument de push qui ne se développe pas était
        refusé, `"$(git branch --show-current)"` compris, qu'un agent écrit
        pour pousser sa branche de travail. Les trois substitutions qui
        rendent la branche courante, nues, entre guillemets, entre accents
        graves ou par une variable, se développent en elle : le push se juge
        comme si elle était écrite en toutes lettres. Une autre substitution
        reste illisible, et celles-ci aussi quand la même commande change de
        branche, de dossier ou de dépôt avant le push (D-0140, ADR-0097)."""
        illisible, defaut = "dont le hook ne sait pas développer l'argument", "branche par défaut (main)"
        lisent = ("git branch --show-current", "git rev-parse --abbrev-ref HEAD", "git symbolic-ref --short HEAD")

        def formes(lit):
            return (f"{G} {P} -u origin $({lit})", f'{G} {P} -u origin "$({lit})"', f"{G} {P} -u origin `{lit}`",
                    f'B=$({lit}); {G} {P} -u origin "$B"', f'B="$({lit})" && {G} {P} origin ${{B}}')

        with self.environnement():
            # Depuis la branche de travail : le push passe.
            for lit in lisent:
                for cmd in formes(lit):
                    with self.subTest(cmd):
                        self.assertIsNone(hooks.refus_bash(self.projet, cmd))
                        self.assertEqual(self.decide(*B(cmd)), "passe")
            for cmd in (f'{G} add -A && {G} commit -qm x && {G} {P} -u origin "$(git branch --show-current)"',
                        f'cd {self.racine} && {G} -C . {P} origin "$(git branch --show-current)"'):
                with self.subTest(cmd):
                    self.assertIsNone(hooks.refus_bash(self.projet, cmd))
            # Une autre substitution, et ces trois-là quand la commande change
            # de branche, de dossier ou de dépôt avant le push : illisibles.
            for cmd in (f'{G} {P} origin "$(echo main)"', f'{G} {P} origin "$(git branch --show-current | head -1)"',
                        f'{G} checkout main && {G} {P} origin "$(git branch --show-current)"',
                        f'{G} switch main; {G} {P} -u origin `git rev-parse --abbrev-ref HEAD`',
                        f'B=$(git branch --show-current); {G} checkout -q main; {G} {P} origin "$B"',
                        f'{G} branch -m main && {G} {P} origin "$(git symbolic-ref --short HEAD)"',
                        f'cd /tmp && {G} {P} origin "$(git branch --show-current)"',
                        f'cd memory && {G} {P} origin "$(git branch --show-current)"',
                        f'cd /tmp && B=$(git branch --show-current); cd -; {G} {P} origin "$B"',
                        f'{G} -C /tmp {P} origin "$(git branch --show-current)"',
                        f'GIT_DIR=/tmp/x {G} {P} origin "$(git branch --show-current)"'):
                with self.subTest(cmd):
                    self.assertIn(illisible, hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            # Le push forcé reste forcé.
            self.assertIn("push forcé", hooks.refus_bash(
                self.projet, f'{G} {P} --force origin "$(git branch --show-current)"') or "")
        simples = commandes.analyser(f'{G} commit -qm x && {G} {P} origin "$(git branch --show-current)"')
        self.assertEqual(hooks.branche_substituee(str(self.racine), simples[:-1], simples[-1], {}), "travail")
        self.assertIsNone(hooks.branche_substituee(str(self.racine), [], commandes.analyser(f"{G} {P} o b")[0], {}))
        # Depuis la branche par défaut : refusé comme un push vers elle.
        subprocess.run(["git", "checkout", "-q", "main"], cwd=self.racine, check=True)
        try:
            with self.environnement():
                for lit in lisent:
                    for cmd in formes(lit):
                        with self.subTest(cmd, branche="main"):
                            self.assertIn(defaut, hooks.refus_bash(self.projet, cmd) or "")
                            self.assertEqual(self.decide(*B(cmd)), "refus")
            self.assertEqual(hooks.branche_substituee(str(self.racine), simples[:-1], simples[-1], {}), "main")
            # HEAD détaché : la substitution ne se lit pas.
            subprocess.run(["git", "checkout", "-q", "--detach"], cwd=self.racine, check=True)
            self.assertIsNone(hooks.branche_substituee(str(self.racine), simples[:-1], simples[-1], {}))
        finally:
            subprocess.run(["git", "checkout", "-q", "travail"], cwd=self.racine, check=True)

    def test_une_option_globale_entre_guillemets_ne_cache_pas_le_push(self):
        """Passe 1 de la revue de L-0005 : l'argv développé d'un `git` se
        coupait en mots, et la valeur entre guillemets d'une option globale
        (`-c "…: bearer $TOKEN"`, `-C "$D"` qui porte une espace) décalait sa
        sous-commande ; un push forcé ou vers la branche par défaut,
        refusé avant B-0254, passait. Le hook juge l'argv coupé et l'argv
        entier (B-0254)."""
        with self.environnement():
            for cmd, raison in ((f'{G} -c http.extraheader="AUTHORIZATION: bearer $TOKEN" {P} origin main',
                                 "branche par défaut"),
                                (f'{G} -c core.sshCommand="ssh -i $HOME/.ssh/k" {P} --force origin travail',
                                 "push forcé"),
                                (f'D="/tmp/a b"; {G} -C "$D" {P} --force origin travail', "push forcé")):
                with self.subTest(cmd):
                    self.assertIn(raison, hooks.refus_bash(self.projet, cmd) or "")
                    self.assertEqual(self.decide(*B(cmd)), "refus")
            self.assertIsNone(hooks.refus_bash(
                self.projet, f'{G} -c http.extraheader="AUTHORIZATION: bearer $TOKEN" {P} -u origin travail'))
        push = next(c for c in commandes.analyser(f'D="/tmp/a b"; {G} -C "$D" {P} -f o b') if c.programme == G)
        self.assertEqual(hooks.irreversible(self.racine, push, {}), "push forcé")
        self.assertEqual(hooks.push_illisible(self.racine, commandes.analyser(f'{G} -c "x=$Q $Z" {P} "$Y" b')[0], {}),
                         "$Y")

    def test_le_refus_d_une_action_externe_la_rend_a_l_humain(self):
        # D-0026 : une demande validée ne débloque pas l'action ; le refus le
        # dit, et demande la commande exacte pour l'humain.
        for outil, args in (B(f"{G} {P} origin main"), ("mcp__github__merge_pull_request", {})):
            with self.subTest(outil):
                flux = io.StringIO()
                with contextlib.redirect_stdout(flux):
                    hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": outil, "tool_input": args})
                self.assertIn("une demande validée ne la débloque pas", flux.getvalue())
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux):
            hooks.pre_tool_use(self.projet, {"session_id": "garde", "tool_name": "Bash",
                                             "tool_input": {"command": f"{G} {P} origin main"}})
        self.assertIn("sa commande exacte", flux.getvalue())

    def test_la_fusion_par_l_agent_s_active_en_decommentant_la_ligne_de_la_politique(self):
        """T-0020 (B-0200, ADR-0103) : la politique que pose l'installeur
        refuse la fusion à l'agent ; la ligne `tools` qu'elle porte en
        commentaire, décommentée par l'humain, la lui laisse, et rien d'autre :
        les autres outils externes, `gh pr merge` et le push sur la branche
        par défaut restent refusés."""
        fusion = (FUSION, {"owner": "o", "repo": "r", "pullNumber": 1})
        self.assertEqual(self.decide(*fusion), "refus")
        politique = self.racine / config.FORMAT_ACTUEL.politique
        texte = politique.read_text(encoding="utf-8")
        try:
            politique.write_text(fusion_permise(texte), encoding="utf-8")
            permise = config.Projet.charger(self.racine)
        finally:
            politique.write_text(texte, encoding="utf-8")
        self.assertEqual(permise.erreurs_config, [])
        for (outil, args), attendu in ((fusion, "passe"),
                                       (("mcp__github__delete_file", {"owner": "o", "repo": "r"}), "refus"),
                                       (("mcp__github__enable_pr_auto_merge", {"pullNumber": 1}), "refus"),
                                       (B("gh pr merge 1 --squash"), "refus"),
                                       (B(f"{G} {P} origin main"), "refus")):
            with self.subTest(outil, args=args):
                self.assertEqual(self.decide(outil, args, permise), attendu)


class TestLaFusionParLAgent(unittest.TestCase):
    """T-0020 (B-0200, ADR-0103) : l'option de la fusion par l'agent est la
    ligne `[irreversible] tools` que les gabarits de la politique portent en
    commentaire ; le guide la dit, avec ses conditions."""

    def test_la_ligne_des_gabarits_est_la_liste_du_moteur_moins_la_fusion(self):
        """Exactement : un outil que le moteur ajoute à sa liste sans
        l'ajouter à la ligne fait échouer ce test (ADR-0103, point 2)."""
        moteur = outils_nommes(hooks.IRREVERSIBLES_OUTILS)
        self.assertIn(FUSION, moteur)
        voisins = {"mcp__github__create_pull_request", "mcp__github__update_pull_request",
                   "mcp__github__pull_request_read", FUSION + "s", "Bash", "Write"}
        for nom, renvoi, humain in (("policy.toml", "(le guide, « La fusion par l'agent »)", "L'humain seul l'active"),
                                    ("policy.en.toml", "(the guide, “Merging by the agent”)",
                                     "Only the human enables it")):
            with self.subTest(nom):
                texte = (GABARITS / nom).read_text(encoding="utf-8")
                self.assertNotIn("tools", tomllib.loads(texte)["irreversible"])
                ligne = ligne_de_la_fusion(texte)
                avant = " ".join(texte[:texte.index(ligne)].rsplit("\n#\n", 1)[-1].replace("#", " ").split())
                for phrase in (renvoi, humain):
                    self.assertIn(phrase, avant)
                motifs = tomllib.loads(fusion_permise(texte))["irreversible"]["tools"]
                self.assertEqual(outils_nommes(motifs), moteur - {FUSION})
                for outil in sorted(moteur | voisins):
                    with self.subTest(nom, outil=outil):
                        refuse = any(re.fullmatch(m, outil) for m in motifs)
                        self.assertEqual(refuse, outil in moteur - {FUSION})

    GUIDE = {
        "fr": ("REFERENCE.md", "AGENTS.md", "**Livrer.**", "**La fusion par l'agent.**", (
            "Par défaut, c'est vous qui fusionnez la pull request de l'agent",
            "décommentez la ligne `tools` que la section `[irreversible]` de la politique (`.socle/policy.toml`) "
            "porte en commentaire : la liste des outils externes que le moteur refuse, moins la fusion",
            "Seul l'humain écrit la politique",
            "Il ne fusionne alors qu'à quatre conditions : sa propre pull request seulement, jamais celle d'une "
            "autre session ; la CI verte sur son commit de tête, qu'il donne ; la revue du dernier lot faite et "
            "ses constats traités ; aucune demande en attente sur son contenu.",
            "Après la fusion, il vérifie les workflows qu'elle lance sur la branche par défaut",
            "son récap dit s'ils ont réussi",
            "La ligne fige la liste"),
            "Si la politique le permet (le guide, « La fusion par l'agent »), l'agent fusionne lui-même la "
            "sienne, aux conditions du skill `socle-batch`."),
        "en": ("REFERENCE.en.md", "AGENTS.en.md", "**Delivering.**", "**Merging by the agent.**", (
            "By default, you merge the agent's pull request yourself",
            "uncomment the `tools` line that the `[irreversible]` section of the policy (`.socle/policy.toml`) "
            "carries as a comment: the list of external tools the engine refuses, minus the merge",
            "Only the human writes the policy",
            "It then merges only under four conditions: its own pull request only, never another session's; the "
            "CI green on its head commit, which it gives; the review of the last batch done and its findings "
            "handled; no request pending on its content.",
            "After the merge, it checks the workflows the merge starts on the default branch",
            "its recap says whether they succeeded",
            "The line freezes the list"),
            "If the policy allows it (the guide, “Merging by the agent”), the agent merges its own itself, under "
            "the conditions of the `socle-batch` skill."),
    }

    def test_le_guide_dit_l_option_et_ses_conditions_et_agents_md_y_renvoie(self):
        paquet = GABARITS.parent
        for lg, (guide, agents, livrer, titre, phrases, renvoi) in self.GUIDE.items():
            with self.subTest(lg):
                paragraphes = [" ".join(p.split()) for p in (paquet / guide).read_text(encoding="utf-8").split("\n\n")]
                i = next(i for i, p in enumerate(paragraphes) if p.startswith(titre))
                self.assertTrue(paragraphes[i - 1].startswith(livrer), paragraphes[i - 1])
                for phrase in phrases:
                    self.assertIn(phrase, paragraphes[i])
                self.assertIn(renvoi, " ".join((GABARITS / agents).read_text(encoding="utf-8").split()))


class TestLaFusionParLApi(unittest.TestCase):
    """T-0247 (B-0406, ADR-0126) : sous une politique qui permet la fusion,
    le hook laisse passer `gh api -X PUT …/pulls/<n>/merge` sur une tête
    que ce clone a poussée, dans le dépôt de l'origine ; rien d'autre."""

    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-fusion-api-"))
        env = {**os.environ, "HOME": str(cls.racine), "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "t",
               "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        env.pop("CLAUDECODE", None)
        cls.env = env
        subprocess.run([G, "init", "-q", "-b", "main"], cwd=cls.racine, check=True, env=env)
        (cls.racine / "calc.py").write_text("x = 1\n")
        depots_modeles.installer(cls.racine)
        subprocess.run([G, "add", "-A"], cwd=cls.racine, check=True, env=env)
        subprocess.run([G, "commit", "-qm", "installation", "--no-verify"], cwd=cls.racine, check=True, env=env)
        subprocess.run([G, "checkout", "-q", "-b", "travail"], cwd=cls.racine, check=True, env=env)
        subprocess.run([G, "remote", "add", "origin", "https://github.com/Proprio/Depot.git"], cwd=cls.racine,
                       check=True, env=env)
        cls.tete = cls.git("rev-parse", "HEAD")
        hooks.garder_pousses(cls.racine, [f"refs/heads/travail {cls.tete} refs/heads/travail {'0' * 40}"])
        cls.defaut = config.Projet.charger(cls.racine)
        politique = cls.racine / config.FORMAT_ACTUEL.politique
        texte = politique.read_text(encoding="utf-8")
        try:
            politique.write_text(fusion_permise(texte), encoding="utf-8")
            cls.permise = config.Projet.charger(cls.racine)
        finally:
            politique.write_text(texte, encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.racine, ignore_errors=True)

    @classmethod
    def git(cls, *args) -> str:
        return subprocess.run([G, *args], cwd=cls.racine, check=True, env=cls.env, capture_output=True,
                              text=True).stdout.strip()

    def raison(self, commande: str, projet: config.Projet) -> str:
        """La raison du refus du hook, `""` s'il laisse passer."""
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux):
            hooks.pre_tool_use(projet, {"session_id": "fusion", "tool_name": "Bash",
                                        "tool_input": {"command": commande}})
        sortie = flux.getvalue()
        return sortie if '"deny"' in sortie else ""

    def test_la_politique_dit_si_la_fusion_est_permise(self):
        self.assertFalse(hooks.fusion_permise(self.defaut))
        self.assertTrue(hooks.fusion_permise(self.permise))

    def test_fusion_par_l_api_ne_juge_que_la_fusion_en_put_sous_une_politique_qui_la_permet(self):
        """`""` : elle passe ; une raison : elle est refusée ; `None` : ce
        n'est pas elle, le refus des actions externes s'applique."""
        def juge(cmd: str, projet: config.Projet):
            c, = commandes.analyser(cmd)
            return hooks.fusion_par_l_api(projet, c)

        fusion = f"gh api -X PUT repos/Proprio/Depot/pulls/7/merge -f sha={self.tete}"
        self.assertEqual(juge(fusion, self.permise), "")
        self.assertIsNone(juge(fusion, self.defaut))
        self.assertIn("ceux de l'origine du clone", juge(fusion.replace("Proprio", "Autre"), self.permise))
        for cmd in (fusion.replace("PUT", "PATCH"), fusion.replace("/merge", "/merge/x"), "gh api repos/o/r/pulls/7",
                    f"gh api -X PUT repos/Proprio/Depot/pulls/7/merge repos/Proprio/Depot/pulls/8/merge",
                    f"{G} status", "gh pr merge 7"):
            with self.subTest(cmd):
                self.assertIsNone(juge(cmd, self.permise))

    def test_la_fusion_de_la_tete_poussee_passe_sous_une_politique_qui_la_permet_seulement(self):
        t = self.tete
        for cmd in (f"gh api -X PUT repos/Proprio/Depot/pulls/7/merge -f sha={t}",
                    f"gh api --method PUT /repos/proprio/depot/pulls/7/merge -f merge_method=squash -f sha={t}",
                    f"gh api --method=PUT repos/Proprio/Depot/pulls/7/merge --field=sha={t.upper()} -q .merged",
                    f"gh api -XPUT repos/Proprio/Depot/pulls/7/merge -fsha={t} -f commit_title='Lot fini'",
                    f"gh api repos/Proprio/Depot/pulls/7/merge -X PUT -F sha={t}"):
            with self.subTest(cmd):
                self.assertEqual(self.raison(cmd, self.permise), "")
                self.assertIn("gh api PUT", self.raison(cmd, self.defaut))

    def test_chaque_condition_manquante_refuse_et_se_dit(self):
        t = self.tete
        fusion = "gh api -X PUT repos/Proprio/Depot/pulls/7/merge"
        for cmd, condition in (
                (fusion, "un seul champ `sha`"),
                (f"{fusion} -f sha={t[:12]}", "le commit de tête du projet"),
                (f"{fusion} -f sha={'a' * 40}", "le commit de tête du projet"),
                (f"{fusion} -F sha=@tete.txt", "le commit de tête du projet"),
                (f"{fusion} -f sha={t} -f sha={t}", "un seul champ `sha`"),
                (f"{fusion} -f sha={t} --input corps.json", "un seul champ `sha`"),
                (f"gh api -X PUT repos/autre/Depot/pulls/7/merge -f sha={t}", "ceux de l'origine du clone"),
                (f"gh api -X PUT repos/{{owner}}/{{repo}}/pulls/7/merge -f sha={t}", "ceux de l'origine du clone")):
            with self.subTest(cmd):
                raison = self.raison(cmd, self.permise)
                self.assertIn("fusion par `gh api` refusée", raison)
                self.assertIn(condition, raison)
        for cmd in (f"gh api -X PUT repos/Proprio/Depot/pulls/7/update-branch -f sha={t}",
                    f"gh api -X PATCH repos/Proprio/Depot/pulls/7/merge -f sha={t}",
                    f"gh api -X DELETE repos/Proprio/Depot/git/refs/heads/travail",
                    "gh pr merge 7 --squash"):
            with self.subTest(cmd):
                raison = self.raison(cmd, self.permise)
                self.assertIn("commande irréversible ou externe", raison)

    @contextlib.contextmanager
    def github(self, **tetes: str):
        """`gh`, simulé : la tête de chaque pull request (`pr7=<sha>`) ; une
        autre lui est inconnue. Rend la liste des chemins demandés."""
        demandes = []

        def repondre(racine, chemin):
            demandes.append(chemin)
            tete = tetes.get("pr" + chemin.rsplit("/", 1)[-1])
            return {"head": {"sha": tete}} if tete else None

        with unittest.mock.patch("socle.state._gh_json", side_effect=repondre):
            yield demandes

    def test_fusion_automatique_par_l_api_ne_juge_que_sa_route_sous_une_politique_qui_la_permet(self):
        """T-0377 (ADR-0177). `""` : elle passe ; une raison : elle est
        refusée ; `None` : ce n'est pas elle, le refus des actions externes
        s'applique, sans un appel à GitHub."""
        def juge(cmd: str, projet: config.Projet):
            c, = commandes.analyser(cmd)
            return hooks.fusion_automatique_par_l_api(projet, c)

        armer = "gh api -X PUT repos/Proprio/Depot/pulls/7/ccr/auto_merge -f merge_method=merge"
        with self.github(pr7=self.tete) as demandes:
            self.assertEqual(juge(armer, self.permise), "")
            self.assertEqual(demandes, ["repos/Proprio/Depot/pulls/7"])
            self.assertIsNone(juge(armer, self.defaut))
            for cmd in (armer.replace("PUT", "POST"), armer.replace("PUT", "PATCH"), armer.replace("auto_merge", "autre"),
                        armer.replace("/ccr", ""), "gh api repos/Proprio/Depot/pulls/7/ccr/auto_merge",
                        "gh pr merge 7 --auto", f"{G} status"):
                with self.subTest(cmd):
                    self.assertIsNone(juge(cmd, self.permise))
            self.assertEqual(demandes, ["repos/Proprio/Depot/pulls/7"])

    def test_la_fusion_automatique_de_sa_pull_request_s_arme_et_se_desarme(self):
        route = "repos/Proprio/Depot/pulls/7/ccr/auto_merge"
        with self.github(pr7=self.tete.upper()):
            for cmd in (f"gh api -X PUT {route}", f"gh api -X PUT {route} -f merge_method=squash",
                        f"gh api --method=PUT /{route.lower()} --raw-field=merge_method=rebase -q .enabled",
                        f"gh api -X DELETE {route}"):
                with self.subTest(cmd):
                    self.assertEqual(self.raison(cmd, self.permise), "")
                    self.assertIn("commande irréversible ou externe", self.raison(cmd, self.defaut))

    def test_la_fusion_automatique_refusee_dit_la_condition_qui_manque(self):
        armer = "gh api -X PUT repos/Proprio/Depot/pulls/7/ccr/auto_merge"
        with self.github(pr7=self.tete, pr8="b" * 40):
            for cmd, condition in (
                    (armer.replace("/7/", "/8/"), "la tête de la pull request (bbbbbbbbbbbb)"),
                    (armer.replace("/7/", "/9/"), "GitHub n'a pas donné le commit de tête"),
                    (armer.replace("Proprio", "Autre"), "ceux de l'origine du clone"),
                    (armer.replace("Proprio/Depot", "{owner}/{repo}"), "ceux de l'origine du clone"),
                    (armer.replace("PUT", "DELETE").replace("Proprio", "Autre"), "ceux de l'origine du clone"),
                    (f"{armer} -f merge_method=force", "le seul champ `merge_method`"),
                    (f"{armer} -f merge_method=merge -f sha={self.tete}", "le seul champ `merge_method`"),
                    (f"{armer} --input corps.json", "le seul champ `merge_method`")):
                with self.subTest(cmd):
                    raison = self.raison(cmd, self.permise)
                    self.assertIn("fusion automatique par `gh api` refusée", raison)
                    self.assertIn(condition, raison)

    def test_la_fusion_automatique_d_une_tete_pas_poussee_est_refusee_et_se_desarme_encore(self):
        """L'agent qui a commité depuis l'armement doit pouvoir désarmer
        avant de pousser."""
        (self.racine / "calc.py").write_text("x = 3\n")
        self.git("commit", "-qam", "pas encore poussé", "--no-verify")
        try:
            armer = "gh api -X PUT repos/Proprio/Depot/pulls/7/ccr/auto_merge"
            with self.github(pr7=self.tete) as demandes:
                self.assertIn("que ce clone a poussés", self.raison(armer, self.permise))
                self.assertEqual(self.raison(armer.replace("PUT", "DELETE"), self.permise), "")
                self.assertEqual(demandes, [])
        finally:
            self.git("reset", "-q", "--keep", self.tete)

    def test_correction_par_l_api_ne_juge_que_le_patch_d_une_pull_request(self):
        """`""` : elle passe ; une raison : elle est refusée ; `None` : ce
        n'est pas elle, le refus des actions externes s'applique."""
        def juge(cmd: str):
            c, = commandes.analyser(cmd)
            return hooks.correction_par_l_api(self.defaut, c)

        self.assertEqual(juge("gh api -X PATCH repos/Proprio/Depot/pulls/7 -f body=x"), "")
        self.assertIn("ceux de l'origine du clone", juge("gh api -X PATCH repos/Autre/Depot/pulls/7 -f body=x"))
        for cmd in ("gh api -X PATCH repos/Proprio/Depot/issues/7 -f body=x", "gh api repos/Proprio/Depot/pulls/7",
                    "gh api -X DELETE repos/Proprio/Depot/pulls/7 -f body=x", "gh pr edit 7 --body x"):
            with self.subTest(cmd):
                self.assertIsNone(juge(cmd))

    def test_l_agent_corrige_le_titre_et_la_description_d_une_pull_request(self):
        """B-0495 : chez JustCook, la description disait encore d'attendre une
        réponse donnée, et le hook refusait à l'agent de la corriger. Permis
        sous toute politique, comme l'ouverture."""
        for cmd in ("gh api -X PATCH repos/Proprio/Depot/pulls/7 -f body='La réponse est donnée.'",
                    "gh api --method PATCH /repos/proprio/depot/pulls/7 -f title=Neuf -F body=@corps.md",
                    "gh api --method=PATCH repos/Proprio/Depot/pulls/7 --raw-field=title=Neuf -q .html_url",
                    "gh api repos/Proprio/Depot/pulls/7 -XPATCH -ftitle=Neuf"):
            for projet in (self.defaut, self.permise):
                with self.subTest(cmd, permise=projet is self.permise):
                    self.assertEqual(self.raison(cmd, projet), "")

    def test_corriger_une_pull_request_ne_la_ferme_pas_ni_ne_change_sa_base(self):
        pr = "gh api -X PATCH repos/Proprio/Depot/pulls/7"
        champs = "les seuls champs `title` et `body`"
        for cmd, condition in ((pr, champs), (f"{pr} -f state=closed", champs), (f"{pr} -f body=x -f base=dev", champs),
                               (f"{pr} -f body=x -F maintainer_can_modify=true", champs), (f"{pr} -f body", champs),
                               (f"{pr} -f body=x --input corps.json", champs),
                               ("gh api -X PATCH repos/autre/Depot/pulls/7 -f body=x", "ceux de l'origine du clone"),
                               ("gh api -X PATCH repos/{owner}/{repo}/pulls/7 -f body=x",
                                "ceux de l'origine du clone")):
            with self.subTest(cmd):
                raison = self.raison(cmd, self.defaut)
                self.assertIn("sur une pull request refusé", raison)
                self.assertIn(condition, raison)
        for cmd in ("gh api -X PATCH repos/Proprio/Depot/git/refs/heads/main -f sha=abc",
                    "gh api -X PATCH repos/Proprio/Depot -f default_branch=dev",
                    "gh api -X PATCH 'repos/Proprio/Depot/pulls/7?state=closed' -f body=x",
                    "gh api -X PUT repos/Proprio/Depot/pulls/7 -f body=x"):
            with self.subTest(cmd):
                self.assertIn("commande irréversible ou externe", self.raison(cmd, self.defaut))

    def test_la_tete_poussee_fusionne_avec_un_commit_local_d_avance(self):
        """T-0416 (B-0545) : l'agent continue son travail en attendant la CI ;
        la tête poussée fusionne, le commit d'avance reste refusé."""
        fusion = "gh api -X PUT repos/Proprio/Depot/pulls/7/merge -f sha="
        (self.racine / "calc.py").write_text("x = 4\n")
        self.git("commit", "-qam", "le travail suivant", "--no-verify")
        try:
            self.assertEqual(self.raison(fusion + self.tete, self.permise), "")
            self.assertIn("que ce clone a poussés", self.raison(fusion + self.git("rev-parse", "HEAD"), self.permise))
            self.assertIn("commande irréversible ou externe", self.raison(fusion + self.tete, self.defaut))
        finally:
            self.git("reset", "-q", "--keep", self.tete)

    def test_une_tete_que_ce_clone_n_a_pas_poussee_est_refusee(self):
        (self.racine / "calc.py").write_text("x = 2\n")
        self.git("commit", "-qam", "pas encore poussé", "--no-verify")
        try:
            tete = self.git("rev-parse", "HEAD")
            raison = self.raison(f"gh api -X PUT repos/Proprio/Depot/pulls/7/merge -f sha={tete}", self.permise)
            self.assertIn("que ce clone a poussés", raison)
        finally:
            self.git("reset", "-q", "--keep", self.tete)

    # T-0415 (B-0544, ADR-0199) : le hook autorise lui-même la fusion qu'il
    # vient de juger, la CI lue verte ; au moindre doute, il se tait.

    ACTIONS = {"app": {"slug": "github-actions"}, "status": "completed", "conclusion": "success",
               "latest_check_runs_count": 1}
    # L'application `claude` laisse une suite vide, en attente pour toujours,
    # sur chaque commit de tête (mesuré le 26 décembre).
    MUETTE = {"app": {"slug": "claude"}, "status": "queued", "conclusion": None, "latest_check_runs_count": 0}
    FINI = {"name": "Socle", "status": "completed", "conclusion": "success"}

    @contextlib.contextmanager
    def ci(self, travaux=None, suites=None, statuts=None, **reponses):
        """`gh`, simulé : les travaux, les suites et le statut du commit, tous
        verts par défaut ; `reponses` remplace une réponse entière
        (`check_runs`, `check_suites`, `status`). Rend les chemins demandés."""
        travaux = [self.FINI] if travaux is None else travaux
        suites = [self.MUETTE, self.ACTIONS] if suites is None else suites
        rendues = {"check_runs": {"total_count": len(travaux), "check_runs": travaux},
                   "check_suites": {"total_count": len(suites), "check_suites": suites},
                   "status": statuts or {"state": "pending", "total_count": 0}, **reponses}
        demandes = []

        def repondre(racine, chemin):
            demandes.append(chemin)
            return rendues[chemin.rsplit("/", 1)[-1].split("?")[0].replace("-", "_")]

        with unittest.mock.patch("socle.state._gh_json", side_effect=repondre):
            yield demandes

    def rendu(self, commande: str, projet: config.Projet | None = None, mode: str | None = "auto", outil: str = "Bash",
              **reglages) -> dict:
        """Ce que le hook rend à Claude Code pour cet appel, `{}` s'il se tait."""
        entree = {"session_id": "accord", "tool_name": outil, "tool_input": {"command": commande, **reglages}}
        if mode is not None:
            entree["permission_mode"] = mode
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux):
            hooks.pre_tool_use(projet or self.permise, entree)
        return json.loads(flux.getvalue())["hookSpecificOutput"] if flux.getvalue() else {}

    @property
    def fusion(self) -> str:
        return f"gh api -X PUT repos/Proprio/Depot/pulls/7/merge -f sha={self.tete}"

    def test_la_fusion_a_la_ci_verte_est_autorisee_et_tracee(self):
        commit = f"repos/Proprio/Depot/commits/{self.tete}"
        for cmd in (self.fusion, f"  {self.fusion}\n", f"{self.fusion} -f merge_method=squash",
                    self.fusion.replace(" -f sha=", " -f merge_method=squash -f sha=")):
            with self.subTest(cmd), self.ci() as demandes:
                rendu = self.rendu(cmd, description="Fusionner", timeout=60000, run_in_background=False)
                self.assertEqual(rendu["permissionDecision"], "allow")
                self.assertIn("tous ses contrôles réussis", rendu["permissionDecisionReason"])
                self.assertEqual(sorted(demandes), [f"{commit}/check-runs?per_page=100",
                                                    f"{commit}/check-suites?per_page=100", f"{commit}/status"])
        self.assertIn("\tAutorisation\taccord\t", "\n".join(config.lire_trace(self.racine)))

    def test_controles_reussis_exige_tous_les_controles_finis_et_reussis(self):
        """Chaque réponse de GitHub qui n'est pas verte en entier : le hook
        n'autorise ni ne refuse, dit ce qui le retient, et Claude Code juge."""
        def travail(status, conclusion):
            return {"name": "Autre", "status": status, "conclusion": conclusion}

        for quoi, reponses in {
                "un travail en cours": {"travaux": [self.FINI, travail("in_progress", None)]},
                "un travail en attente": {"travaux": [self.FINI, travail("queued", None)]},
                "un travail en échec": {"travaux": [self.FINI, travail("completed", "failure")]},
                "un travail annulé": {"travaux": [self.FINI, travail("completed", "cancelled")]},
                "un travail neutre": {"travaux": [self.FINI, travail("completed", "neutral")]},
                "un travail en échec, celui qui en dépend sauté": {
                    "travaux": [self.FINI, travail("completed", "failure"), travail("completed", "skipped")]},
                "tous les travaux sautés": {"travaux": [travail("completed", "skipped")],
                                            "suites": [{**self.ACTIONS, "conclusion": "skipped"}]},
                "une exécution neutre": {"suites": [self.ACTIONS, {**self.ACTIONS, "conclusion": "neutral"}]},
                "un travail relancé, sa conclusion d'avant encore là": {
                    "travaux": [self.FINI, travail("in_progress", "success")]},
                "aucun travail": {"travaux": []},
                "une exécution qui attend encore un travail pas créé": {
                    "suites": [self.ACTIONS, {**self.ACTIONS, "status": "in_progress", "conclusion": None}]},
                "une exécution sans travail encore": {
                    "suites": [self.ACTIONS, {**self.ACTIONS, "status": "queued", "conclusion": None,
                                              "latest_check_runs_count": 0}]},
                "la suite d'une autre application, pas finie": {
                    "suites": [self.ACTIONS, {**self.MUETTE, "latest_check_runs_count": 1}]},
                "un statut externe en échec": {"statuts": {"state": "failure", "total_count": 1}},
                "un statut externe en attente": {"statuts": {"state": "pending", "total_count": 1}},
                "des travaux coupés à la page": {"check_runs": {"total_count": 101, "check_runs": [self.FINI]}},
                "des suites coupées à la page": {"check_suites": {"total_count": 101, "check_suites": [self.ACTIONS]}},
                "des travaux illisibles": {"check_runs": {"total_count": 1, "check_runs": ["?"]}},
                "les travaux sans réponse": {"check_runs": None},
                "les suites sans réponse": {"check_suites": None},
                "les statuts sans réponse": {"status": None}}.items():
            with self.subTest(quoi), self.ci(**reponses):
                self.assertFalse(etat.controles_reussis(self.racine, "Proprio/Depot", self.tete))
                rendu = self.rendu(self.fusion)
                self.assertEqual(set(rendu), {"hookEventName", "additionalContext"})
                self.assertIn("le hook n'autorise pas lui-même cette fusion", rendu["additionalContext"])
        with self.ci(statuts={"state": "success", "total_count": 2}):
            self.assertTrue(etat.controles_reussis(self.racine, "Proprio/Depot", self.tete))
        with self.ci(travaux=[self.FINI, travail("completed", "skipped")]):
            self.assertTrue(etat.controles_reussis(self.racine, "Proprio/Depot", self.tete))
            self.assertEqual(self.rendu(self.fusion)["permissionDecision"], "allow")

    def test_une_ci_lancee_au_push_et_pour_la_pull_request_laisse_fusionner(self):
        """chess-B-0170 (issue 231, D-0387) : `on: [push, pull_request]`, un
        travail réservé à la pull request, un autre au push ; et une exécution
        dont tous les travaux sont sautés."""
        def travail(nom, conclusion):
            return {"name": nom, "status": "completed", "conclusion": conclusion}

        au_push = [travail("socle", "success"), travail("systemes", "skipped"), travail("publier", "success")]
        pour_la_pr = [travail("socle", "success"), travail("systemes", "success"), travail("publier", "skipped")]
        suites = [self.MUETTE, {**self.ACTIONS, "latest_check_runs_count": 3},
                  {**self.ACTIONS, "latest_check_runs_count": 3}, {**self.ACTIONS, "conclusion": "skipped"}]
        with self.ci(travaux=au_push + pour_la_pr + [travail("nuit", "skipped")], suites=suites):
            self.assertEqual(self.rendu(self.fusion)["permissionDecision"], "allow")

    def test_la_raison_du_silence_nomme_ce_qui_retient_sans_rien_decider(self):
        """La raison va à l'agent et à la trace ; un nom de contrôle, que le
        projet choisit, tient sur une ligne bornée."""
        def travail(nom, status, conclusion):
            return {"name": nom, "status": status, "conclusion": conclusion}

        casses = [travail(f"T{i}", "completed", "failure") for i in range(5)]
        for attendu, reponses in {
                "travaux pas réussis : « Tests » (in_progress).": {
                    "travaux": [self.FINI, travail("Tests", "in_progress", "success")]},
                "travaux pas réussis : « T0 » (failure), « T1 » (failure), « T2 » (failure) (+ 2).": {"travaux": casses},
                f"« a {'b' * 58} » (cancelled).": {"travaux": [travail("a\n" + "b" * 200, "completed", "cancelled")]},
                "exécutions pas finies ou pas réussies : « github-actions » (queued).": {
                    "suites": [{**self.ACTIONS, "status": "queued", "conclusion": None}]},
                "statuts externes : pending.": {"statuts": {"state": "pending", "total_count": 1}},
                "aucun travail sur ce commit.": {"travaux": []},
                "tous les travaux sont sautés, aucun n'a réussi.": {
                    "travaux": [travail("nuit", "completed", "skipped")]},
                "une réponse de GitHub manque, ou n'est pas entière.": {"check_runs": None}}.items():
            with self.subTest(attendu), self.ci(**reponses):
                rendu = self.rendu(self.fusion)
                self.assertNotIn("permissionDecision", rendu)
                self.assertIn(attendu, rendu["additionalContext"])
                trace = config.lire_trace(self.racine)[-1]
                self.assertIn("\tSilence\taccord\tPreToolUse:gh api PUT merge", trace)
                self.assertIn(attendu, trace)

    def test_fusion_autorisee_ne_vaut_que_pour_la_fusion_seule_sous_sa_forme_exacte(self):
        """Un « autorisé » vaut pour tout l'appel : une commande de plus, une
        autre option ou un autre réglage, et GitHub n'est même pas lu."""
        f = self.fusion
        with self.ci() as demandes:
            for cmd in (f"{f} && echo fait", f"{f}; ls", f"ls; {f}", f"{f} | cat", f"{f} > sortie.txt", f"{f} 2>&1",
                        f"{f} &", f"{f}\nls", f"{f} -f commit_title=\"$(id)\"", f"{f} -q .merged",
                        f"{f} --hostname ailleurs.example", f"{f} --input corps.json", f"GH_HOST=ailleurs.example {f}",
                        f"command {f}", f"./{f}", f.replace("7/merge", "$N/merge"), f.replace("-X PUT", "-XPUT"),
                        f"{f} -f merge_method=force", "ls", "git push origin travail",
                        f.replace(" -f sha=", " -f merge_method=merge -f sha=") + " -f merge_method=squash",
                        f.replace(" -f sha=", " -f merge_method=force -f sha=")):
                with self.subTest(cmd):
                    self.assertNotEqual(self.rendu(cmd).get("permissionDecision"), "allow")
            for reglages in ({"run_in_background": True}, {"dangerouslyDisableSandbox": True}, {"_host": "portable"}):
                with self.subTest(reglages):
                    self.assertEqual(self.rendu(f, **reglages), {})
            self.assertIsNone(hooks.fusion_autorisee(self.permise, {
                "tool_name": "mcp__shell__run", "permission_mode": "auto", "tool_input": {"command": f}}))
            self.assertEqual(demandes, [])

    def test_hors_du_mode_automatique_la_demande_de_claude_code_reste(self):
        with self.ci() as demandes:
            for mode in ("default", "plan", "acceptEdits", "dontAsk", "bypassPermissions", None):
                with self.subTest(mode):
                    self.assertEqual(self.rendu(self.fusion, mode=mode), {})
            self.assertEqual(demandes, [])

    def test_une_fusion_que_le_hook_refuse_n_est_jamais_autorisee(self):
        """Les conditions d'ADR-0126 et d'ADR-0198 passent d'abord, la CI verte
        ou non."""
        with self.ci() as demandes:
            for quoi, cmd, projet in (
                    ("la politique garde la fusion à l'humain", self.fusion, self.defaut),
                    ("un autre dépôt", self.fusion.replace("Proprio", "Autre"), self.permise),
                    ("un commit pas poussé", self.fusion.replace(self.tete, "a" * 40), self.permise)):
                with self.subTest(quoi):
                    self.assertEqual(self.rendu(cmd, projet)["permissionDecision"], "deny")
                    self.assertIsNone(hooks.fusion_autorisee(projet, {
                        "tool_name": "Bash", "permission_mode": "auto", "tool_input": {"command": cmd}}))
            self.assertEqual(demandes, [])

    def test_la_fusion_autorisee_rend_aussi_les_liens_gardes(self):
        hooks.garder_les_liens(self.racine, "accord", "un lien mort")
        with self.ci():
            rendu = self.rendu(self.fusion)
        self.assertEqual((rendu["permissionDecision"], rendu["additionalContext"]), ("allow", "un lien mort"))
        hooks.garder_les_liens(self.racine, "accord", "un lien mort")
        with self.ci(travaux=[]):
            rendu = self.rendu(self.fusion)
        self.assertEqual(set(rendu), {"hookEventName", "additionalContext"})
        raison, lien = rendu["additionalContext"].split("\n\n")
        self.assertIn("aucun travail sur ce commit", raison)
        self.assertEqual(lien, "un lien mort")


class TestDecoupage(unittest.TestCase):
    def test_analyser_suit_separateurs_redirections_et_cd(self):
        simples = commandes.analyser("cd .socle && echo x > policy.toml; ls 2>&1 | head")
        self.assertEqual([c.argv for c in simples], [["cd", ".socle"], ["echo", "x"], ["ls"], ["head"]])
        self.assertEqual(simples[1].redirige, ["policy.toml"])
        self.assertEqual(simples[1].chemin("policy.toml"), ".socle/policy.toml")

    def test_analyser_suit_les_variables_affectees_et_pushd(self):
        """B-0171 : une affectation seule vaut pour la suite, devant une
        commande pour elle seule ; `pushd`, `popd` et `cd -` se suivent."""
        simples = commandes.analyser("F=a; export G=b H; I=c ls; read J; echo > $F")
        self.assertEqual(simples[-1].affectations, [("F", "a"), ("G", "b"), ("J", None)])
        simples = commandes.analyser("pushd .socle && echo > a; pushd /tmp; popd; popd; echo > b; cd x; cd -")
        self.assertEqual([(c.programme, c.dossier) for c in simples],
                         [("pushd", ""), ("echo", ".socle"), ("pushd", ".socle"), ("popd", "/tmp"),
                          ("popd", ".socle"), ("echo", ""), ("cd", ""), ("cd", "x")])
        self.assertEqual(commandes.analyser("cd x; cd -; ls")[-1].dossier, "")

    def test_developper_comme_le_shell(self):
        variables = {"HOME": "/maison", "F": "/tmp/f"}
        I = commandes.INCONNU
        self.assertEqual(commandes.developper("~/x", variables), ("/maison/x", []))
        self.assertEqual(commandes.developper("$F.bak", variables), ("/tmp/f.bak", []))
        self.assertEqual(commandes.developper("${F}/y", variables), ("/tmp/f/y", []))
        self.assertEqual(commandes.developper("a/$X/b", variables), (f"a/{I}/b", ["$X"]))
        self.assertEqual(commandes.developper("${F:-z}", variables), ("/tmp/f", []))
        self.assertEqual(commandes.developper("x-$(date)`id`$1$", variables)[1], ["$(date)", "`id`", "$1", "$"])
        self.assertEqual(commandes.developper("prix$/€", variables), ("prix$/€", []))
        c = commandes.analyser("G=$F/g; read H; echo > $G")[-1]
        self.assertEqual(commandes.variables_de(c, variables)["G"], "/tmp/f/g")
        self.assertEqual(commandes.variables_de(c, variables)["H"], I)

    def test_developper_les_valeurs_par_defaut_et_les_formes_inconnues(self):
        """La revue de B-0171, constats 6 et 13 : `${X:-défaut}` et ses
        voisins se développent ; `$'…'` que le découpage n'a pas su lire, un
        motif étendu et une expression arithmétique sont inconnus, jamais
        littéraux."""
        variables = {"F": "/tmp/f", "V": ""}
        I = commandes.INCONNU
        for mot, attendu in (("${F:-z}", "/tmp/f"), ("${F-z}", "/tmp/f"), ("${V:-z}", "z"), ("${F:+a}", "a"),
                             ("${V:+a}", ""), ("${F+a}", "a"), ("${F:=z}", "/tmp/f"), ("${V:=$F}", "/tmp/f"),
                             ("${F:?m}", "/tmp/f"), ("${V:-${F}/y}", "/tmp/f/y"), ("${X:-z}", I), ("${V-z}", I),
                             ("${V:?m}", I), ("${F#/}", I), ("${#F}", I), ("${!F}", I), ("$'a\\cb'", I),
                             ("@(a|b)", I), ("x!(y)", "x" + I), ("$((1+2))", I)):
            with self.subTest(mot):
                self.assertEqual(commandes.developper(mot, variables)[0], attendu)
        self.assertEqual(commandes.developper("${X:-z}/y", variables), (f"{I}/y", ["${X:-z}"]))

    def test_developper_le_tilde(self):
        """La revue de B-0171, constat 14 : `~+`, `~-` et `~nom`."""
        variables = {"HOME": "/maison", "PWD": "/ici", "OLDPWD": "/avant"}
        I = commandes.INCONNU
        self.assertEqual(commandes.developper("~+/x", variables), ("/ici/x", []))
        self.assertEqual(commandes.developper("~-/x", variables), ("/avant/x", []))
        self.assertEqual(commandes.developper("~-/x", {}), (f"{I}/x", ["~-"]))
        self.assertEqual(commandes.developper("~root/x", variables)[0], posixpath.expanduser("~root") + "/x")
        self.assertEqual(commandes.developper("~personne-de-connu/x", variables), ("~personne-de-connu/x", []))

    def test_les_affectations_de_chaque_forme(self):
        """La revue de B-0171, constats 7 et 14 : chaque forme qui affecte
        une variable, et ce que le hook en retient."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        for texte, attendu in (
                ("F=a; unset F", ""), ("F=a; unset -v F", ""), ("F=a; unset -f F", "a"), ("F=a; unset 'F[0]'", I),
                ("printf -v F %s a", I), ("for F in a b", I), ("select F in a b", I), ("read -a F", I),
                ("read -r F", I), ("mapfile -t F", I), ("readarray F", I),
                ("declare F=a", "a"), ("typeset F=a", "a"), ("local F=a", "a"), ("readonly F=a", "a"),
                ("export F=a", "a"), ("export -n F=a", "a"), ("declare -x F=a", "a"),
                ("declare -n F=G", I), ("typeset -n F=G", I), ("local -n F=G", I), ("declare -a F", I),
                ("declare -l F=A", I), ("declare -gu F=a", I), ("readonly -a F=(a)", I),
                ("F=a; F+=b", "ab"), ("F=a; export F+=b", "ab"), ("F=(a b)", I), ("F[0]=a", I), ("F+=(a)", I),
                ("F=a; : ${F:=b}", I), ("F=a; echo ${F=b}", I)):
            with self.subTest(texte):
                c = commandes.analyser(texte + "; ls", environnement=env)[-1]
                self.assertEqual(commandes.variables_de(c, env).get("F"), attendu)
        c = commandes.analyser("_=x; ls", environnement={"_": "/usr/bin/python3"})[-1]
        self.assertNotIn("_", commandes.variables_de(c, {"_": "/usr/bin/python3"}))
        self.assertEqual(commandes.environnement_du_shell({"_": "x", "OLDPWD": "/o", "IFS": "/", "HOME": "/h"}, "/p"),
                         {"HOME": "/h", "PWD": "/p"})

    def test_le_dossier_de_chaque_forme_de_cd_et_de_pile(self):
        """La revue de B-0171, constats 2, 11 et 14 : le dossier où une
        commande s'exécute, développé au moment de chaque `cd`, `pushd` ou
        `popd`."""
        env = {"PWD": "/p", "HOME": "/maison"}
        I = commandes.INCONNU
        for texte, lieu in (
                ("cd /a", "/a"), ("cd a/b/..", "/p/a"), ("cd -P /a", "/a"), ("cd -- /a", "/a"),
                ("cd -L -e /a", "/a"), ("cd -@ /a", "/a"), ("cd", "/maison"), ("cd ~/x", "/maison/x"),
                ("cd ~+/x", "/p/x"), ("cd /a; cd ~-", "/p"), ("cd /a; cd -", "/p"), ("cd -", I),
                ("cd $D", I), ("cd /a/$D/..", f"/a/{I}/.."), ("X=/a; cd $X; X=/b", "/a"), ("cd $(pwd)", I),
                ("cd /a; cd \"$OLDPWD\"", "/p"), ("cd \"$OLDPWD\"", I),
                ("pushd /a", "/a"), ("pushd /a; popd", "/p"), ("pushd -n /a", "/p"),
                ("pushd -n /a; pushd /b; popd", "/p"), ("pushd /a; pushd -n /b; popd", "/b"),
                ("pushd /a; popd -n; popd", "/a"), ("pushd /a; pushd", "/p"), ("pushd /a; pushd; pushd", "/a"),
                ("pushd", "/p"), ("popd", "/p"), ("pushd /a; pushd +1", I), ("pushd /a; popd -1", I),
                ("pushd /a; pushd +1; popd", I),
                ("(cd /a)", "/p"), ("X=$(cd /a)", "/p"), ("cd /a | true", "/p"), ("cd /a &", "/p"),
                ("cd /a && true &", "/p"), ("cd /a; true &", "/a"), ("(cd /a; cd /b) && cd c", "/p/c")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        self.assertEqual(commandes.analyser("cd /a; ls")[-1].lieu, "/a")
        self.assertEqual(commandes.analyser("cd a; ls")[-1].lieu, "a")

    def test_un_sous_shell_ne_transmet_ni_dossier_ni_variable(self):
        """La revue de B-0171, constat 1 : le dossier écrit, la pile et les
        variables d'un sous-shell, d'une substitution, d'un élément de
        pipeline ou d'une tâche de fond ne passent pas à la suite ; ce que
        lance une substitution se juge."""
        for texte in ("(cd /tmp; F=x); ls", "X=$(cd /tmp; F=x); ls", "X=`cd /tmp; F=x`; ls", "cd /tmp | F=x; ls",
                      "F=x | cd /tmp; ls", "cd /tmp && F=x & ls", "(pushd /tmp); popd; ls",
                      "diff <(cd /tmp; F=x) y; ls", "(cd /tmp);ls", "(cd /tmp)\nls"):
            with self.subTest(texte):
                c = commandes.analyser(texte)[-1]
                self.assertEqual((c.programme, c.dossier), ("ls", ""))
                self.assertNotIn("F", [nom for nom, _ in c.affectations])
        self.assertIn(["rm", "a"], [c.argv for c in commandes.analyser("X=$(rm a); echo \"$(ls)\" `rm b`")])
        self.assertIn(["rm", "b"], [c.argv for c in commandes.analyser("X=$(rm a); echo \"$(ls)\" `rm b`")])
        self.assertEqual([c.argv for c in commandes.analyser("echo $(pwd)/x > f")][-1], ["echo", "$(pwd)/x"])

    def test_les_mots_reserves_et_les_commandes_composees(self):
        """B-0204 : les mots réservés se retirent comme un préfixe ; ce
        qu'une condition ou une boucle change devient inconnu après elle et
        dans la branche qui suit ; un groupe s'exécute une fois ; une
        commande composée dans un pipeline ne transmet rien."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        self.assertEqual([c.argv for c in commandes.analyser("if a; then b; elif c; then d; else ! e; fi")],
                         [["a"], ["b"], ["c"], ["d"], ["e"]])
        self.assertEqual([c.argv for c in commandes.analyser("while a; do { b; }; done; until c; do d; done")],
                         [["a"], ["b"], ["c"], ["d"]])
        for texte, lieu in (
                ("if a; then cd /a; fi", I), ("if a; then cd /a; else ls", I), ("while a; do cd /a; done", I),
                ("if a; then ls; fi", "/p"), ("{ cd /a; }", "/a"), ("{ cd /a; } | cat", "/p"),
                ("if a; then cd /a; fi | cat", "/p"), ("if a; then cd /a; fi &", "/p"), ("if a; then cd /a", "/a")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        for texte, valeur in (("for F in a b; do ls", "a b"), ("for F in x{1,2}; do ls", "x1 x2"),
                              ("for F in a; do :; done", I), ("for F; do ls", I), ("F=a; if b; then F=c; fi", I),
                              ("for F in a b", I)):
            with self.subTest(texte):
                c = commandes.analyser(texte + "; ls", environnement=env)[-1]
                self.assertEqual(commandes.variables_de(c, env).get("F"), valeur)
        # Les redirections d'une boucle s'ouvrent dans le dossier d'avant elle.
        fin = commandes.analyser("cd /a; for x in 1; do cd /b; done > f", environnement=env)[-1]
        self.assertEqual((fin.redirige, fin.lieu), (["f"], "/a"))

    def test_le_corps_d_un_for_se_lit_une_fois_par_mot(self):
        """La seconde passation du lot 3 (J-2026-11-14-AJ) : le corps d'un
        `for` dont la liste a plusieurs mots se lit une fois par mot, sa
        variable liée à ce mot ; au-delà de ce que le dépliage permet, elle
        est inconnue. Le `select` ne se déplie pas : sa variable est
        inconnue."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        lus = [(c.argv, c.lieu) for c in commandes.analyser("for d in a b; do cd $d; ls; cd ..; done", environnement=env)]
        self.assertEqual([x for x in lus if x[0] == ["ls"]], [(["ls"], "/p/a"), (["ls"], "/p/b")])
        for texte, valeurs in (("for f in a b; do echo $f; done", ["a", "b"]),
                               ("for f in x{1,2} y; do echo $f; done", ["x1", "x2", "y"]),
                               ("X='a b'; for f in $X c; do echo $f; done", ["a", "b", "c"]),
                               ("for f in *.py; do echo $f; done", ["*.py"]),
                               ("select f in a b; do echo $f; done", [I])):
            with self.subTest(texte):
                echos = [c for c in commandes.analyser(texte, environnement=env) if c.programme == "echo"]
                self.assertEqual([commandes.variables_de(c, env).get("f") for c in echos], valeurs)
        long = "for f in " + " ".join(f"x{n}" for n in range(10000)) + "; do echo $f; done"
        echos = [c for c in commandes.analyser(long, environnement=env) if c.programme == "echo"]
        self.assertEqual([commandes.variables_de(c, env).get("f") for c in echos], [I])
        for texte, lieu in (("for d in a b; do cd $d; break; cd ..; done", I),
                            ("for d in a b; do cd $d || continue; cd ..; done", "/p"),
                            ("for d in a b; do [ -e x ] || continue; cd $d; cd ..; done", "/p"),
                            ("for d in a b; do cd $d; cd ..; done", "/p"), ("cd $X", "/p/a b")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement={**env, "X": "a b"})[-1].lieu,
                                 lieu)

    def test_la_seconde_revue_du_lot_3(self):
        """La seconde revue du lot 3 (J-2026-11-14-AL) : la borne du
        dépliage vaut pour toute la commande, sous-shells compris ; une cible
        de `cd` faite d'une variable à espaces se lit comme un nom ; un saut
        vaut pour sa boucle la plus intérieure, et derrière `cd … ||`, dans un
        groupe comme seul, il ne se lit pas."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        uns = " ".join(["1"] * 80)
        texte = f"for a in {uns}; do x=$(for b in {uns}; do y=$(for c in {uns}; do :; done); done); done; ls"
        self.assertLess(len(commandes.analyser(texte, environnement=env)), 40_000)
        for texte, pwd, lieu in (("cd build; cd -", "/p q", "/p q"), ("cd \"$PWD/build\"", "/p q", "/p q/build"),
                                 ("D='my dir'; cd \"$D\"", "/p", "/p/my dir"),
                                 ("for d in a b; do cd \"$d\" || { echo x; continue; }; cd ..; done", "/p", "/p"),
                                 ("for d in a b; do cd \"$d\" || if true; then break; fi; cd ..; done", "/p", "/p"),
                                 ("for d in a b; do cd $d; for f in x y; do [ f ] && break; done; cd ..; done", "/p", "/p"),
                                 ("for d in a b; do cd $d; while read l; do break; done; cd ..; done", "/p", "/p"),
                                 ("for d in a b; do cd $d; for f in x y; do break 2; done; cd ..; done", "/p", I),
                                 ("for d in a b; do cd $d; for f in x y; do break $n; done; cd ..; done", "/p", I),
                                 ("for d in a b; do cd $d; f() { break; }; cd ..; done", "/p", "/p"),
                                 ("for d in a b; do cd $d || { echo x; }; continue; cd ..; done", "/p", I)):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement={"PWD": pwd})[-1].lieu, lieu)

    def test_une_fonction_une_boucle_qui_revient_et_des_operateurs_cites(self):
        """La revue du lot 3 (J-2026-11-14-AH) : le corps d'une fonction rend
        en se fermant l'état d'avant lui ; une commande composée revenue à son
        dossier connu le garde ; des opérateurs échappés ou entre guillemets
        sont des mots."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        for texte, lieu in (
                ("f() { cd /a; }", "/p"), ("function f() { cd /a; }", "/p"), ("if a; then f() { cd /a; }; fi", "/p"),
                ("f()\n{\ncd /a\n}", "/p"), ("{ cd /a; }", "/a"), ("for d in */; do cd $d; cd ..; done", "/p"),
                ("for d in a b; do cd $d; cd ..; done", "/p"), ("while a; do cd x; cd ..; done", "/p"),
                ("for d in a ..; do cd $d; cd ..; done", I), ("for d in a/b c; do cd $d; cd ../..; done", I),
                ("for d in **/; do cd $d; cd ..; done", I), ("for d in a; do cd $d; done", I)):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        for texte, valeur in (("f() { X=1; }", None), ("X=0; f() { X=1; }", "0"),
                              ("for d in */; do cd $d; cd ..; done", "/p")):
            with self.subTest(texte):
                c = commandes.analyser(texte + "; ls", environnement=env)[-1]
                nom = "PWD" if "cd" in texte else "X"
                self.assertEqual(commandes.variables_de(c, env).get(nom), valeur)
        self.assertEqual([c.argv for c in commandes.analyser("f() { rm a; }; g ( ) { rm b; }")],
                         [["rm", "a"], ["rm", "b"]])
        self.assertEqual([c.argv for c in commandes.analyser("find . \\( -name a \\) -exec rm {} \\; ; ls")],
                         [["find", ".", "(", "-name", "a", ")", "-exec", "rm", "{}", ";"], ["ls"]])
        self.assertEqual([c.argv for c in commandes.analyser("echo '|' \";\" '()' a\\;b > f")],
                         [["echo", "|", ";", "()", "a;b"]])

    def test_function_sans_parentheses_ouvre_le_corps_d_une_fonction(self):
        """B-0232 : `function nom`, sans parenthèses, se lit comme `nom ( )` :
        le mot qui suit, ou celui de la ligne suivante, commence son corps,
        que le découpage rend commande par commande, et qui rend en se
        fermant l'état d'avant lui ; `function` en argument n'en définit
        pas. La définition ne vaut que pour la commande qui la suit."""
        env = {"PWD": "/p"}
        for texte, lieu in (("function f { cd /a; }", "/p"), ("function f\n{\ncd /a\n}", "/p"),
                            ("function f # c\n\n{ cd /a; }", "/p"), ("if a; then function f { cd /a; }; fi", "/p"),
                            ("{ function f { cd /a; }; }", "/p"), ("function f/x { cd /a; }", "/p"),
                            ("function f ( ) ( ls ); { cd /a; }", "/a"), ("function f\n( ls ); { cd /a; }", "/a")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        for texte in ("f ( ) ( { cd /a; }; ls )", "function f\n( { cd /a; }; ls )"):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte, environnement=env)[-1].lieu, "/a")
        for texte, argv in (("function f { rm a; }; function g\n{ rm b; }", [["rm", "a"], ["rm", "b"]]),
                            ("function if { rm a; }; function function { rm b; }", [["rm", "a"], ["rm", "b"]]),
                            ("function f if a; then rm b; fi", [["a"], ["rm", "b"]]),
                            ("if c; then function f while a; do rm b; done; fi", [["c"], ["a"], ["rm", "b"]]),
                            ("echo function f { rm a; }", [["echo", "function", "f", "{", "rm", "a"], ["}"]])):
            with self.subTest(texte):
                self.assertEqual([c.argv for c in commandes.analyser(texte)], argv)

    def test_l_appel_d_une_fonction_qui_change_de_dossier(self):
        """La seconde revue du lot B-0234, bloquant 2 (J-2026-11-15-O) :
        l'appel d'une fonction dont le corps `{ … }` change le dossier le
        rend inconnu (`cd` restitué à la fermeture du corps, suivi à
        l'appel) ; une variable que le corps affecte devient inconnue. Une
        fonction qui ne change rien, ou un préfixe programme, ne fuit rien."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        for texte, lieu in (("f() { cd /a; }; f", I), ("function f { cd a; }; f", I),
                            ("f() { cd /a; }; g() { f; }; g", I), ("f() { ls; }; f() { cd /a; }; f", I),
                            ("f() { cd /a; }; ! f", I), ("f() { cd /a; }; { f; }", I),
                            ("f() { cd /a; }; f", I), ("f() { ls; }; f", "/p"),
                            ("f() { echo x > /tmp/y; }; f", "/p"), ("f() { cd /a; }; command f", "/p"),
                            ("f() { cd a; cd ..; }; f", "/p")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        c = commandes.analyser("f() { X=1; }; f; cd $X; ls", environnement=env)[-1]
        self.assertEqual(c.lieu, I)

    def test_l_appel_d_une_fonction_se_resout_a_l_appel(self):
        """La seconde passe de la seconde revue du lot B-0234 (J-2026-11-16-B,
        B-0250) : les noms qu'appelle un corps se résolvent à l'appel, avec
        les fonctions connues alors ; une fonction définie dans une autre
        garde son nom ; `time` appelle la fonction ; une substitution et un
        `eval` la connaissent, un `bash -c` non ; un chemin (`./f`) n'est
        pas une fonction."""
        env = {"PWD": "/p"}
        I = commandes.INCONNU
        for texte, lieu in (("g() { f; }; f() { cd /a; }; g", I), ("f() { g() { cd /a; }; g; }; f", I),
                            ("f() { f; }; f", "/p"), ("f() { g; }; g() { f; }; f", "/p"),
                            ("f() { cd /a; }; if c; then f() { ls; }; fi; f", I),
                            ("f() { cd /a; }; time -p f", I), ("f() { cd /a; }; time -- f", I),
                            ("f() { cd /a; }; X=1 time f", "/p"), ("f() { cd /a; }; time -p -x f", "/p"),
                            ("f() { cd /a; }; eval f", I), ("f() { cd /a; }; eval 'eval f'", I),
                            ("f() { cd /a; }; x=$(f)", "/p"), ("function f/x { cd /a; }; f/x", I),
                            ("f() { cd /a; }; ./f", "/p")):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, lieu)
        # Ce que lance une substitution ou un `eval` se lit depuis le dossier
        # que l'appel y laisse ; un `bash -c` ne connaît pas la fonction.
        for texte, lieu in (("f() { cd /a; }; x=$(f; ls)", I), ("f() { cd /a; }; eval 'f; ls'", I),
                            ("f() { cd /a; }; echo `f; ls`", I), ("f() { cd /a; }; bash -c 'f; ls'", "/p")):
            with self.subTest(texte):
                cs = commandes.analyser(texte, environnement=env)
                self.assertEqual(next(c.lieu for c in cs if c.argv == ["ls"]), lieu)

    def test_un_mot_reserve_cite_est_un_mot(self):
        """La seconde revue du lot B-0234, bloquant 3 (J-2026-11-15-O) : un
        mot réservé cité ou échappé se marque comme un opérateur cité et ne
        se lit plus comme une structure ; `jetons` retire la marque."""
        env = {"PWD": "/p"}
        # Le groupe `{ cd /a; }` qui suit un `"function"` cité s'exécute sur
        # place : ce n'est pas le corps d'une fonction.
        for texte in ('"function" f\n{ cd /a; }', "\\function f\n{ cd /a; }",
                      "$'function' f\n{ cd /a; }", "'function' f\n{ cd /a; }"):
            with self.subTest(texte):
                self.assertEqual(commandes.analyser(texte + "; ls", environnement=env)[-1].lieu, "/a")
        # Un `}` cité ne ferme pas le corps : le `cd /a` reste dans le corps,
        # rendu à la fermeture, et ne vaut pas pour la suite.
        self.assertEqual(commandes.analyser('f() { cd /a; "}"; ls; }; ls', environnement=env)[-1].lieu, "/p")
        self.assertEqual(commandes.jetons('"function" f "}" "then"'), ["function", "f", "}", "then"])
        self.assertEqual([c.argv for c in commandes.analyser('"function" f')], [["function", "f"]])

    def test_normaliser_et_lieu_sur(self):
        """La revue de B-0171, constat 4 : un `..` ne remonte pas une part
        inconnue, et remonte, pour le jugement, la part écrite avant elle."""
        I = commandes.INCONNU
        for chemin, normal, lieu in (
                ("/a/./b/../c", "/a/c", None), ("a/../..", "..", None), ("/..", "/", None),
                (f"/a/{I}/..", f"/a/{I}/..", "/"), (f"/a/b/{I}/../c", f"/a/b/{I}/../c", "/a"),
                (f"/a/b/{I}/x/../c", f"/a/b/{I}/c", "/a/b"), (f"/a/b/..{I}/c", f"/a/b/..{I}/c", "/a"),
                (f"/a/b/.{I}/c", f"/a/b/.{I}/c", "/a"), (f"/a/b/{I}.log", f"/a/b/{I}.log", "/a/b"),
                (f"/a/b/{I}/../../..", f"/a/b/{I}/../../..", "/"), (f"{I}/x", f"{I}/x", None)):
            with self.subTest(chemin):
                self.assertEqual(commandes.normaliser(chemin), normal)
                if I in chemin:
                    self.assertEqual(commandes.lieu_sur(normal), lieu)

    def test_demesure_et_valeur_dupliquee(self):
        """La seconde revue de B-0171, constat 4 : une commande trop longue
        (hors du corps de ses heredocs) ou trop imbriquée ne se découpe pas ;
        une valeur dupliquée (`F=$F$F`) devient inconnue au lieu de doubler."""
        L, P = commandes.LONGUEUR_MAX, commandes.PROFONDEUR_MAX
        self.assertIsNone(commandes.demesure("cat > f <<'FIN'\n" + "x" * L + "\nFIN"))
        self.assertEqual(commandes.demesure("x" * (L + 1)), ("longueur", L + 1))
        self.assertIsNone(commandes.demesure("(" * P + ")" * P + "{(" * (P // 2)))
        self.assertEqual(commandes.demesure("$(" * (P + 1)), ("profondeur", P + 1))
        c = commandes.analyser("F=a; " + "F=$F$F; " * 40 + "ls", environnement={})[-1]
        F = commandes.variables_de(c, {})["F"]
        self.assertIn(commandes.INCONNU, F)
        self.assertLessEqual(len(F), 2 * L)
        self.assertEqual(commandes.developper("$F" * 3, {"F": "a" * (L // 2)})[0], commandes.INCONNU)

    def test_peut_ecrire_et_injugeable(self):
        """La seconde revue de B-0171, constat 4 : ce que le hook ne sait pas
        juger se refuse si son texte seul dit qu'il peut écrire, et dit
        pourquoi."""
        for cmd, attendu in (("ls -la", False), ("echo x > a", True), ("r''m a", True), ("\\rm a", True),
                             ("/bin/rm a", True), ("git status", True), ("cat .git/config", False),
                             ("python3 -c 'print(1)'", False), ("sed -n p a", True)):
            with self.subTest(cmd):
                self.assertEqual(hooks.peut_ecrire(cmd), attendu)
        self.assertIsNone(hooks.injugeable("echo x > a"))
        self.assertIsNone(hooks.injugeable("ls", RecursionError()))
        self.assertIn("RecursionError", hooks.injugeable("echo x > a", RecursionError()) or "")
        self.assertIn(f"plus de {hooks.DELAI_JUGEMENT} secondes", hooks.injugeable("echo x > a", TimeoutError()) or "")
        self.assertIn(f"au-delà de {commandes.LONGUEUR_MAX}", hooks.injugeable("ls; " * 3000 + "echo x > a") or "")
        self.assertIsNone(hooks.injugeable("ls; " * 3000))

    def test_jetons_ansi_c_et_substitutions(self):
        """La revue de B-0171, constats 1 et 6 : une substitution reste un
        mot, `$'…'` et `$"…"` se lisent comme le shell."""
        self.assertEqual(commandes.jetons("echo $'a\\x2fb\\'c' $\"d e\" $'\\cA'"), ["echo", "a/b'c", "d e", "$'\\cA'"])
        self.assertEqual(commandes.jetons("X=$(cd /tmp && pwd)/y; T=(a b) @(c|d)"),
                         ["X=$(cd /tmp && pwd)/y", ";", "T=(a b)", "@(c|d)"])
        self.assertEqual(commandes.jetons("(a);b)>f"), ["(", "a", ")", ";", "b", ")", ">", "f"])
        self.assertEqual(commandes.jetons("echo x # l'apostrophe d'un commentaire $(rm a)"), ["echo", "x"])
        self.assertEqual([c.programme for c in commandes.analyser("echo x # l'apostrophe $(rm a) `rm b`")], ["echo"])

    def test_un_diese_et_les_guillemets_d_une_substitution(self):
        """B-0207 : un `#` n'ouvre un commentaire qu'en tête d'un mot, et le
        commentaire laisse sa fin de ligne ; une substitution entre
        guillemets a ses propres guillemets."""
        for texte, attendu in (
                ("echo x # c\nls", ["echo", "x", "\n", "ls"]), ("echo x#; ls", ["echo", "x#", ";", "ls"]),
                ("[ $# -eq 0 ]; ls", ["[", "$#", "-eq", "0", "]", ";", "ls"]), ("a;#c\nb", ["a", ";", "\n", "b"]),
                ("echo ${#F} a#b \\#c", ["echo", "${#F}", "a#b", "#c"]), ("echo $(a)#b", ["echo", "$(a)#b"]),
                ('X="$(a "b c")"; ls', ['X=$(a "b c")', ";", "ls"]),
                ('echo "x $(a "; b") y"', ["echo", 'x $(a "; b") y']),
                ('echo "`a "b"`" c', ["echo", '`a "b"`', "c"]),
                ('echo "$(a "$(b "c")")"; ls', ["echo", '$(a "$(b "c")")', ";", "ls"])):
            with self.subTest(texte):
                self.assertEqual(commandes.jetons(texte), attendu)
        # Ce que lance une substitution entre guillemets se juge comme une
        # substitution nue (B-0260) ; un `cd` cité entre ses guillemets ne se
        # lit pas.
        simples = commandes.analyser('X="$(echo "; cd /tmp; ")"; ls')
        self.assertEqual([(c.argv, c.dossier) for c in simples], [(["echo", "; cd /tmp; "], ""), (["ls"], "")])

    def test_le_texte_d_une_substitution_entre_guillemets(self):
        """B-0260 : la commande que lance une substitution entre guillemets,
        par `$(…)` ou des accents graves, est rendue comme celle d'une
        substitution nue ; un calcul `$((…))` ne lance rien."""
        for texte, argvs in (('echo "$(rm -rf ..)"', [["rm", "-rf", ".."], ["echo", "$(rm -rf ..)"]]),
                             ('x="$(f; rm a)"', [["f"], ["rm", "a"]]),
                             ('echo "a `rm b` c"', [["rm", "b"], ["echo", "a `rm b` c"]]),
                             ('echo "$(a "$(rm "c")")"', [["rm", "c"], ["a", '$(rm "c")'], ["echo", '$(a "$(rm "c")")']]),
                             ('echo "$((1 + 2))"', [["echo", "$((1 + 2))"]])):
            with self.subTest(texte):
                self.assertEqual([c.argv for c in commandes.analyser(texte)], argvs)

    def test_accolades(self):
        self.assertEqual(commandes.accolades("a{b,c{d,e}}f"), ["abf", "acdf", "acef"])
        self.assertEqual(commandes.accolades("x{1..3}"), ["x1", "x2", "x3"])
        self.assertEqual(commandes.accolades("x{1..10..4}"), ["x1", "x5", "x9"])
        self.assertEqual(commandes.accolades("${F}{a}"), ["${F}{a}"])
        # La revue de B-0171, constat 9 : au-delà du plafond, ce que nomment
        # les accolades est inconnu ; la part d'avant elles, et les `..`
        # que leurs points pourraient former, disent seules où il tombe.
        I = commandes.INCONNU
        self.assertEqual(commandes.accolades("x{1..100000}"), [f"x{I}"])
        neuf = "{,a}{,b}{,c}{,d}{,e}{,f}{,g}{,h}{,i}"
        self.assertEqual(commandes.accolades(f".socle/{neuf}policy.toml"), [f".socle/{I}"])
        self.assertEqual(len(commandes.accolades(f".socle/{neuf[:-4]}policy.toml")), 256)
        self.assertEqual(commandes.accolades("/x/{1..300}/../y"), [f"/x/{I}/.."])
        self.assertEqual(commandes.accolades("/x/{.,a}{.,b}{1..300}/y"), [f"/x/{I}/.."])

    def test_un_motif_du_shell_croise_un_motif_de_chemin(self):
        for shell, chemin, dessous, attendu in (
                (".socle/pol*", ".socle/policy.toml", False, True),
                (".socle/p?licy.[st]oml", ".socle/policy.toml", False, True),
                (".socle/[!p]olicy.toml", ".socle/policy.toml", False, False),
                ("*/policy.toml", ".socle/policy.toml", False, False),  # `*` ne rend pas le `.` d'un nom
                (".so*", ".socle/policy.toml", False, False),
                (".so*", ".socle/policy.toml", True, True),
                (".socle/pol*", ".socle/policy.toml", True, True),
                ("build/*.o", ".socle/**", True, False),
                (".socle/git-hooks/post-*", ".socle/git-hooks/**", False, True),
                ("memory/requests/D-*.toml", "memory/requests/*.answer.toml", False, True),
                ("x/*.toml", "**/.claude/settings.json", False, False),
                (".claude/sett*", "**/.claude/settings.json", False, True)):
            with self.subTest(shell=shell, chemin=chemin):
                self.assertEqual(commandes.se_croisent(shell, chemin, dessous), attendu)

    def test_plusieurs_motifs_du_shell_croisent_un_motif_de_chemin(self):
        """B-0231 : un même chemin répond-il à chacun des motifs du shell et
        au motif de chemin, les filtres d'une même conjonction d'un `find`."""
        for shells, chemin, attendu in (
                (["**/*.json", ".claude/**"], ".claude/settings.json", True),
                (["**/*.json", "build/**"], ".claude/settings.json", False),
                (["**/settings*.json", "build/**"], "**/.claude/settings.json", True),
                (["*.toml", "*.json"], "**", False), (["build/**", "**.toml"], "build/a/b.toml", True),
                (["build/**", "**.toml"], ".socle/policy.toml", False), (["a*"], "abc", True)):
            with self.subTest(shells=shells, chemin=chemin):
                self.assertEqual(commandes.se_croisent_tous(shells, chemin, True), attendu)

    def test_un_motif_elargi_et_les_classes_posix(self):
        """La revue de B-0171, constat 8 : `dotglob`, `globstar`,
        `nocaseglob`, et les classes POSIX d'un `[…]`."""
        for shell, chemin, permissif, attendu in (
                ("*/policy.toml", ".socle/policy.toml", True, True),
                ("**/policy.toml", ".socle/policy.toml", True, True),
                ("**", ".socle/git-hooks/x", True, True),
                (".socle/POL*", ".socle/policy.toml", True, True),
                (".socle/POL*", ".socle/policy.toml", False, False),
                (".socle/[[:alpha:]]olicy.toml", ".socle/policy.toml", False, True),
                (".socle/[[:digit:]]olicy.toml", ".socle/policy.toml", False, False),
                (".socle/[![:digit:]]olicy.toml", ".socle/policy.toml", False, True),
                (".socle/[[:upper:]]olicy.toml", ".socle/policy.toml", True, True),
                (".socle/[[=p=]]olicy.toml", ".socle/policy.toml", False, True),
                (".socle/[[:inconnue:]]olicy.toml", ".socle/policy.toml", False, True),
                (".socle/[]p]olicy.toml", ".socle/policy.toml", False, True),
                ("[.]socle/policy.toml", ".socle/policy.toml", False, False)):
            with self.subTest(shell=shell, permissif=permissif):
                self.assertEqual(commandes.se_croisent(shell, chemin, permissif=permissif), attendu)

    def test_jetons_et_heredocs(self):
        self.assertEqual(commandes.jetons('echo "a b" > f'), ["echo", "a b", ">", "f"])
        self.assertEqual(commandes.sans_heredocs("cat <<'EOF'\ncorps\nEOF\nls"), "cat <<'EOF'\nls")

    def test_chaque_commande_d_un_pipeline_connait_celle_qui_la_precede(self):
        """B-0246 : chaque commande d'un pipeline porte celle qui écrit ce
        que lit son entrée ; une autre liste, ou la tête d'un pipeline, n'en
        a pas."""
        def amonts(texte):
            return [(c.argv[0], c.amont.argv[0] if c.amont else None) for c in commandes.analyser(texte)]

        self.assertEqual(amonts("a | b |& c; d && e | f"),
                         [("a", None), ("b", "a"), ("c", "b"), ("d", None), ("e", None), ("f", "e")])
        self.assertEqual(amonts("a |\n b"), [("a", None), ("b", "a")])
        self.assertEqual(amonts("{ a; b; } | c"), [("a", None), ("b", None), ("c", "b")])
        self.assertEqual(amonts("a $(x) | b $(y)"), [("x", None), ("a", None), ("y", None), ("b", "a")])

    def test_le_corps_d_un_heredoc_va_a_l_entree_de_sa_commande(self):
        """B-0229 : chaque commande porte le corps du heredoc que reçoit son
        entrée, tel qu'écrit, ses tabulations de tête retirées pour `<<-` ;
        une redirection de l'entrée qui le suit l'emporte, et le heredoc
        d'une substitution n'est pas celui de la commande qui suit."""
        def entrees(texte):
            return [(c.argv[0], c.entree) for c in commandes.analyser(texte)]

        self.assertEqual(entrees("python3 - <<'EOF'\na = '$X'\n  b\nEOF\necho y"),
                         [("python3", "a = '$X'\n  b"), ("echo", None)])
        self.assertEqual(entrees("cat <<A\na\nA\npython3 <<-B\n\tb\n\t\tc\n\tB"), [("cat", "a"), ("python3", "b\nc")])
        self.assertEqual(entrees("cat <<A <<B\na\nA\nb\nB"), [("cat", "b")])
        self.assertEqual(entrees("python3 <<-EOF\nx\nEOF"), [("python3", "x")])
        self.assertEqual(entrees("python3 - <<EOF < f\nx\nEOF"), [("python3", None)])
        self.assertEqual(entrees("python3 - <<EOF\nx"), [("python3", "x")])
        self.assertEqual(entrees("x=\"$(cat <<'EOF'\nm\nEOF\n)\"; python3 - <<'EOF'\nc\nEOF")[-1], ("python3", "c"))
        self.assertEqual(entrees("for i in 1 2; do python3 - <<E\nz\nE\ndone")[-2:], [("python3", "z")] * 2)

    def test_prefixes_et_bash_c(self):
        self.assertEqual([c.argv for c in commandes.analyser("x=1 sudo -u root env A=b rm f")], [["rm", "f"]])
        self.assertIn(["rm", "-rf", "/"], [c.argv for c in commandes.analyser("bash -c 'rm -rf /'")])

    def test_uv_run_et_poetry_run_avec_leurs_options(self):
        """B-0248 : la commande que lancent `uv run` et `poetry run`, leurs
        options sautées, et la valeur de celles qui en prennent une."""
        for texte, argv in (("uv run --with requests -p 3.12 python -c x", ["python", "-c", "x"]),
                            ("uv --directory sub run --frozen -w x pytest", ["pytest"]),
                            ("uv run --python=3.12 -- rm f", ["rm", "f"]), ("uv run -m pytest -q", ["pytest", "-q"]),
                            ("poetry -C sub run -n pytest -x", ["pytest", "-x"]),
                            ("x=1 /usr/bin/uv run env A=b rm f", ["rm", "f"]),
                            ("uv pip install x", ["uv", "pip", "install", "x"]), ("uv run", ["uv", "run"]),
                            ("uv run --", ["uv", "run", "--"]), ("poetry install", ["poetry", "install"])):
            with self.subTest(texte):
                self.assertEqual([c.argv for c in commandes.analyser(texte)], [argv])

    def test_options_drapeaux_et_sous_commande_git(self):
        options, args = commandes.options_et_arguments(["-fu", "origin", "--", "-x"])
        self.assertEqual((options, args), (["-fu"], ["origin", "-x"]))
        self.assertTrue(commandes.drapeau(["-fu"], "f"))
        self.assertTrue(commandes.drapeau(["--force-with-lease=x"], "", ("--force-with-lease",)))
        self.assertFalse(commandes.drapeau(["-u"], "f"))
        self.assertEqual(commandes.git_sous_commande(["git", "-C", ".", "-c", "a=b", "push", "-f"]), ("push", ["-f"]))


class TestJugements(unittest.TestCase):
    def test_programme(self):
        self.assertEqual(commandes.analyser("/usr/bin/git status")[0].programme, "git")

    def test_ecrits_d_une_destination_par_option(self):
        """B-0206 : `cp -t`, `install -t`, `mv -t` et `sort -o` écrivent la
        valeur de leur option ; `bash` ouvre sa commande quel que soit le
        groupe qui porte `-c`."""
        for cmd, ecrits in (("cp -t d a b", ["d"]), ("cp -rtd a", ["d"]), ("cp -Stx a d", ["d"]),
                            ("install -m 755 -t d a", ["d"]), ("install -mt d a", ["a"]), ("cp --targ=d a", ["d"]),
                            ("mv -t d a", ["d", "a"]), ("mv -td a", ["a", "d"]), ("cp a b d", ["d"]),
                            ("sort -o f a", ["f"]), ("sort -k2 -uof a", ["f"]), ("sort --output f a", ["f"]),
                            ("sort -t o a", []), ("find . -exec cp {} d \\;", ["d"]), ("find . -delete", [])):
            with self.subTest(cmd):
                self.assertEqual(hooks.ecrits(commandes.analyser(cmd)[0]), ecrits)
        for cmd, lance in (("bash -ec 'rm a'", True), ("bash -o pipefail -c 'rm a'", True), ("sh -c -- 'rm a'", True),
                           ("bash --norc -lc 'rm a'", True), ("bash -x s.sh -c 'rm a'", False), ("bash -c", False),
                           ("bash +o posix -ec 'rm a'", True)):
            with self.subTest(cmd):
                self.assertEqual(["rm", "a"] in [c.argv for c in commandes.analyser(cmd)], lance)

    def test_ecrits(self):
        c = commandes.analyser(f"{G} mv a .socle/b")[0]
        self.assertEqual(hooks.ecrits(c), ["a", ".socle/b"])
        c = commandes.analyser("cd .socle && echo x > $F")[-1]
        self.assertEqual((hooks.ecrits(c), hooks.ecrits_bruts(c)), ([".socle/$F"], ["$F"]))
        # B-0171 : le script d'un `sed -i` ou d'un `perl -i` n'est pas un
        # chemin écrit ; une variable qu'il cite ne fait rien refuser.
        for cmd in ('sed -i -e "s/$A/b/" -e s/c/d/ f', "sed -ne s/a/b/p -i f", "sed -i -f $SCRIPT f",
                    "sed --expression=s/a/b/ -i f", 'perl -i -p -e "s/$x/y/" f', "perl -pi -e s/a/b/ f",
                    "sed -i.bak s/a/b/ f", "sed -i -- s/a/b/ f",
                    # La revue de B-0171, constat 10 : un script collé à son
                    # option ; `-i` prend le reste de son groupe pour suffixe.
                    'sed -i -e"s/$A/b/" f', "perl -i -pe's/^/x/' f", "sed -nes/a/b/p -i f", "sed -ie s/a/b/ f",
                    "perl -pie s/a/b/ f", "perl -pi.bak -es/a/b/ f", "perl -0777 -i -pe s/a/b/ f",
                    "sed -l 80 -i s/a/b/ f", "sed --line-length 80 --in-place=.bak -e s/a/b/ f"):
            with self.subTest(cmd):
                self.assertEqual(hooks.ecrits(commandes.analyser(cmd)[0]), ["f"])
        # Sans `-i`, rien n'est réécrit, même si le script porte un `i`.
        for cmd in ("sed -e's/x/i/' f", "sed -n s/i/j/p f", "perl -pe 's/i/j/' f"):
            with self.subTest(cmd):
                self.assertEqual(hooks.ecrits(commandes.analyser(cmd)[0]), [])

    def test_irreversible_et_commande_humaine(self):
        racine = Path(".")
        self.assertEqual(hooks.irreversible(racine, commandes.analyser(f"{G} {P} -fu o b")[0]), "push forcé")
        self.assertIsNone(hooks.irreversible(racine, commandes.analyser("echo push")[0]))
        h = hooks.commande_humaine(commandes.analyser(f'python3 "{L}" --root . answer D-1 x')[0])
        self.assertEqual(h[0], "answer")
        self.assertIsNone(hooks.commande_humaine(commandes.analyser("grep -n 'socle answer' AGENTS.md")[0]))


if __name__ == "__main__":
    unittest.main()
