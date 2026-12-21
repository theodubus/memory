"""B-0483 : un fichier protégé que l'humain a commité lui-même, sur une branche
à lui, depuis l'éditeur web de GitHub. Chez chess, `socle new request
--protected`, qui ne voit que les changements non commités, ne le listait
pas : la ligne d'empreinte s'est écrite à la main, et une quinzaine d'appels
ont passé à le faire approuver."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import checks_ratchet, cli, config, context as contexte, hooks, installer as installeur
from socle.report import Rapport
from tests import depots_modeles
from tests.test_approbation import MOTEUR, git

WORKFLOW = ".github/workflows/socle.yml"
SESSION = "session-d-essai"


class ProjetPousse(unittest.TestCase):
    """Un projet installé, poussé sur une origine locale ; l'agent sur
    `travail`, l'humain sur `humain`."""

    @classmethod
    def setUpClass(cls):
        cls.modele = Path(tempfile.mkdtemp(prefix="socle-par-l-humain-modele-"))
        depots_modeles.initialiser(cls.modele)
        (cls.modele / "calc.py").write_text("x = 1\n")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(cls.modele, "python", "@essai", source=MOTEUR)
        hooks.installer_hooks_git(cls.modele)
        pol = cls.modele / ".socle/policy.toml"
        pol.write_text(pol.read_text().replace("[human]\n", '[human]\nrepo_url = "https://github.com/x/y"\n', 1))
        git(cls.modele, "add", "-A")
        git(cls.modele, "commit", "-qm", "installation", "--no-verify")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.modele, ignore_errors=True)

    def setUp(self):
        self.enterContext(unittest.mock.patch.dict(os.environ))
        os.environ.pop("CLAUDECODE", None)
        dossier = Path(tempfile.mkdtemp(prefix="socle-par-l-humain-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        self.racine = dossier / "projet"
        shutil.copytree(self.modele, self.racine)
        git(dossier, "init", "-q", "--bare", "origine.git")
        git(self.racine, "remote", "add", "origin", str(dossier / "origine.git"))
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")

    def changer(self, chemin: str, branche: str, depuis: str = "main", ligne: str = "# une ligne de plus\n",
                en_tete: bool = False):
        """Un commit sur `branche`, créée depuis `depuis` si elle manque, qui
        ajoute une ligne à `chemin`."""
        if git(self.racine, "branch", "--list", branche).strip():
            git(self.racine, "checkout", "-q", branche)
        else:
            git(self.racine, "checkout", "-q", "-b", branche, depuis)
        f = self.racine / chemin
        texte = f.read_text() if f.exists() else ""
        f.write_text(ligne + texte if en_tete else texte + ligne)
        self.commit(f"{chemin}, sur {branche}")

    def commit(self, message: str):
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message, "--no-verify")

    def nouvelle_demande(self, *args) -> tuple[int, str]:
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreurs):
            code = cli.main(["--root", str(self.racine), "new", "request", "Approuver le changement", *args])
        return code, erreurs.getvalue()

    def demandes(self) -> list[Path]:
        return sorted((self.racine / "memory/requests").glob("D-*.md"))


class TestProtectedFrom(ProjetPousse):
    """T-0336 : `--protected --from <ref>`."""

    def cites(self, ref: str) -> list[str]:
        """Les lignes d'empreinte de la demande que pose `--from`, retirée
        ensuite."""
        self.assertEqual(self.nouvelle_demande("--protected", "--from", ref), (0, ""))
        demande, = self.demandes()
        texte = demande.read_text()
        demande.unlink()
        return texte.split("## Éléments cités\n\n", 1)[1].split("\n\n", 1)[0].splitlines()

    def test_la_ligne_est_celle_que_la_fusion_fera_attendre(self):
        self.changer(WORKFLOW, "humain")
        self.changer("calc.py", "travail")
        self.assertEqual(self.nouvelle_demande("--protected")[0], 2)
        ligne, = self.cites("humain")
        self.assertRegex(ligne, r"^- `\.github/workflows/socle\.yml` sha256:[0-9a-f]{16}$")
        self.assertEqual(cli.lignes_d_empreinte_a(config.Projet.charger(self.racine), "humain"), ([ligne], ""))
        # Une branche ou un commit : la même ligne.
        self.assertEqual(self.cites(git(self.racine, "rev-parse", "humain").strip()), [ligne])
        git(self.racine, "merge", "-q", "--no-edit", "--no-verify", "humain")
        r = Rapport()
        checks_ratchet.proteges(contexte.Contexte(config.Projet.charger(self.racine), base="origin/main"), r)
        faute, = r.erreurs("protege.fichiers")
        self.assertIn(ligne.split()[-1], faute.message)

    def test_un_fichier_que_la_reference_supprime_s_y_ecrit_par_son_mot(self):
        git(self.racine, "checkout", "-q", "-b", "humain")
        (self.racine / WORKFLOW).unlink()
        self.commit("sans le workflow")
        self.changer("calc.py", "travail")
        self.assertEqual(self.cites("humain"), [f"- `{WORKFLOW}` supprimé"])

    def test_seul_ce_que_l_humain_change_se_liste(self):
        """La branche de l'humain part d'un `main` plus récent que celle de
        l'agent : ce que `main` a changé y est approuvé, et la fusion ne le
        jugera pas. Ce que l'agent a changé de son côté n'est pas de l'humain
        non plus."""
        self.changer(".github/CODEOWNERS", "travail")
        self.changer(WORKFLOW, "main")
        git(self.racine, "push", "-q", "--no-verify", "origin", "main")
        self.changer(".socle/adapter.toml", "humain")
        git(self.racine, "checkout", "-q", "travail")
        self.assertEqual([l.split()[1] for l in self.cites("humain")], ["`.socle/adapter.toml`"])

    def test_les_refus_n_ecrivent_rien(self):
        self.changer(WORKFLOW, "humain")
        self.changer("autre.py", "sans-protege")
        self.changer("calc.py", "travail")
        for args, motif in ((("--protected", "--from", "origin/absente"), "ni une branche ni un commit"),
                            (("--protected", "--from", "sans-protege"), "ne change aucun fichier protégé"),
                            (("--from", "humain"), "ne vaut qu'avec `--protected`")):
            with self.subTest(args=args):
                code, erreurs = self.nouvelle_demande(*args)
                self.assertEqual(code, 2)
                self.assertIn(motif, erreurs)
        # Changé des deux côtés, il n'aurait, fusionné, l'empreinte d'aucun.
        self.changer(WORKFLOW, "travail", ligne="# en tête\n", en_tete=True)
        code, erreurs = self.nouvelle_demande("--protected", "--from", "humain")
        self.assertEqual(code, 2)
        self.assertIn(f"`{WORKFLOW}` a changé aussi sur cette branche", erreurs)
        self.assertEqual(self.demandes(), [])


class TestLeCheminDuSkill(ProjetPousse):
    """T-0337 : le chemin que dit le skill `socle-request`, rejoué hooks git
    compris, chaque geste celui d'un agent."""

    SECTIONS = {
        "Décision demandée": "Accepter dans la branche de travail le workflow que tu as changé sur la tienne ?",
        "Contexte": (
            "**Le projet.** Un petit calcul en Python, tenu par une seule personne, avec sa vérification "
            "automatique à chaque envoi sur le dépôt commun.\n\n"
            "**Le chantier.** Le calcul change de valeur ; il est fait sur la branche de travail, et il reste à y "
            "faire entrer ton changement de la vérification automatique avant de tout fusionner.\n\n"
            "**La question.** Tu as changé toi-même, depuis ton navigateur, le fichier qui décrit cette "
            "vérification. Il est protégé : il n'entre dans la branche de travail qu'avec ton accord écrit, même "
            "quand le changement vient de toi."),
        "Où regarder": "- https://github.com/x/y/tree/humain — la ligne ajoutée à la fin du workflow.",
        "Options": ("- **Accepter** : effort nul, risque faible, réversible par un commit.\n"
                    "- **Refuser** : effort nul, risque nul, réversible."),
        "Conséquences": ("- Si tu valides : ta branche se fusionne dans la branche de travail.\n"
                         "- Si tu refuses : ton changement reste sur ta branche.\n"
                         "- Sans réponse : rien ne se fusionne."),
        "Recommandation": "Valider. Vérifié : une seule ligne change. Supposé : elle est voulue.",
        "Réponses possibles": ("- `valider` — le workflow entre tel que tu l'as écrit.\n"
                               "- `refuser` — rien n'entre.\n"
                               "- `contexte-insuffisant` — je récris la demande."),
    }

    def agent(self, *args, check: bool = True) -> subprocess.CompletedProcess:
        """Une commande git de l'agent, tous ses hooks git actifs."""
        hooks.tracer(self.racine, "PreToolUse", SESSION, "Bash")
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
        env |= {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t", "CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": SESSION}
        r = subprocess.run(["git", *args], cwd=self.racine, capture_output=True, text=True, env=env)
        if check:
            self.assertEqual(r.returncode, 0, f"git {' '.join(args)} : {r.stdout}{r.stderr}")
        return r

    def livrer(self, message: str):
        self.agent("add", "-A")
        self.agent("commit", "-q", "-m", message)
        self.agent("push", "-q", "-u", "origin", "travail")

    def remplir(self, demande: Path):
        """Les huit champs, les lignes d'empreinte laissées telles que `new
        request` les a écrites."""
        tete, *sections = demande.read_text().split("\n## ")
        res = [tete]
        for s in sections:
            titre, corps = s.split("\n", 1)
            if titre == "Éléments cités":
                corps = "\n" + "\n".join(l for l in corps.splitlines() if " sha256:" in l) + "\n"
            else:
                corps = f"\n{self.SECTIONS[titre]}\n"
            res.append(f"{titre}\n{corps}")
        demande.write_text("\n## ".join(res))

    def test_la_demande_la_reponse_puis_la_fusion_passent_les_hooks(self):
        self.assertEqual(git(self.racine, "config", "core.hooksPath").strip(), ".socle/git-hooks")
        hooks.tracer(self.racine, "SessionStart", SESSION, "startup")
        self.changer(WORKFLOW, "humain")
        git(self.racine, "push", "-q", "--no-verify", "origin", "humain")
        git(self.racine, "checkout", "-q", "-b", "travail", "main")
        # Sans la demande, la fusion est refusée : le défaut que le chemin lève.
        r = self.agent("merge", "--no-edit", "--no-ff", "origin/humain", check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("protege.fichiers", r.stdout + r.stderr)
        git(self.racine, "merge", "--abort")

        self.assertEqual(self.nouvelle_demande("--protected", "--from", "origin/humain"), (0, ""))
        demande, = self.demandes()
        self.remplir(demande)
        self.livrer("mémoire: la demande")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as erreurs:
            code = cli.main(["--root", str(self.racine), "answer", "D-0001", "valider", "--relayed", "--by", "Théo",
                             "--quote", "oui, valide"])
        self.assertEqual(code, 0, erreurs.getvalue())
        self.livrer("mémoire: la réponse")
        self.agent("merge", "--no-edit", "origin/humain")

        self.assertEqual(git(self.racine, "status", "--porcelain"), "")
        self.assertEqual(git(self.racine, "rev-list", "--count", "--merges", "origin/main..HEAD").strip(), "1")
        self.assertEqual(git(self.racine, "diff", "--name-only", "humain", "HEAD", "--", WORKFLOW), "")
        # La CI, qui juge la branche contre `main`, le laisse passer aussi.
        r = Rapport()
        checks_ratchet.proteges(contexte.Contexte(config.Projet.charger(self.racine), base="origin/main",
                                                  tete="HEAD"), r)
        self.assertEqual([c.message for c in r.erreurs()], [])
        self.assertIn("validée par D-0001", r.texte())
        self.agent("push", "-q", "origin", "travail")

    def test_le_skill_dit_ce_chemin_dans_cet_ordre(self):
        etapes = {"fr": ["jamais dans une copie détachée", "--protected --from origin/<sa branche>",
                         "la réponse, consignée, commitée et poussée", "git merge --no-edit origin/<sa branche>"],
                  "en": ["never in a detached copy", "--protected --from origin/<their branch>",
                         "the answer, recorded, committed and pushed", "git merge --no-edit origin/<their branch>"]}
        for lg, attendues in etapes.items():
            installeur.poser_skills(self.racine, lg)
            texte = " ".join((self.racine / installeur.SKILLS / "socle-request/SKILL.md").read_text().split())
            places = [texte.find(e) for e in attendues]
            with self.subTest(langue=lg):
                self.assertNotIn(-1, places)
                self.assertEqual(places, sorted(places))


if __name__ == "__main__":
    unittest.main()
