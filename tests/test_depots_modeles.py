"""B-0399 : aucun test de l'atelier ne copie un dépôt où la maintenance
automatique de git peut écrire pendant la copie."""

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
