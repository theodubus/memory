"""T-0369 (B-0513, ADR-0171) : une session neuve retrouve le dépôt privé de
la mémoire, dont elle ne reçoit que le verrou, ou dit la commande qui le
rend."""

import argparse
import contextlib
import io
import os
import shutil
import tempfile
import time
import types
import unittest
import unittest.mock
from datetime import datetime, timezone
from pathlib import Path

from socle import (cli, config, context as contexte, handoff as passation, hooks, human as humain, memory as memoire,
                   private as prive, private_setup as prive_installation, state as etat)
from socle.report import Rapport
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite
FAIT = f"## {P}F-0001 — Un fait privé\n\n> statut : supposé · source : fichier:memory/active.md\n"
CANONIQUE = "<!-- socle: couche=canonique zone=privee -->\n# Mémoire privée\n\n" + FAIT


class TestRecuperer(unittest.TestCase):
    """Un clone neuf du dépôt public, sans le dépôt privé."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-recuperer-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.origine = self.dossier / "prive-origine"
        self.origine.mkdir()
        git(self.origine, "init", "-q", "-b", "main")
        (self.origine / "canonical.md").write_text(CANONIQUE)
        self.verrou = self.commit(self.origine)
        # Le dépôt privé a avancé depuis : c'est le verrou qui compte.
        (self.origine / "canonical.md").write_text(CANONIQUE + "\nDeux.\n")
        self.apres = self.commit(self.origine)
        self.racine = self.dossier / "projet"
        (self.racine / ".socle").mkdir(parents=True)
        (self.racine / "memory").mkdir()
        (self.racine / "memory/canonical.md").write_text("<!-- socle: couche=canonique zone=publique -->\n# Mémoire\n")
        (self.racine / ".gitignore").write_text("memory/private/\n")
        git(self.racine, "init", "-q", "-b", "travail")
        self.politique()
        prive.ecrire_verrou(self.racine, self.verrou)
        self.commit(self.racine)
        env = {k: v for k, v in os.environ.items()
               if k not in ("SOCLE_PRIVE_DEPOT", "SOCLE_PRIVE_CLE", "CI", hooks.SESSION_CLOUD)}
        self.enterContext(unittest.mock.patch.dict(os.environ, env, clear=True))

    def commit(self, depot: Path) -> str:
        git(depot, "add", "-A")
        git(depot, "commit", "-qm", "essai")
        return git(depot, "rev-parse", "HEAD").strip()

    def politique(self, repo: object = None):
        (self.racine / ".socle/policy.toml").write_text(
            '[private]\nmode = "compagnon"\n' + (f'repo = "{repo}"\n' if repo else ""))

    def projet(self) -> config.Projet:
        return config.Projet.charger(self.racine)

    def demarrer(self) -> str:
        with contextlib.redirect_stdout(io.StringIO()) as flux:
            hooks.session_start(self.projet(), {"session_id": "essai", "source": "startup"})
        return flux.getvalue()

    def recover(self) -> tuple[int, str]:
        with contextlib.redirect_stdout(io.StringIO()) as flux:
            code = cli.cmd_prive(argparse.Namespace(root=str(self.racine), action="recover"))
        return code, flux.getvalue()

    def test_le_demarrage_le_clone_au_verrou(self):
        self.politique(self.origine)
        sortie = self.demarrer()
        self.assertIn(f"mémoire privée : récupérée au verrou {self.verrou[:10]}", sortie)
        self.assertIn(f"mémoire privée : disponible, au commit {self.verrou[:10]}", sortie)
        self.assertNotIn(str(self.origine), sortie)
        self.assertEqual(prive.commit_compagnon(self.racine), self.verrou)
        self.assertEqual(prive.compagnon_modifie(self.racine), [])
        # L'agent y commite sur une branche du nom de la sienne.
        self.assertEqual(git(self.racine / "memory/private", "branch", "--show-current").strip(), "travail")
        self.assertIn(f"{P}F-0001", memoire.Memoire.charger(self.racine).definitions())
        # Le démarrage suivant n'y touche plus.
        self.assertEqual(prive.recuperer_au_demarrage(self.projet()), [])

    def test_l_adresse_de_la_politique_l_emporte_sur_celle_de_l_environnement(self):
        """Un environnement de sessions sert souvent plusieurs projets ; la
        politique est celle du projet."""
        self.politique(self.dossier / "absent")
        with unittest.mock.patch.dict(os.environ, {"SOCLE_PRIVE_DEPOT": str(self.origine)}):
            self.assertEqual(prive.adresse_connue(self.projet()), str(self.dossier / "absent"))
            self.politique()
            self.assertEqual(prive.adresse_connue(self.projet()), str(self.origine))
            self.assertEqual(self.recover(), (0, f"mémoire privée : récupérée au verrou {self.verrou[:10]}\n"))
            self.assertIn("disponible, au commit", self.recover()[1])

    def test_injoignable_l_etat_dit_la_commande(self):
        self.politique(self.dossier / "absent")
        sortie = self.demarrer()
        self.assertIn("!! mémoire privée : son dépôt ne s'est pas laissé cloner", sortie)
        self.assertIn("INDISPONIBLE", sortie)
        self.assertIn("la récupérer : `python3 .socle/socle private recover`", sortie)
        self.assertNotIn(str(self.dossier / "absent"), sortie)
        self.assertEqual(self.recover()[0], 1)
        # Rien ne reste d'un clone manqué.
        self.assertFalse((self.racine / "memory/private").exists())
        self.assertEqual(list(config.chemin_trace(self.racine).parent.glob("prive-*")), [])

    def test_rien_ne_dit_plus_d_attacher_le_depot_prive_a_une_session_cloud(self):
        """T-0378 : à plusieurs dépôts, une session cloud ne charge plus les
        hooks du projet (J-2026-12-23-X)."""
        self.politique(self.dossier / "absent")
        refus = "à plusieurs dépôts ne charge plus les hooks du projet"
        self.assertIn(refus, prive.comment_recuperer(self.projet()))
        self.assertIn(refus, prive.cloner_au_verrou(self.projet())[1])
        self.assertIn("Pas en session cloud", " ".join(prive_installation._adresse_des_sessions("git@exemple:p.git")))
        moteur = Path(config.__file__).parent
        skill = moteur / "templates/skills/socle-private-memory"
        for fichier, faux, vrai in (
                (moteur / "HELP.md", "attachez ce dépôt", "pas en session cloud"),
                (moteur / "HELP.en.md", "attach that repository to each", "not in a cloud session"),
                (skill / "SKILL.md", "l'attacher d'abord", "ne pas l'attacher à la session"),
                (skill / "SKILL.en.md", "attach it to the session first", "do not attach it to the session")):
            with self.subTest(fichier.name):
                texte = " ".join(fichier.read_text(encoding="utf-8").split())
                self.assertNotIn(faux, texte)
                self.assertIn(vrai, texte)

    def test_sans_adresse_c_est_a_l_humain_de_la_donner(self):
        sortie = self.demarrer()
        self.assertIn("son adresse n'est écrite nulle part : `git clone <adresse> memory/private`", sortie)
        actions = [e.quoi for e in humain.a_faire(self.projet())]
        self.assertEqual(len(actions), 1, actions)
        self.assertIn("donner l'adresse du dépôt privé de la mémoire", actions[0])
        self.assertIn("SOCLE_PRIVE_DEPOT", actions[0])
        self.assertEqual(prive.recuperer_au_demarrage(self.projet()), [])
        code, sortie = self.recover()
        self.assertEqual(code, 0)
        self.assertIn("indisponible ici", sortie)
        self.assertIn("puis `python3 .socle/socle private extract`", sortie)
        self.politique(self.origine)
        self.assertEqual(humain.a_faire(self.projet()), [])

    def test_en_ci_sans_cle_rien_ne_se_clone(self):
        """Une pull request d'un fork : la politique dit l'adresse, pas
        l'accès."""
        self.politique(self.origine)
        with unittest.mock.patch.dict(os.environ, {"CI": "true"}):
            self.assertEqual(self.recover(), (0, "mémoire privée : indisponible ici, sans clé de déploiement (pull "
                                                 "request d'un fork ?)\n"))
        self.assertIsNone(prive.depot_compagnon(self.racine))

    def test_un_verrou_perdu_rend_le_dernier_que_le_depot_a(self):
        """Jamais sa branche par défaut, que les lots n'avancent pas (revue de
        L-0114)."""
        self.politique(self.origine)
        prive.ecrire_verrou(self.racine, "0" * 39 + "1")
        self.commit(self.racine)
        reussi, ligne = prive.cloner_au_verrou(self.projet())
        self.assertFalse(reussi)
        self.assertIn(f"récupérée au dernier verrou que son dépôt a, {self.verrou[:10]} ; le commit 0000000000", ligne)
        self.assertEqual(prive.commit_compagnon(self.racine), self.verrou)
        self.assertEqual(prive.compagnon_modifie(self.racine), [])
        depot = self.racine / "memory/private"
        self.assertEqual(prive.dernier_verrou_connu(self.racine, depot), self.verrou)
        self.assertEqual(prive.dernier_verrou_connu(self.racine, depot, "HEAD~1"), self.verrou)
        shutil.rmtree(depot)
        prive.ecrire_verrou(self.racine, "--upload-pack=x")
        self.assertEqual(prive.cloner_au_verrou(self.projet()), (False, "mémoire privée : pas de verrou "
                                                                        "(.socle/private.lock)"))

    def test_le_depot_d_un_autre_projet_n_est_pas_garde(self):
        autre = self.dossier / "autre"
        autre.mkdir()
        git(autre, "init", "-q", "-b", "main")
        (autre / "canonical.md").write_text(CANONIQUE.replace("Un fait privé", "Le secret d'un autre"))
        self.commit(autre)
        self.politique(autre)
        sortie = self.demarrer()
        self.assertIn("n'a aucun commit que le verrou ait jamais désigné", sortie)
        self.assertNotIn("Le secret d'un autre", sortie)
        self.assertFalse((self.racine / "memory/private").exists())

    def test_un_dossier_qui_n_est_pas_un_clone_reste(self):
        self.politique(self.origine)
        (self.racine / "memory/private").mkdir()
        (self.racine / "memory/private/notes.md").write_text("à moi\n")
        reussi, ligne = prive.cloner_au_verrou(self.projet())
        self.assertFalse(reussi)
        self.assertIn("n'est pas vide, et n'est pas un clone", ligne)
        self.assertEqual((self.racine / "memory/private/notes.md").read_text(), "à moi\n")
        shutil.rmtree(self.racine / "memory/private")
        (self.racine / "memory/private").write_text("un fichier\n")
        self.assertEqual(prive.cloner_au_verrou(self.projet()), (False, ligne))

    def test_un_clone_qui_pend_est_coupe(self):
        faux = self.dossier / "bin"
        faux.mkdir()
        (faux / "git").write_text(f'#!/bin/sh\ncase "$*" in *clone*) exec sleep 30 ;; esac\nexec {shutil.which("git")} "$@"\n')
        (faux / "git").chmod(0o755)
        self.politique(self.origine)
        depart = time.monotonic()
        with unittest.mock.patch.dict(os.environ, {"PATH": f"{faux}{os.pathsep}{os.environ['PATH']}"}):
            reussi, _ = prive.cloner_au_verrou(self.projet(), delai=1)
        self.assertFalse(reussi)
        self.assertLess(time.monotonic() - depart, 15)
        self.assertFalse((self.racine / "memory/private").exists())

    def test_extraire_un_commit_pousse_depuis_un_autre_clone(self):
        """Une passation avance le verrou au-delà de ce que le clone du
        démarrage a reçu."""
        self.politique(self.origine)
        self.assertEqual(prive.recuperer_au_demarrage(self.projet()),
                         [f"mémoire privée : récupérée au verrou {self.verrou[:10]}"])
        (self.origine / "canonical.md").write_text(CANONIQUE + "\nTrois.\n")
        nouveau = self.commit(self.origine)
        prive.ecrire_verrou(self.racine, nouveau)

        def extraire() -> tuple[int, str]:
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux), contextlib.redirect_stderr(flux):
                return cli.cmd_prive(argparse.Namespace(root=str(self.racine), action="extract")), flux.getvalue()

        self.assertEqual(extraire()[0], 0)
        self.assertEqual(prive.commit_compagnon(self.racine), nouveau)
        prive.ecrire_verrou(self.racine, "0" * 39 + "1")
        code, sortie = extraire()
        self.assertEqual(code, 0)
        self.assertIn("n'est ni dans ce clone du dépôt privé ni sur son dépôt distant", sortie)
        # Ce qui continue le dernier verrou connu n'est pas reculé.
        self.assertEqual(prive.commit_compagnon(self.racine), nouveau)

    def test_la_reprise_fait_suivre_le_verrou_jamais_l_inverse(self):
        """Le démarrage clone au verrou de la branche par défaut ; la branche
        de la passation a le sien, plus récent."""
        self.politique(self.origine)
        prive.recuperer_au_demarrage(self.projet())
        self.assertFalse(prive.en_retard_sur_le_verrou(self.racine))
        prive.ecrire_verrou(self.racine, self.apres)
        self.assertTrue(prive.en_retard_sur_le_verrou(self.racine))
        self.assertFalse(prive.en_retard_sur_le_verrou(self.racine, "HEAD"))
        self.assertIn(f"au commit {self.verrou[:10]}, d'avant le verrou {self.apres[:10]}", prive.ligne_etat(self.projet()))
        r = Rapport()
        prive.controle_verrou(contexte.Contexte(self.projet(), etage="agent"), r)
        self.assertEqual([c.message for c in r.erreurs()], [
            f"le verrou désigne {self.apres[:10]}, et le dépôt privé en est à un commit d'avant, {self.verrou[:10]} : "
            "`socle private extract` l'y met"])

        def lancer(action: str) -> tuple[int, str]:
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux), contextlib.redirect_stderr(flux):
                return cli.cmd_prive(argparse.Namespace(root=str(self.racine), action=action)), flux.getvalue()

        code, sortie = lancer("lock")
        self.assertEqual(code, 1)
        self.assertIn("au lieu de faire reculer le verrou", sortie)
        self.assertEqual(prive.lire_verrou(self.racine), self.apres)
        self.assertEqual(lancer("extract")[0], 0)
        self.assertEqual(lancer("lock")[0], 0)
        # Un verrou plus récent, que ce clone n'a pas encore, ne recule pas non plus.
        (self.origine / "canonical.md").write_text(CANONIQUE + "\nTrois.\n")
        prive.ecrire_verrou(self.racine, self.commit(self.origine))
        self.assertEqual(lancer("lock")[0], 1)

    def test_la_garde_d_une_passation_le_dit(self):
        trouvee = types.SimpleNamespace(
            passation=memoire.Passation(datetime(2026, 12, 23, tzinfo=timezone.utc), "travail", 0, "Rien."),
            verdict=passation.Verdict(place="origin/travail", sha="a" * 40))
        for mode, dite in (("compagnon", True), ("chiffre", False)):
            (self.racine / ".socle/policy.toml").write_text(f'[private]\nmode = "{mode}"\n')
            with unittest.mock.patch.object(passation, "trouver", return_value=trouvee), \
                    contextlib.redirect_stdout(io.StringIO()) as flux:
                self.assertEqual(cli.main(["--root", str(self.racine), "handoff", "check"]), 0)
            lignes = flux.getvalue().splitlines()
            place = next(i for i, l in enumerate(lignes) if l.startswith("passation acceptée"))
            self.assertEqual("`python3 .socle/socle private extract` la met au verrou" in lignes[place + 1], dite)

    def test_l_etat_garde_sa_ligne(self):
        lignes = prive.ligne_etat(self.projet()).splitlines()
        self.assertEqual(len(lignes), 2)
        self.assertIn(lignes[1].strip(), etat.calculer(self.projet(), contenus=False))
        self.assertEqual(lignes[1].strip(), prive.comment_recuperer(self.projet()))


if __name__ == "__main__":
    unittest.main()
