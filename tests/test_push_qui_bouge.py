"""B-0554 : un commit fait pendant que le hook avant push vérifie partait par
HTTPS à la place du commit jugé, git relisant la branche après le hook. Le
hook relit ce qui part, et refuse si la branche a bougé."""

import contextlib
import io
import shutil
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import config, hooks
from tests import depots_modeles
from tests.test_branche_disparue import NUL, git


class TestPushQuiBouge(unittest.TestCase):
    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-push-qui-bouge-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("X = 1\n")
        depots_modeles.installer(self.racine)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        git(self.racine, "checkout", "-qb", "travail")
        self.commiter("Le travail")

    def commiter(self, message: str = "Pendant la vérification"):
        git(self.racine, "commit", "-q", "--allow-empty", "--no-verify", "-m", message)

    def tete(self, ref: str = "HEAD") -> str:
        return git(self.racine, "rev-parse", ref).strip()

    def pousser(self, locale: str = "refs/heads/travail", pendant=None) -> tuple[int, str]:
        """Le hook avant push sur `locale`, poussée vers `travail` ; `pendant`
        s'exécute au milieu de sa vérification."""
        ligne, plage_poussee = f"{locale} {self.tete(locale)} refs/heads/travail {NUL}\n", hooks.plage_poussee

        def verifier(*args, **options):
            if pendant:
                pendant()
            return plage_poussee(*args, **options)

        with unittest.mock.patch("sys.stdin", io.StringIO(ligne)), \
                unittest.mock.patch.object(hooks, "plage_poussee", verifier), \
                contextlib.redirect_stderr(io.StringIO()) as flux:
            code = hooks.git_pre_push(config.Projet.charger(self.racine))
        return code, flux.getvalue()

    def garde(self) -> str | None:
        return hooks._lire_pousses(self.racine).get("refs/heads/travail")

    def test_une_branche_qui_avance_pendant_la_verification_est_refusee_et_ne_s_inscrit_pas(self):
        # `HEAD`, que git donne tel quel, suit la branche extraite.
        for locale in ("refs/heads/travail", "HEAD"):
            with self.subTest(locale):
                juge = self.tete()
                code, sortie = self.pousser(locale, self.commiter)
                self.assertEqual(code, 1, sortie)
                self.assertIn("a bougé pendant la vérification", sortie)
                self.assertIn(juge[:10], sortie)
                self.assertIn(self.tete()[:10], sortie)
                self.assertIsNone(self.garde())
        # Relancé, le même push juge le commit de plus, et l'inscrit.
        code, sortie = self.pousser()
        self.assertEqual(code, 0, sortie)
        self.assertEqual(self.garde(), self.tete())

    def test_sans_commit_pendant_elle_la_verification_passe_et_inscrit_la_tete(self):
        code, sortie = self.pousser()
        self.assertEqual(code, 0, sortie)
        self.assertNotIn("a bougé", sortie)
        self.assertEqual(self.garde(), self.tete())

    def test_un_commit_nomme_par_son_identifiant_ne_bouge_pas(self):
        juge = self.tete()
        code, sortie = self.pousser(juge, self.commiter)
        self.assertEqual(code, 0, sortie)
        self.assertNotEqual(self.tete(), juge)
        self.assertEqual(self.garde(), juge)

    def test_une_suppression_et_une_reference_disparue_ne_sont_pas_deplacees(self):
        projet, tete = config.Projet.charger(self.racine), self.tete()
        git(self.racine, "tag", "-a", "v1", "-m", "v1")
        lignes = [f"(delete) {NUL} refs/heads/ancienne {tete}", f"refs/heads/disparue {tete} refs/heads/disparue {NUL}",
                  f"refs/tags/v1 {self.tete('refs/tags/v1')} refs/tags/v1 {NUL}", ""]
        self.assertEqual(hooks.references_deplacees(projet, lignes), [])
        git(self.racine, "tag", "-f", "-a", "v1", "-m", "v1 refaite")
        self.assertEqual([r for r, _, _ in hooks.references_deplacees(projet, lignes)], ["refs/tags/v1"])


if __name__ == "__main__":
    unittest.main()
