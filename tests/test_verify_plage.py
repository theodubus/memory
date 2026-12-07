"""B-0407 (T-0263) : `verify --fast` juge aussi, sur l'arbre, la plage que le
hook avant push jugera, depuis le commit de la branche distante, quand il
n'est pas la base de travail : une entrée du journal poussée puis retouchée
s'y voit avant le commit, et non plus au push seulement."""

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

from socle import cli, config, hooks, installer as installeur
from tests.test_attendus import MOTEUR, TEST, git


class TestVerifyJugeLaPlageQuiPartira(unittest.TestCase):
    """Un projet installé, poussé sur une origine nue ; la branche de travail
    y ajoute une entrée du journal."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-verify-plage-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        origine = self.racine.parent / (self.racine.name + "-origine.git")
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        (self.racine / "tests").mkdir()
        (self.racine / "tests/test_calc.py").write_text(TEST.format(attendu=4))
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        self.commit("base")
        git(self.racine.parent, "init", "-q", "--bare", str(origine))
        git(self.racine, "remote", "add", "origin", str(origine))
        git(self.racine, "push", "-q", "--no-verify", "origin", "main")
        git(self.racine, "checkout", "-qb", "travail")
        self.assertEqual(self.socle("new", "journal", "Une entrée de la branche")[0], 0)
        self.journal = next((self.racine / "memory/journal").glob("*.md"))
        texte = self.journal.read_text(encoding="utf-8")
        self.journal.write_text(texte.replace("<ce qui s'est passé, avec ses références>",
                                              "Ce que la branche a fait."), encoding="utf-8")
        self.commit("L'entrée du journal")

    def commit(self, message):
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message, "--no-verify")

    def socle(self, *args) -> tuple[int, str]:
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(io.StringIO()):
            code = cli.main(["--root", str(self.racine), *args])
        return code, sortie.getvalue()

    def retoucher(self):
        texte = self.journal.read_text(encoding="utf-8")
        self.journal.write_text(texte.replace("Ce que la branche a fait.", "Ce que la branche a refait."),
                                encoding="utf-8")

    def test_une_entree_poussee_puis_retouchee_fait_refuser_avant_le_commit(self):
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "travail")
        self.retoucher()
        code, sortie = self.socle("verify", "--fast")
        self.assertEqual(code, 1, sortie)
        self.assertIn("memoire.ajout-seul", sortie)

    def test_la_ligne_du_push_de_la_branche_porte_son_commit_distant(self):
        projet = config.Projet.charger(self.racine)
        tete = git(self.racine, "rev-parse", "HEAD").strip()
        self.assertEqual(hooks.push_de_la_branche(projet, None),
                         [f"refs/heads/travail {tete} refs/heads/travail {'0' * 40}"])
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "travail")
        self.assertEqual(hooks.push_de_la_branche(projet, None),
                         [f"refs/heads/travail {tete} refs/heads/travail {tete}"])
        # La branche distante à la base de travail : la vérification la juge déjà.
        self.assertEqual(hooks.push_de_la_branche(projet, tete), [])
        git(self.racine, "checkout", "-q", "--detach")
        self.assertEqual(hooks.push_de_la_branche(projet, None), [])

    def test_une_branche_poussee_a_la_base_juge_aussi_les_controles_de_la_ci(self):
        """La revue de L-0073 : la branche distante est la base de travail
        (une fusion en avance rapide, une session qui reprend la branche) ;
        l'étage git de la vérification ne lance pas `tests.code-teste`, que
        le hook avant push juge sur la plage."""
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "travail")
        git(self.racine, "push", "-q", "--no-verify", "origin", "travail:main")
        git(self.racine, "fetch", "-q", "origin")
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n\n\ndef triple(x):\n    return 3 * x\n")
        self.commit("Une fonction sans test")
        code, sortie = self.socle("verify", "--fast")
        self.assertEqual(code, 1, sortie)
        self.assertIn("tests.code-teste", sortie)

    def test_une_entree_que_rien_n_a_poussee_se_retouche(self):
        self.retoucher()
        code, sortie = self.socle("verify", "--fast")
        self.assertEqual(code, 0, sortie)


if __name__ == "__main__":
    unittest.main()
