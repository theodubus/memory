"""B-0399 : aucun test de l'atelier ne copie un dépôt où la maintenance
automatique de git peut écrire pendant la copie."""

import contextlib
import io
import re
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import installer as installeur
from tests import depots_modeles

TESTS = Path(__file__).resolve().parent

# Une copie de dossier dont la source est un dépôt modèle de la classe.
COPIE_D_UN_MODELE = re.compile(r"copytree\(\s*(?:self|cls)\.modele\b")


def reglage(racine: Path, cle: str) -> str:
    return subprocess.run(["git", "config", "--get", cle], cwd=racine, capture_output=True,
                          text=True).stdout.strip()


class TestDepotsModeles(unittest.TestCase):

    def test_initialiser_coupe_la_maintenance_avant_tout_commit(self):
        racine = Path(tempfile.mkdtemp(prefix="socle-depot-modele-"))
        self.addCleanup(shutil.rmtree, racine, ignore_errors=True)
        depots_modeles.initialiser(racine)
        # Aucun commit encore : la maintenance est coupée avant le premier.
        tete = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=racine,
                              capture_output=True, text=True)
        self.assertNotEqual(tete.returncode, 0)
        self.assertEqual(subprocess.run(["git", "symbolic-ref", "--short", "HEAD"], cwd=racine,
                                        capture_output=True, text=True).stdout.strip(), "main")
        self.assertEqual(reglage(racine, "gc.auto"), "0")
        self.assertEqual(reglage(racine, "maintenance.auto"), "false")

    def test_chaque_module_qui_copie_un_modele_l_initialise_sans_maintenance(self):
        copieurs = []
        for module in sorted(TESTS.glob("*.py")):
            texte = module.read_text(encoding="utf-8")
            if not COPIE_D_UN_MODELE.search(texte):
                continue
            copieurs.append(module.name)
            with self.subTest(module=module.name):
                self.assertIn("depots_modeles.initialiser(", texte)
                # Le dépôt modèle ne naît pas d'un `git init` direct.
                self.assertIsNone(re.search(r"""["']init["']""", texte.split("def setUp(self)")[0]
                                            .split("def setUpClass(cls)")[-1]))
        # Le motif voit encore les copies : le test ne passe pas à vide.
        self.assertTrue(copieurs)


class TestInstallerSansAudit(unittest.TestCase):
    """T-0348 : l'installation d'un dépôt de tests ne lance pas l'audit
    final, et pose par ailleurs ce que l'installeur pose."""

    def depot(self) -> Path:
        # Le même nom de dossier d'un dépôt à l'autre : la mémoire le reprend.
        racine = Path(self.enterContext(tempfile.TemporaryDirectory(prefix="socle-sans-audit-"))) / "projet"
        racine.mkdir()
        depots_modeles.initialiser(racine)
        (racine / "calc.py").write_text("x = 1\n", encoding="utf-8")
        return racine

    def pose(self, racine: Path) -> dict[str, bytes]:
        """Les fichiers posés, hors de git et du code compilé, que l'audit
        laisse en se lançant."""
        return {f.relative_to(racine).as_posix(): f.read_bytes() for f in racine.rglob("*")
                if f.is_file() and ".git" not in f.relative_to(racine).parts and "__pycache__" not in f.parts}

    def test_pose_les_memes_fichiers_que_l_installeur_sans_lancer_son_audit(self):
        sans, avec, lances = self.depot(), self.depot(), []
        run = subprocess.run

        def noter(args, *a, **k):
            lances.append("check" in args)
            return run(args, *a, **k)

        with unittest.mock.patch.object(subprocess, "run", noter):
            depots_modeles.installer(sans)
            self.assertNotIn(True, lances)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(installeur.installer(avec, "python", "@essai", source=depots_modeles.MOTEUR), 0)
        # L'installeur, lui, lance encore l'audit par là : le test ne passe
        # pas à vide.
        self.assertEqual(lances.count(True), 1)
        self.assertEqual(self.pose(sans), self.pose(avec))
        self.assertEqual(run(["git", "status", "--porcelain"], cwd=sans, capture_output=True, text=True).stdout,
                         run(["git", "status", "--porcelain"], cwd=avec, capture_output=True, text=True).stdout)

    def test_une_installation_refusee_leve_une_erreur_avec_sa_sortie(self):
        racine = self.depot()
        (racine / "calc.py").unlink()
        with self.assertRaisesRegex(AssertionError, r"^installation refusée \(code 2\) :\nrefus : langage non détecté"):
            depots_modeles.installer(racine, "auto")


if __name__ == "__main__":
    unittest.main()
