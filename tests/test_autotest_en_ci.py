"""B-0508 (D-0354) : dans un projet, `socle ci` ne joue l'auto-test que si le
moteur, son verrou ou le workflow du socle a changé depuis la base, ou sur la
branche par défaut ; et le workflow annule les exécutions qu'un push plus
récent rend inutiles, jamais sur la branche par défaut."""

import argparse
import contextlib
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from socle import cli, config, context as contexte, installer as installeur, selftest as autotest, verification
from socle.report import Rapport
from socle.templates import gabarit
from tests import depots_modeles
from tests.test_versions_de_python import VERSIONS, bloc

NON_JOUE = "auto-test du socle non joué"


def git(cwd, *args) -> str:
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestAutotestEnCI(unittest.TestCase):
    """Un projet équipé, une branche de travail partie de `main`."""

    @classmethod
    def setUpClass(cls):
        cls.modele = Path(tempfile.mkdtemp(prefix="socle-autotest-ci-modele-"))
        cls.addClassCleanup(shutil.rmtree, cls.modele, ignore_errors=True)
        depots_modeles.initialiser(cls.modele)
        (cls.modele / "calc.py").write_text("def double(x):\n    return 2 * x\n", encoding="utf-8")
        depots_modeles.installer(cls.modele)
        git(cls.modele, "add", "-A")
        git(cls.modele, "commit", "-qm", "base", "--no-verify")
        git(cls.modele, "checkout", "-q", "-b", "travail")

    def setUp(self):
        dossier = Path(tempfile.mkdtemp(prefix="socle-autotest-ci-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        self.racine = dossier / "projet"
        shutil.copytree(self.modele, self.racine, symlinks=True)
        self.base = git(self.racine, "rev-parse", "main").strip()
        # La CI de ce dépôt pose les siennes : elles désigneraient sa branche,
        # et diraient que l'auto-test suit la suite de tests.
        sans = {k: v for k, v in os.environ.items() if not k.startswith("GITHUB_") and k != autotest.ENSUITE}
        env = mock.patch.dict(os.environ, sans, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def en_ci(self, ref: str, defaut: str | None = "main"):
        """L'environnement que GitHub donne à une exécution sur `ref`."""
        os.environ["GITHUB_REF"] = ref
        if defaut:
            evenement = self.racine.parent / "evenement.json"
            evenement.write_text(json.dumps({"repository": {"default_branch": defaut}}), encoding="utf-8")
            os.environ["GITHUB_EVENT_PATH"] = str(evenement)

    def changer(self, chemin: str, commiter: bool = True):
        fichier = self.racine / chemin
        fichier.write_text(fichier.read_text(encoding="utf-8") + "\n# changé\n", encoding="utf-8")
        if commiter:
            git(self.racine, "add", "-A")
            git(self.racine, "commit", "-qm", chemin, "--no-verify")

    def a_jouer(self, base: str | None = "la base") -> bool:
        return cli.autotest_a_jouer(config.Projet.charger(self.racine), self.base if base == "la base" else base)

    def ci(self, sans_autotest: bool = False) -> tuple[int, str, list[str | None]]:
        """`socle ci` sans ses étapes, ses contrôles ni l'auto-test, notés
        dans l'ordre : ce que la suite de tests sait de l'auto-test, puis
        `joué` s'il l'est."""
        vus: list[str | None] = []

        def autotest_joue(*a, **k):
            vus.append("joué")
            return Rapport()

        with mock.patch.object(cli, "_projet", return_value=config.Projet.charger(self.racine)), \
                mock.patch.object(verification, "executer_etapes",
                                  lambda *a, **k: vus.append(os.environ.get(autotest.ENSUITE))), \
                mock.patch.object(contexte, "executer", return_value=Rapport()), \
                mock.patch.object(autotest, "executer", autotest_joue), \
                contextlib.redirect_stdout(io.StringIO()) as sortie:
            code = cli.cmd_ci(argparse.Namespace(base=self.base, no_selftest=sans_autotest))
        return code, sortie.getvalue(), vus

    def test_un_push_qui_ne_touche_pas_au_moteur_ne_le_joue_pas_et_le_dit(self):
        self.en_ci("refs/heads/travail")
        self.changer("calc.py")
        self.changer("AGENTS.md")
        code, sortie, vus = self.ci()
        self.assertEqual(code, 0)
        # Rien ne suit : une suite de tests qui le contient le joue elle-même.
        self.assertEqual(vus, [None])
        self.assertEqual(sortie.count(NON_JOUE), 1, sortie)
        self.assertIn("`socle selftest`", sortie)

    def test_un_moteur_change_le_joue(self):
        self.en_ci("refs/heads/travail")
        self.changer(".socle/engine/socle/utils.py")
        code, sortie, vus = self.ci()
        self.assertEqual((code, vus), (0, ["1", "joué"]))
        self.assertNotIn(NON_JOUE, sortie)

    def test_l_option_qui_l_ecarte_ne_dit_pas_qu_il_est_inutile(self):
        self.changer(".socle/engine/socle/utils.py")
        _, sortie, vus = self.ci(sans_autotest=True)
        self.assertEqual(vus, [None])
        self.assertNotIn(NON_JOUE, sortie)

    def test_le_moteur_le_verrou_et_le_workflow_le_font_jouer(self):
        for ref in ("refs/heads/travail", "refs/pull/7/merge"):
            for chemin in (".socle/engine/socle/utils.py", ".socle/engine.lock", installeur.CI_DU_SOCLE):
                with self.subTest(ref=ref, chemin=chemin):
                    self.en_ci(ref)
                    self.assertFalse(self.a_jouer())
                    self.changer(chemin)
                    self.assertTrue(self.a_jouer())
                    git(self.racine, "reset", "-q", "--hard", self.base)

    def test_un_moteur_change_sans_etre_commite_le_fait_jouer(self):
        self.changer(".socle/engine/socle/utils.py", commiter=False)
        self.assertTrue(self.a_jouer())

    def test_un_fichier_du_moteur_retire_le_fait_jouer(self):
        git(self.racine, "rm", "-q", ".socle/engine/socle/HELP.md")
        git(self.racine, "commit", "-qm", "retiré", "--no-verify")
        self.assertTrue(self.a_jouer())

    def test_la_branche_par_defaut_et_une_etiquette_le_jouent(self):
        self.en_ci("refs/heads/main")
        self.assertTrue(self.a_jouer())
        self.en_ci("refs/tags/v1")
        self.assertTrue(self.a_jouer())
        # La branche par défaut est celle que GitHub donne, même dans un
        # projet qui a aussi une branche `main`.
        self.en_ci("refs/heads/develop", defaut="develop")
        self.assertTrue(self.a_jouer())
        self.en_ci("refs/heads/main", defaut="develop")
        self.assertFalse(self.a_jouer())

    def test_sans_evenement_lisible_la_branche_par_defaut_est_celle_de_git(self):
        self.en_ci("refs/heads/main", defaut=None)
        self.assertTrue(self.a_jouer())
        self.en_ci("refs/heads/travail", defaut=None)
        self.assertFalse(self.a_jouer())
        illisible = self.racine.parent / "illisible.json"
        for contenu in ("pas du JSON", "[]", '{"repository": null}'):
            with self.subTest(contenu=contenu):
                illisible.write_text(contenu, encoding="utf-8")
                os.environ["GITHUB_EVENT_PATH"] = str(illisible)
                self.assertFalse(self.a_jouer())

    def test_hors_de_github_la_branche_est_celle_du_clone(self):
        self.assertFalse(self.a_jouer())
        git(self.racine, "checkout", "-q", "main")
        self.assertTrue(self.a_jouer())
        # Hors de toute branche, rien ne dit où elle tourne.
        git(self.racine, "checkout", "-q", "travail")
        git(self.racine, "checkout", "-q", "--detach")
        self.assertTrue(self.a_jouer())

    def test_sans_base_ou_en_mode_amont_il_se_joue(self):
        self.en_ci("refs/heads/travail")
        self.assertTrue(self.a_jouer(base=None))
        projet = config.Projet.charger(self.racine)
        projet.lock = {**projet.lock, "mode": config.MODE_AMONT}
        self.assertTrue(cli.autotest_a_jouer(projet, self.base))


class TestExecutionsDepassees(unittest.TestCase):
    """Un push plus récent annule les exécutions du précédent."""

    def test_un_groupe_par_workflow_et_par_reference_et_par_commit_sur_la_branche_par_defaut(self):
        textes = {"socle.yml": gabarit("socle.yml", "fr"), "socle.en.yml": gabarit("socle.en.yml", "en"),
                  "python-versions.yml": VERSIONS.read_text(encoding="utf-8")}
        for nom, texte in textes.items():
            with self.subTest(workflow=nom):
                # Deux workflows partageraient un groupe sans le nom du leur.
                # Sur la branche par défaut, une exécution en attente serait
                # annulée par la suivante, même sans annuler celle qui tourne.
                self.assertEqual(bloc(texte, "concurrency"), [
                    "  group: ${{ github.workflow }}-${{ github.ref == format('refs/heads/{0}', "
                    "github.event.repository.default_branch) && github.sha || github.ref }}",
                    "  cancel-in-progress: true"])

    def test_la_ci_posee_dans_un_projet_le_porte(self):
        with tempfile.TemporaryDirectory(prefix="socle-autotest-ci-") as dossier:
            racine = Path(dossier)
            depots_modeles.initialiser(racine)
            depots_modeles.installer(racine)
            posee = (racine / installeur.CI_DU_SOCLE).read_text(encoding="utf-8")
        self.assertEqual(bloc(posee, "concurrency"), bloc(VERSIONS.read_text(encoding="utf-8"), "concurrency"))


if __name__ == "__main__":
    unittest.main()
