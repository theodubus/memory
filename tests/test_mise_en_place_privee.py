"""D-0360 : la mise en place de la mémoire privée, telle que le skill
`socle-private-memory` la dit, déroulée jusqu'à la CI, les hooks git actifs."""

import os
import re
import shlex
import subprocess
import unittest
import unittest.mock
from pathlib import Path

from socle import config, context as contexte, hooks, installer as installeur, private as prive, private_setup
from tests import test_tout_prive
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite


class Projet(unittest.TestCase):
    """Un projet, son dépôt privé vide, et son dépôt public distant."""

    setUp = test_tout_prive.TestMiseEnPlace.setUp
    socle = test_tout_prive.TestMiseEnPlace.socle
    mettre_en_place = test_tout_prive.TestMiseEnPlace.mettre_en_place

    def installer(self, *args) -> str:
        """L'installeur, sans son audit, que ces tests ne lisent pas."""
        with unittest.mock.patch.object(installeur, "_audit", return_value=(0, [])):
            return test_tout_prive.TestMiseEnPlace.installer(self, *args)


class TestMiseEnPlaceDuSkill(Projet):
    @staticmethod
    def commandes(nom: str, titre: str) -> list[str]:
        """Celle de l'installeur, dans le texte, puis celles du bloc."""
        skill = (Path(installeur.__file__).parent / "templates/skills/socle-private-memory" / nom).read_text()
        section = skill.split(f"## {titre}\n", 1)[1]
        installe = re.search(r"`(python3 \.socle/socle install\s[^`]+)`", section)[1]
        bloc = re.search(r"```sh\n(.*?)```", section, re.S)[1]
        return [" ".join(installe.split()), *(" ".join(c.split()) for c in bloc.replace("\\\n", " ").splitlines())]

    def derouler(self, a_convertir: bool, installe: bool = True) -> None:
        """Les commandes du skill, dans leur ordre, chacune lancée dans le
        projet comme l'agent la lance, les hooks git actifs. Un projet qui n'a
        pas encore le socle a reçu les siennes de son installation."""
        commandes = self.commandes("SKILL.md", "La mettre en place")
        self.assertEqual(len(commandes), 11)
        (self.dossier / "question.txt").write_text(
            "Je crée le dépôt privé `memoire`, j'y mets toute la mémoire, et la politique le dit : deux fichiers protégés "
            "changent, `.socle/policy.toml` et `.socle/engine.lock`"
            + (" ; celle qui existe y passe par `socle private convert`" if a_convertir else "") + ". D'accord ?\n")
        (self.dossier / "citation.txt").write_text("Oui vas-y\n")
        valeurs = {"<adresse>": str(self.nu), "<nom>": "Théo", "<la décision>": "Mettre toute la mémoire en privé",
                   "<question>": str(self.dossier / "question.txt"), "<citation>": str(self.dossier / "citation.txt"),
                   "<message>": "La mémoire", "<branche>": "travail"}
        # L'humain a dit oui à un agent : `CLAUDECODE` n'est pas de l'essai.
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
        for commande in commandes[0 if installe else 1:]:
            for trou, valeur in valeurs.items():
                commande = commande.replace(trou, valeur)
            self.assertNotRegex(commande, r"<[^>]+>")
            if not a_convertir:
                if "private convert" in commande:
                    continue
                commande = commande.replace(" --public", "")
            self.assertIsNone(hooks.refus_bash(config.Projet.charger(self.racine), commande), commande)
            r = subprocess.run(shlex.split(commande), cwd=self.racine, capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, f"{commande}\n{r.stdout}{r.stderr}")

    def origine(self) -> None:
        nu = self.dossier / "public.git"
        git(self.dossier, "init", "-q", "--bare", "-b", "main", str(nu))
        git(self.racine, "remote", "add", "origin", str(nu))

    def juger(self, base: str | None) -> list[tuple[str, str]]:
        """Ce que la CI refuse de la tête, lue avec la mémoire privée."""
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")
        self.assertEqual(prive.lire_verrou(self.racine), git(self.prive, "rev-parse", "HEAD").strip())
        self.assertTrue(prive.sur_un_distant(self.prive, prive.lire_verrou(self.racine)))
        self.assertEqual(git(self.racine, "config", "core.hooksPath").strip(), ".socle/git-hooks")
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", tete="HEAD", base=base)
        return [(c.controle, c.message) for c in contexte.executer(ctx).erreurs()]

    def test_le_skill_anglais_dit_les_memes_commandes(self):
        anglais, francais = ([re.sub(r"<[^>]+>", "<…>", c) for c in self.commandes(*x)] for x in (
            ("SKILL.en.md", "Setting it up"), ("SKILL.md", "La mettre en place")))
        self.assertEqual([c.replace(" approve ", " valider ") for c in anglais], francais)

    def test_l_accord_que_dit_le_skill_nomme_les_fichiers_proteges_qui_changent(self):
        """Sans quoi `socle decision --protected` refuse, l'accord déjà donné."""
        for nom in ("SKILL.md", "SKILL.en.md"):
            skill = (Path(installeur.__file__).parent / "templates/skills/socle-private-memory" / nom).read_text()
            accord = re.search(r"(?ms)^1\. \*\*(?:L'accord|The agreement).*?(?=^2\. )", skill)[0]
            for fichier in (".socle/policy.toml", ".socle/engine.lock"):
                self.assertIn(f"`{fichier}`", accord)

    def test_la_mise_en_place_que_dit_le_skill_sur_un_projet_qui_a_une_memoire(self):
        self.installer()
        self.origine()
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "Le socle", "--no-verify")
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")
        git(self.racine, "remote", "set-head", "origin", "main")
        git(self.racine, "checkout", "-q", "-b", "travail")
        self.derouler(a_convertir=True)
        self.assertEqual(self.juger("origin/main"), [])
        # Sa réponse couvre la politique, et n'est nulle part en public.
        decision = next((self.prive / "requests").glob(f"{P}D-0001-*.md")).read_text()
        self.assertRegex(decision, r"\n- `\.socle/policy\.toml` sha256:[0-9a-f]{16}\n")
        self.assertEqual(re.findall(r"(?m)^- `(\S+)` sha256:[0-9a-f]{16}$", decision),
                         [".socle/engine.lock", ".socle/policy.toml"])
        self.assertEqual(git(self.racine, "ls-files", "memory/requests").split(), ["memory/requests/.gitkeep"])

    def test_la_mise_en_place_que_dit_le_skill_dans_un_depot_sans_commit(self):
        """Le cas d'un projet qui reprend sa mémoire dans un dépôt neuf : elle
        n'est jamais publique."""
        self.installer()
        self.origine()
        git(self.racine, "checkout", "-q", "-b", "travail")
        self.derouler(a_convertir=True)
        self.assertEqual(self.juger(None), [])
        self.assertEqual(git(self.racine, "log", "--format=%H", "--", "memory/requests/*.toml", "memory/journal"), "")
        self.assertEqual(len(list((self.prive / "requests").glob("*.answer.toml"))), 1)

    def test_la_mise_en_place_que_dit_le_skill_sans_memoire_a_convertir(self):
        self.installer("--private", "compagnon", "--private-layers", "all")
        self.origine()
        git(self.racine, "checkout", "-q", "-b", "travail")
        self.derouler(a_convertir=False, installe=False)
        self.assertEqual(self.juger(None), [])
        self.assertEqual(git(self.racine, "ls-files", "memory"), "")
        self.assertEqual(len(list((self.prive / "requests").glob("*.answer.toml"))), 1)


class TestReglages(Projet):
    def test_relancee_elle_ne_fait_pas_reculer_le_verrou(self):
        self.installer("--private", "compagnon", "--private-layers", "all")
        self.mettre_en_place()
        ancien = git(self.prive, "rev-parse", "HEAD").strip()
        (self.prive / "notes.md").write_text("Une note.\n")
        git(self.prive, "add", "-A")
        git(self.prive, "commit", "-qm", "Une note")
        self.assertEqual(self.socle("private", "lock")[0], 0)
        verrou = prive.lire_verrou(self.racine)
        self.assertIsNone(prive.refus_du_verrou(self.racine))
        git(self.prive, "checkout", "-q", "--detach", ancien)
        ignores = (self.racine / ".gitignore").read_bytes()
        code, sortie = self.socle("private", "setup", "--repo", str(self.nu))
        self.assertEqual(code, 1, sortie)
        self.assertIn("au lieu de faire reculer le verrou", sortie)
        self.assertEqual(self.socle("private", "lock")[1].strip(), prive.refus_du_verrou(self.racine))
        self.assertIn("au lieu de faire reculer le verrou",
                      self.installer("--private", "compagnon", "--private-layers", "all"))
        self.assertEqual(prive.lire_verrou(self.racine), verrou)
        self.assertEqual((self.racine / ".gitignore").read_bytes(), ignores)

    def test_les_commandes_de_la_cle_se_lancent_hors_d_un_depot(self):
        gestes = private_setup.gestes_github("https://github.com/o/prive", "https://github.com/o/public",
                                                  Path("socle-ci"))
        commandes = [l.strip() for l in gestes if l.strip().startswith("gh ")]
        self.assertEqual(len(commandes), 3)
        self.assertEqual([re.search(r" --repo (\S+)", c)[1] for c in commandes], ["o/prive", "o/public", "o/public"])
        # L'adresse publique inconnue, son trou se voit.
        sans = "\n".join(private_setup.gestes_github("https://github.com/o/prive", None, Path("socle-ci")))
        self.assertEqual(sans.count("--repo <le dépôt public>"), 2)

    def test_les_couches_nommees_s_ecrivent_dans_la_section_deja_la(self):
        self.installer()
        politique = self.racine / ".socle/policy.toml"
        sans = re.sub(r"(?ms)^# \[private\]\n.*?\n\n", "", politique.read_text() + "\n\n").rstrip()
        for avant in ('mode = "compagnon"\nreview = "lots"\nrequests = false\n',
                      'mode = "compagnon"\nlayers = [\n  "journal",  # le mois\n  "backlog",\n]\nreview = "lots"\n'):
            with self.subTest(avant):
                politique.write_text(f"{sans}\n\n[private]\n{avant}\n[essai]\nlayers = [\"journal\"]\n")
                self.assertEqual(installeur.couches_de_la_politique(politique.read_text(), ["journal"]).count("layers = "), 2)
                self.assertFalse(prive.tout_prive(config.Projet.charger(self.racine)))
                sortie = self.installer("--private", "compagnon", "--private-layers", "all")
                self.assertIn("un changement protégé, à approuver", sortie)
                projet = config.Projet.charger(self.racine)
                self.assertTrue(prive.tout_prive(projet))
                self.assertEqual((prive.relecture(projet), prive.mode(projet)), ("lots", "compagnon"))
                self.assertEqual(projet.politique["essai"], {"layers": ["journal"]})
                ecrite = politique.read_text()
                self.assertNotIn("couches privées de la politique",
                                 self.installer("--private", "compagnon", "--private-layers", "all"))
                self.assertEqual(politique.read_text(), ecrite)
        self.assertIn("choisit déjà le mode `compagnon`", self.installer("--private", "chiffre"))
        self.assertEqual(politique.read_text(), ecrite)
        self.assertFalse((self.racine / ".gitattributes").exists())


if __name__ == "__main__":
    unittest.main()
