"""B-0483 : un fichier protégé que l'humain a commité lui-même, sur une branche
à lui, depuis l'éditeur web de GitHub. Chez chess, `socle new request
--protected`, qui ne voit que les changements non commités, ne le listait
pas : la ligne d'empreinte s'est écrite à la main, et une quinzaine d'appels
ont passé à le faire approuver."""

import contextlib
import io
import os
import shutil
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import checks_ratchet, cli, config, context as contexte, hooks, installer as installeur
from socle.report import Rapport
from tests import depots_modeles
from tests.test_approbation import MOTEUR, git

WORKFLOW = ".github/workflows/socle.yml"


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


if __name__ == "__main__":
    unittest.main()
