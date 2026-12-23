"""T-0368 (B-0513, ADR-0170) : aucun push public ne part tant que le commit
privé que désigne son verrou n'est pas sur le dépôt privé distant. Le push
public passait, la CI échouait, et le conteneur recyclé emportait la
mémoire."""

import argparse
import contextlib
import io
import re
import shutil
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import cli, config, context as contexte, hooks, private as prive
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite
CANONIQUE = "<!-- socle: couche=canonique zone=privee -->\n# Mémoire privée\n"


class TestVerrouPousse(unittest.TestCase):
    """Un dépôt public et sa mémoire privée, chacun avec son origine locale."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-verrou-pousse-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        for nom in ("public", "prive"):
            git(self.dossier, "init", "-q", "--bare", "-b", "main", f"{nom}.git")
        self.racine = self.dossier / "projet"
        git(self.dossier, "clone", "-q", str(self.dossier / "public.git"), str(self.racine))
        git(self.racine, "checkout", "-qB", "main")
        (self.racine / ".socle").mkdir()
        (self.racine / ".socle/policy.toml").write_text('[private]\nmode = "compagnon"\nreview = "aucune"\n')
        (self.racine / ".gitignore").write_text("memory/private/\n")
        self.prive = self.racine / "memory/private"
        git(self.racine, "clone", "-q", str(self.dossier / "prive.git"), str(self.prive))
        git(self.prive, "checkout", "-qB", "main")
        (self.prive / "README.md").write_text("Mémoire privée.\n")
        git(self.prive, "add", "-A")
        git(self.prive, "commit", "-qm", "installation")
        git(self.prive, "push", "-q", "-u", "origin", "main")
        self.lot1 = self.noter("Un.")
        git(self.prive, "push", "-q", "origin", "HEAD:refs/heads/lot-1")
        self.commit("base")
        git(self.racine, "push", "-q", "-u", "origin", "main")
        git(self.racine, "checkout", "-qb", "travail")
        # Seul ce contrôle compte ici ; les autres ont leurs tests.
        contexte.charger_controles()
        self.enterContext(unittest.mock.patch("socle.verification.etapes_rapides"))
        self.enterContext(unittest.mock.patch.dict(contexte.REGISTRE, {}, clear=True))

    def noter(self, texte: str) -> str:
        """Un commit privé de plus, et le verrou qui l'y suit."""
        (self.prive / "canonical.md").write_text(f"{CANONIQUE}\n{texte}\n")
        git(self.prive, "add", "-A")
        git(self.prive, "commit", "-qm", texte)
        prive.ecrire_verrou(self.racine, prive.commit_compagnon(self.racine))
        return prive.commit_compagnon(self.racine)

    def commit(self, message: str) -> str:
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message)
        return git(self.racine, "rev-parse", "HEAD").strip()

    def prive_(self, action: str) -> tuple[int, str]:
        with contextlib.redirect_stdout(io.StringIO()) as flux, contextlib.redirect_stderr(flux):
            return cli.cmd_prive(argparse.Namespace(root=str(self.racine), action=action)), flux.getvalue()

    def pousser(self, reference: str = "refs/heads/travail") -> tuple[int, str]:
        """Le hook avant push, puis le push quand il le laisse partir."""
        tete, flux = git(self.racine, "rev-parse", "HEAD").strip(), io.StringIO()
        distant = git(self.racine, "ls-remote", "origin", reference).split()
        ligne = f"refs/heads/travail {tete} {reference} {distant[0] if distant else '0' * 40}\n"
        with unittest.mock.patch("sys.stdin", io.StringIO(ligne)), contextlib.redirect_stderr(flux):
            code = hooks.git_pre_push(config.Projet.charger(self.racine))
        if code == 0:
            git(self.racine, "push", "-q", "origin", f"HEAD:{reference}")
        return code, flux.getvalue()

    def test_refuse_tant_que_le_commit_prive_manque_puis_passe(self):
        sha = self.noter("Deux.")
        self.commit("la mémoire avancée")
        code, sortie = self.pousser()
        self.assertEqual(code, 1, sortie)
        self.assertIn(f"le commit {sha[:10]} de la mémoire privée, que désigne .socle/private.lock, n'est pas sur le "
                      "dépôt privé distant :", sortie)
        self.assertNotIn("injoignable", sortie)
        # La commande que donne le refus, telle quelle ; le hook de l'agent la
        # laisse passer.
        commande = re.search(r"Le pousser d'abord : `(.+?)`", sortie)[1]
        self.assertEqual(commande, f"git -C memory/private push origin {sha[:12]}:refs/heads/travail")
        self.assertIsNone(hooks.refus_bash(config.Projet.charger(self.racine), commande))
        git(self.racine, *commande.split()[1:])
        self.assertEqual(self.pousser()[0], 0)
        # Un second commit public, sous le même verrou, n'a rien à redire.
        (self.racine / "a.txt").write_text("a\n")
        self.commit("un commit de plus")
        self.assertEqual(self.pousser(), (0, ""))

    def test_une_branche_deja_poussee_avec_un_verrou_perdu_en_repart(self):
        """D-0356 : la branche porte déjà le verrou, poussé avant ce
        contrôle ; le clone privé qui avait son commit a disparu."""
        perdu = self.noter("Deux.")
        self.commit("la mémoire avancée")
        git(self.racine, "push", "-q", "-u", "origin", "travail")
        shutil.rmtree(self.prive)
        git(self.racine, "clone", "-q", str(self.dossier / "prive.git"), str(self.prive))
        # La branche principale du dépôt privé est restée à son installation :
        # les lots se poussent sur des branches du nom des publiques.
        self.assertFalse((self.prive / "canonical.md").exists())
        (self.racine / "a.txt").write_text("a\n")
        self.commit("un commit de plus")
        code, sortie = self.pousser()
        self.assertEqual(code, 1, sortie)
        self.assertIn(f"le commit {perdu[:10]} de la mémoire privée", sortie)
        self.assertIn("n'est ni dans ce clone du dépôt privé ni sur son dépôt distant :", sortie)
        # Reculer le verrou à cette branche principale effacerait la mémoire
        # du lot d'avant (revue de L-0114) : refusé.
        self.assertEqual(self.prive_("lock")[0], 1)
        # L'issue que donne le refus.
        code, sortie = self.prive_("extract")
        self.assertEqual(code, 0, sortie)
        self.assertIn(f"au dernier verrou que son dépôt a, {self.lot1[:10]}", sortie)
        self.assertIn("Un.", (self.prive / "canonical.md").read_text())
        self.assertEqual(self.prive_("lock")[0], 0)
        self.assertEqual(prive.lire_verrou(self.racine), self.lot1)
        self.commit("le verrou remis")
        self.assertEqual(self.pousser(), (0, ""))

    def test_un_commit_pousse_d_un_autre_clone_se_relit(self):
        """Ce que ce clone ne sait pas encore, il le demande avant de
        refuser."""
        self.noter("Deux.")
        self.commit("la mémoire avancée")
        # Le même commit, poussé sans que ce clone le sache.
        git(self.dossier / "prive.git", "fetch", "-q", str(self.prive), "main:ailleurs")
        self.assertFalse(prive.sur_un_distant(self.prive, prive.commit_compagnon(self.racine)))
        self.assertEqual(self.pousser(), (0, ""))
        self.assertTrue(prive.sur_un_distant(self.prive, prive.commit_compagnon(self.racine)))

    def test_un_clone_qui_ne_suit_qu_une_branche_voit_son_push(self):
        """Un clone à une seule branche ne suit pas celle qu'il pousse : le
        refus se répétait sans fin."""
        shutil.rmtree(self.prive)
        git(self.racine, "clone", "-q", "--single-branch", "-b", "lot-1", str(self.dossier / "prive.git"), str(self.prive))
        sha = self.noter("Deux.")
        self.commit("la mémoire avancée")
        self.assertEqual(self.pousser()[0], 1)
        git(self.racine, *prive.commande_de_push(self.racine, sha, "travail").split()[1:])
        self.assertEqual(self.pousser(), (0, ""))

    def test_injoignable_le_refus_le_dit(self):
        self.noter("Deux.")
        self.commit("la mémoire avancée")
        shutil.move(self.dossier / "prive.git", self.dossier / "ailleurs.git")
        code, sortie = self.pousser()
        self.assertEqual(code, 1, sortie)
        self.assertIn("(le dépôt distant, injoignable d'ici, n'a pas pu être relu)", sortie)
        self.assertFalse(prive.relire_les_distants(self.prive))
        shutil.move(self.dossier / "ailleurs.git", self.dossier / "prive.git")
        self.assertTrue(prive.relire_les_distants(self.prive))

    def test_un_depot_prive_injoignable_n_a_rien_perdu(self):
        """Seconde passe de L-0114 : une autre session a avancé le verrou, et
        le dépôt privé ne répond pas ; `extract` le disait perdu, et `lock`
        le reculait sans un mot."""
        git(self.racine, "clone", "-q", str(self.dossier / "prive.git"), "autre")
        autre = self.racine / "autre"
        git(autre, "checkout", "-q", "lot-1")
        (autre / "canonical.md").write_text(f"{CANONIQUE}\nDeux.\n")
        git(autre, "commit", "-qam", "Deux.")
        git(autre, "push", "-q", "origin", "HEAD:refs/heads/lot-2")
        deux = git(autre, "rev-parse", "HEAD").strip()
        prive.ecrire_verrou(self.racine, deux)
        shutil.move(self.dossier / "prive.git", self.dossier / "ailleurs.git")
        for action in ("extract", "lock"):
            code, sortie = self.prive_(action)
            self.assertEqual(code, 1)
            self.assertEqual(sortie.strip(), prive.verrou_injoignable(self.racine))
            self.assertIn("rien ne dit qu'il est perdu", sortie)
        self.assertEqual((prive.lire_verrou(self.racine), prive.commit_compagnon(self.racine)), (deux, self.lot1))
        shutil.move(self.dossier / "ailleurs.git", self.dossier / "prive.git")
        self.assertIsNone(prive.verrou_injoignable(self.racine))
        self.assertEqual(self.prive_("lock")[0], 1)
        self.assertEqual(self.prive_("extract")[0], 0)
        self.assertEqual(prive.commit_compagnon(self.racine), deux)

    def test_sans_le_clone_ou_sans_distant_le_push_part_et_le_dit(self):
        """Ce qui ne se vérifie pas ne se refuse pas, et ne se tait pas."""
        git(self.prive, "remote", "remove", "origin")
        self.noter("Deux.")
        self.commit("la mémoire avancée")
        code, sortie = self.pousser()
        self.assertEqual(code, 0, sortie)
        self.assertIn("son dépôt n'a pas de dépôt distant ; rien ne vérifie que le commit privé", sortie)
        shutil.rmtree(self.prive)
        (self.racine / "a.txt").write_text("a\n")
        self.commit("un commit de plus")
        code, sortie = self.pousser()
        self.assertEqual(code, 0, sortie)
        self.assertIn("son dépôt n'est pas cloné ici ; rien ne vérifie que le commit privé", sortie)

    def test_seul_un_push_qui_envoie_un_verrou_est_juge(self):
        projet = config.Projet.charger(self.racine)
        self.noter("Deux.")
        tete = self.commit("la mémoire avancée")
        zeros = "0" * 40
        self.assertEqual(prive.verrou_non_pousse(projet, [f"(delete) {zeros} refs/heads/vieille {tete}"]), (None, None))
        self.assertEqual(prive.verrou_non_pousse(projet, ["illisible"]), (None, None))
        self.assertEqual(prive.verrou_non_pousse(projet, [f"refs/tags/v1 {tete} refs/tags/v1 {zeros}"]), (None, None))
        self.assertIn(":refs/heads/x`", prive.verrou_non_pousse(projet, [f"refs/heads/x {tete} refs/heads/x {zeros}"])[0])
        (self.racine / ".socle/policy.toml").write_text("")
        self.assertEqual(prive.verrou_non_pousse(config.Projet.charger(self.racine),
                                                 [f"refs/heads/x {tete} refs/heads/x {zeros}"]), (None, None))

    def test_l_etat_dit_d_avancer_la_branche_principale_du_prive(self):
        """T-0370 (D-0358) : une fois la branche publique fusionnée, la branche
        principale du dépôt privé la suit, par la commande que l'état donne."""
        projet = config.Projet.charger(self.racine)
        git(self.prive, "push", "-q", "origin", "HEAD:refs/heads/main")
        self.assertIsNone(prive.principale_a_avancer(self.racine))
        sha = self.noter("Deux.")
        self.commit("la mémoire avancée")
        git(self.prive, "push", "-q", "origin", "HEAD:refs/heads/travail")
        # Pas encore fusionnée : rien à avancer.
        self.assertIsNone(prive.principale_a_avancer(self.racine))
        git(self.racine, "push", "-q", "origin", "HEAD:refs/heads/main")
        commande = f"git -C memory/private push origin {sha[:12]}:refs/heads/main"
        self.assertEqual(prive.principale_a_avancer(self.racine), commande)
        self.assertIn(f"l'avancer : `{commande}`", prive.ligne_etat(projet))
        self.assertIsNone(hooks.refus_bash(projet, commande))
        git(self.racine, *commande.split()[1:])
        self.assertNotIn("l'avancer", prive.ligne_etat(projet))
        # Divergée, elle ne s'avance pas sans la forcer.
        ailleurs = self.dossier / "ailleurs"
        git(self.dossier, "clone", "-q", str(self.dossier / "prive.git"), str(ailleurs))
        git(ailleurs, "reset", "-q", "--hard", "HEAD^")
        git(ailleurs, "commit", "-q", "--allow-empty", "-m", "divergé")
        git(ailleurs, "push", "-q", "--force", "origin", "HEAD:refs/heads/main")
        git(self.prive, "fetch", "-q", "origin")
        self.assertIsNone(prive.principale_a_avancer(self.racine))

    def test_avancer_le_verrou_dit_quoi_pousser(self):
        def verrouiller() -> str:
            with contextlib.redirect_stdout(io.StringIO()) as flux:
                self.assertEqual(cli.cmd_prive(argparse.Namespace(root=str(self.racine), action="lock")), 0)
            return flux.getvalue()

        self.assertNotIn("à pousser", verrouiller())
        sha = self.noter("Deux.")
        self.assertEqual(prive.commande_de_push(self.racine, sha, "travail"),
                         f"git -C memory/private push origin {sha[:12]}:refs/heads/travail")
        self.assertIn(f"à pousser avant le dépôt public : `git -C memory/private push origin {sha[:12]}:refs/heads/travail`",
                      verrouiller())


if __name__ == "__main__":
    unittest.main()
