"""B-0524 : la CI du socle se jouait deux fois à chaque push d'une branche qui
a sa pull request. Le workflow posé ne juge plus au push que la branche par
défaut, par son nom, et les étiquettes ; une pull request est jugée par la
sienne. Un projet à copie publique, dont le seul travail part au push, et un
projet dont rien ne dit la branche par défaut restent jugés à chaque push."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import config, initialization as initialisation, installer as installeur, utils as outils
from tests import depots_modeles
from tests.test_versions_de_python import bloc

A_CHAQUE_PUSH = ["  push:", '    branches-ignore: ["proto/**"]', '    tags: ["**"]']


def au_push_sur(motif: str) -> list[str]:
    return ["  push:", f'    branches: ["{motif}"]', '    tags: ["**"]', "  pull_request:"]


def git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_"))}
    env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)})
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestEnvoisJuges(unittest.TestCase):
    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-envois-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        self.racine.mkdir()
        depots_modeles.initialiser(self.racine)
        (self.racine / "calc.py").write_text("X = 1\n")
        # L'événement de la CI où ces tests tournent nommerait sa branche.
        retire = unittest.mock.patch.dict(os.environ)
        retire.start()
        self.addCleanup(retire.stop)
        os.environ.pop("GITHUB_EVENT_PATH", None)

    def commiter(self):
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "départ", "--no-verify")

    def origine(self, principale: str) -> Path:
        """Une origine dont `principale` est la branche par défaut, `main` y
        restant ; le clone n'a pas `origin/HEAD`, comme en session cloud."""
        self.commiter()
        nue = self.dossier / "origine.git"
        git(self.dossier, "init", "-q", "--bare", "-b", "main", str(nue))
        git(self.racine, "remote", "add", "origin", str(nue))
        git(self.racine, "push", "-q", "origin", "main", f"main:refs/heads/{principale}")
        git(nue, "symbolic-ref", "HEAD", f"refs/heads/{principale}")
        git(self.racine, "fetch", "-q", "origin")
        with contextlib.suppress(subprocess.CalledProcessError):
            git(self.racine, "symbolic-ref", "-d", "refs/remotes/origin/HEAD")
        return nue

    def installer(self, **options) -> str:
        """La sortie de l'installeur, sans son audit."""
        with unittest.mock.patch.object(installeur, "_audit", return_value=(0, [])), \
                contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(sortie):
            code = installeur.installer(self.racine, "python", "@essai", source=depots_modeles.MOTEUR, **options)
        self.assertEqual(code, 0, sortie.getvalue())
        return sortie.getvalue()

    def declencheurs(self) -> list[str]:
        return bloc((self.racine / installeur.CI_DU_SOCLE).read_text(encoding="utf-8"), "on")

    def test_seule_la_branche_par_defaut_que_donne_l_origine_quel_que_soit_son_nom(self):
        self.origine("tronc")
        self.assertEqual(outils.branche_par_defaut(self.racine), "origin/main")
        for lg in ("fr", "en"):
            with self.subTest(langue=lg):
                shutil.rmtree(self.racine / ".socle", ignore_errors=True)
                shutil.rmtree(self.racine / "memory", ignore_errors=True)
                shutil.rmtree(self.racine / ".github", ignore_errors=True)
                self.assertIn("`tronc`", self.installer(langue_memoire=lg))
                self.assertEqual(self.declencheurs(), au_push_sur("tronc"))
        texte = (self.racine / installeur.CI_DU_SOCLE).read_text(encoding="utf-8")
        self.assertEqual(initialisation.declencheurs(texte), {"push", "pull_request"})

    def test_une_branche_par_defaut_renommee_se_suit_a_la_mise_a_jour(self):
        nue = self.origine("tronc")
        self.installer()
        git(nue, "symbolic-ref", "HEAD", "refs/heads/main")
        self.installer()
        self.assertEqual(self.declencheurs(), au_push_sur("main"))

    def test_sans_reponse_de_l_origine_le_nom_en_place_reste(self):
        nue = self.origine("tronc")
        self.installer()
        shutil.rmtree(nue)
        self.assertIsNone(outils.branche_par_defaut_de_l_origine(self.racine))
        self.assertEqual(installeur.branche_des_envois(self.racine), "tronc")
        self.installer()
        self.assertEqual(self.declencheurs(), au_push_sur("tronc"))

    def test_un_nom_a_caractere_de_motif_est_echappe_et_se_relit(self):
        # GitHub lirait `v1+x` en motif : `v1x`, `v11x`, jamais `v1+x`.
        projet = config.Projet.charger(self.racine)
        self.assertEqual(installeur.envois_juges(projet, "v1+x"), '    branches: ["v1\\\\+x"]\n    tags: ["**"]\n')
        for nom in ("v1+x", "!urgent", 'a"b', "évolution/2", "a]b"):
            with self.subTest(nom=nom):
                ci = self.racine / installeur.CI_DU_SOCLE
                ci.parent.mkdir(parents=True, exist_ok=True)
                ci.write_text("on:\n  push:\n" + installeur.envois_juges(projet, nom), encoding="utf-8")
                self.assertEqual(installeur.branche_des_envois(self.racine), nom)

    def test_un_depot_sans_commit_prend_sa_premiere_branche(self):
        git(self.racine, "symbolic-ref", "HEAD", "refs/heads/tronc")
        self.installer()
        self.assertEqual(self.declencheurs(), au_push_sur("tronc"))

    def test_une_branche_par_defaut_inconnue_garde_chaque_push_juge(self):
        # Un nom faux retirerait la CI à la vraie branche par défaut.
        git(self.racine, "symbolic-ref", "HEAD", "refs/heads/travail")
        self.commiter()
        self.assertIsNone(installeur.branche_des_envois(self.racine, demander=True))
        self.assertIn("!! branche par défaut inconnue", self.installer())
        self.assertEqual(self.declencheurs(), [*A_CHAQUE_PUSH, "  pull_request:"])

    def test_une_branche_par_defaut_devinee_ne_s_ecrit_pas(self):
        # Le clone d'une seule branche de travail la prendrait pour elle.
        nue = self.origine("travail")
        git(self.racine, "checkout", "-q", "-b", "travail", "--track", "origin/travail")
        git(self.racine, "branch", "-qD", "main")
        git(self.racine, "update-ref", "-d", "refs/remotes/origin/main")
        shutil.rmtree(nue)
        self.assertTrue(outils.branche_par_defaut_devinee(self.racine))
        self.assertIsNone(installeur.branche_des_envois(self.racine, demander=True))

    def test_un_main_que_l_origine_ne_confirme_pas_ne_s_ecrit_pas(self):
        # `main` existe sans être la branche par défaut, l'origine se tait et
        # ce clone n'a pas `origin/HEAD` : git répond `main` sans savoir.
        nue = self.origine("tronc")
        shutil.rmtree(nue)
        self.assertEqual(outils.branche_par_defaut(self.racine), "origin/main")
        self.assertFalse(outils.branche_par_defaut_devinee(self.racine))
        self.assertIn("!! branche par défaut inconnue", self.installer())
        self.assertEqual(self.declencheurs(), [*A_CHAQUE_PUSH, "  pull_request:"])
        # `origin/HEAD`, que l'origine a donnée à un fetch, suffit.
        git(self.racine, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/tronc")
        self.assertNotIn("inconnue", self.installer())
        self.assertEqual(self.declencheurs(), au_push_sur("tronc"))

    def test_un_projet_a_copie_publique_reste_juge_a_chaque_push(self):
        self.origine("tronc")
        sortie = self.installer(publique=("essai/copie", ["calc.py"]))
        self.assertEqual(self.declencheurs(), A_CHAQUE_PUSH)
        self.assertNotIn("CI du socle lancée par toute pull request", sortie)


if __name__ == "__main__":
    unittest.main()
