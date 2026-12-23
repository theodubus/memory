"""B-0452 (T-0301) : dans une session cloud, `memoire.references` refusait
un commit que seule une étiquette `cite/*` de l'origine garde (B-0116) :
le clone, superficiel puis complété, ne suit que les étiquettes des
commits de ses branches, et le contrôle ne récupérait que les têtes de
pull requests. Il récupère maintenant aussi ces étiquettes."""

import shutil
import tempfile
import unittest
from pathlib import Path

from socle import config, context as contexte, checks_memory as controles_memoire, utils as outils
from tests.projet_d_essai import git


class TestUnCommitGardeParUneEtiquetteCite(unittest.TestCase):
    def test_un_clone_sans_les_etiquettes_retrouve_le_commit_qu_une_etiquette_cite_garde(self):
        dossier = Path(tempfile.mkdtemp(prefix="socle-cite-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        origine, depot, clone = dossier / "origine.git", dossier / "depot", dossier / "clone"
        git(dossier, "init", "-q", "--bare", str(origine))
        depot.mkdir()
        git(depot, "init", "-q", "-b", "main")
        (depot / "a.txt").write_text("a\n")
        git(depot, "add", "-A")
        git(depot, "commit", "-qm", "départ", "--no-verify")
        git(depot, "remote", "add", "origin", str(origine))
        git(depot, "push", "-q", "--no-verify", "origin", "main")
        shas = []
        for nom in ("garde", "perdu"):
            git(depot, "checkout", "-q", "-b", nom)
            (depot / f"{nom}.txt").write_text(f"{nom}\n")
            git(depot, "add", "-A")
            git(depot, "commit", "-qm", nom, "--no-verify")
            shas.append(git(depot, "rev-parse", "HEAD").strip())
            git(depot, "checkout", "-q", "main")
        garde, perdu = shas
        # Seule une étiquette `cite/*` le garde sur l'origine, comme la pose
        # `etiqueter` ; l'autre commit n'y est pas poussé.
        git(depot, "tag", f"cite/{garde[:7]}", garde)
        git(depot, "push", "-q", "--no-verify", "origin", f"cite/{garde[:7]}")
        # Le clone d'une session cloud : sans les étiquettes de l'origine.
        git(dossier, "clone", "-q", "--no-local", "--no-tags", str(origine), str(clone))
        self.assertFalse(outils.objet_existe(clone, garde))
        ctx = contexte.Contexte(config.Projet.charger(clone), etage="ci")
        self.assertIsNone(controles_memoire.verifier_ref(ctx, "commit", garde[:7]))
        self.assertTrue(outils.objet_existe(clone, garde))
        # Un commit que rien ne garde sur l'origine reste refusé.
        self.assertIn("n'existe pas dans ce dépôt", controles_memoire.verifier_ref(ctx, "commit", perdu[:7]))

    def test_une_etiquette_cite_locale_pas_encore_poussee_survit_au_prune(self):
        """La revue de L-0085 : sous `fetch.prune`, un réglage courant, le
        fetch des étiquettes `cite/*` supprimait celle que l'origine n'a pas
        encore, une étiquette d'`etiqueter` dont le push a échoué ; sans
        reflog, son commit, qu'aucune branche n'atteint, se perdait."""
        dossier = Path(tempfile.mkdtemp(prefix="socle-cite-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        origine, clone = dossier / "origine.git", dossier / "clone"
        git(dossier, "init", "-q", "--bare", str(origine))
        git(dossier, "clone", "-q", "--no-local", str(origine), str(clone))
        git(clone, "commit", "-q", "--allow-empty", "-m", "départ", "--no-verify")
        git(clone, "push", "-q", "--no-verify", "origin", "HEAD:refs/heads/travail")
        git(clone, "config", "fetch.prune", "true")
        git(clone, "tag", "cite/locale", "HEAD")
        outils.recuperer_pull_requests(clone)
        self.assertIn("cite/locale", git(clone, "tag", "-l", "cite/*").split())


if __name__ == "__main__":
    unittest.main()
