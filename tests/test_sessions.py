"""T-0289 (B-0442) : le nom d'une session cloud, que calcule `socle
session-title` et que l'agent pose (`set_session_title`) :
`<statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet>`, l'heure de départ de
la session dans le fuseau de l'humain, quatre statuts, et `→ <heure>` d'une
suite programmée."""

import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest
import unittest.mock
from datetime import datetime, timezone
from pathlib import Path

from socle import cli, config, messages, sessions
from tests.test_passation import commiter, git
from tests.test_structure import entree

PARIS = "Europe/Paris"
# Le 14 décembre 2026 à 20 h 04 UTC : 21 h 04 à Paris, à l'heure d'hiver.
DEPART = datetime(2026, 12, 14, 20, 4, 30, tzinfo=timezone.utc)
# Le lendemain, 0 h 35 UTC : 1 h 35 à Paris.
SUITE = datetime(2026, 12, 15, 0, 35, tzinfo=timezone.utc)


def paris():
    return sessions.fuseau(types_projet(), PARIS)


def types_projet():
    """Un projet sans garde-fous lisibles : `fuseau` n'y lit rien quand le
    nom est donné."""
    class Projet:
        def gf(self, *chemin, defaut=None):
            return defaut
    return Projet()


class TestLeNom(unittest.TestCase):
    """Le format, chaque statut, la suite programmée, les refus."""

    def test_chaque_statut_a_son_signe_et_l_heure_est_celle_de_l_humain(self):
        tz = paris()
        for statut, signe in (("scheduled", "⏳"), ("running", "▶️"), ("yours", "✋"), ("done", "✅")):
            with self.subTest(statut=statut):
                self.assertEqual(sessions.nom(statut, DEPART, tz, "chess", "L-0032", "SPSA 2 + série lancées"),
                                 f"{signe} 14/12 21h04 · chess · L-0032 · SPSA 2 + série lancées")

    def test_la_suite_programmee_suit_une_session_terminee_avec_son_jour_s_il_change(self):
        tz = paris()
        self.assertEqual(sessions.nom("done", DEPART, tz, "chess", "L-0032", "lancé", SUITE),
                         "✅ 14/12 21h04 · chess · L-0032 · lancé → 15/12 01h35")
        meme_jour = datetime(2026, 12, 14, 22, 0, tzinfo=timezone.utc)
        self.assertEqual(sessions.nom("done", DEPART, tz, "chess", None, None, meme_jour),
                         "✅ 14/12 21h04 · chess → 23h00")
        with self.assertRaises(sessions.NomRefuse) as refus:
            sessions.nom("yours", DEPART, tz, "chess", suite=SUITE)
        self.assertIn("`--next` ne va qu'avec `done`", str(refus.exception))

    def test_un_morceau_absent_se_tait_et_un_sujet_long_se_coupe(self):
        tz = paris()
        self.assertEqual(sessions.nom("running", DEPART, tz, "memory"), "▶️ 14/12 21h04 · memory")
        long = "mot " * 60
        nom = sessions.nom("running", DEPART, tz, "memory", "L-0001", long)
        self.assertTrue(nom.endswith("…"))
        self.assertLessEqual(len(nom.split(" · ")[-1].encode()), sessions.SUJET_OCTETS)

    def test_en_anglais_l_heure_s_ecrit_avec_deux_points(self):
        with messages.dans("en"):
            self.assertEqual(sessions.nom("done", DEPART, paris(), "chess", "L-0032", "done", SUITE),
                             "✅ 14/12 21:04 · chess · L-0032 · done → 15/12 01:35")

    def test_un_statut_un_fuseau_ou_un_instant_inconnus_sont_refuses(self):
        with self.assertRaises(sessions.NomRefuse):
            sessions.nom("fini", DEPART, timezone.utc, "chess")
        with self.assertRaises(sessions.NomRefuse) as refus:
            sessions.fuseau(types_projet(), "Mars/Olympus")
        self.assertIn("fuseau inconnu : Mars/Olympus", str(refus.exception))
        with self.assertRaises(sessions.NomRefuse):
            sessions.instant("demain")
        self.assertEqual(sessions.instant("1797294600"), datetime(2026, 12, 15, 0, 30, tzinfo=timezone.utc))
        self.assertEqual(sessions.instant("2026-12-15T00:30:00"), datetime(2026, 12, 15, 0, 30, tzinfo=timezone.utc))

    def test_le_sujet_d_un_lot_est_son_titre_sans_prefixe_ni_detail(self):
        self.assertEqual(sessions.sujet_du_lot("Lot — les sessions cloud : leur nom, la consigne"),
                         "les sessions cloud")
        self.assertEqual(sessions.sujet_du_lot("Batch — cloud sessions: their name"), "cloud sessions")
        self.assertEqual(sessions.sujet_du_lot("L'entrée L-0001"), "L'entrée L-0001")


class TestANommer(unittest.TestCase):
    """B-0520 : le démarrage d'une session cloud la fait nommer."""

    def test_sans_son_identifiant_la_ligne_dit_ou_le_prendre(self):
        ligne, = sessions.a_nommer("startup", {"CLAUDE_CODE_REMOTE": "true"})
        self.assertIn("(`session_id` : son identifiant, que donne `get_session`)", ligne)
        self.assertEqual(sessions.a_nommer("startup", {}), [])
        self.assertEqual(sessions.a_nommer("", {"CLAUDE_CODE_REMOTE": "true"}), [])


class TestLeDepart(unittest.TestCase):
    """Le départ de la session : le premier enregistrement daté de sa
    transcription, celle que nomme `CLAUDE_CODE_SESSION_ID`, sinon la plus
    récente du projet."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-sessions-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        self.racine.mkdir()
        self.configuration = self.dossier / "claude"
        self.transcriptions = self.configuration / "projects" / "".join(
            c if c.isalnum() else "-" for c in str(self.racine.resolve()))
        self.transcriptions.mkdir(parents=True)

    def transcrire(self, ident: str, *horodatages: str, mtime: float | None = None):
        p = self.transcriptions / f"{ident}.jsonl"
        lignes = [json.dumps({"type": "summary", "summary": "sans heure"})]
        lignes += [json.dumps({"type": "user", "timestamp": h}) for h in horodatages]
        p.write_text("\n".join(lignes) + "\n", encoding="utf-8")
        if mtime is not None:
            os.utime(p, (mtime, mtime))

    def depart(self, **env):
        env = {"CLAUDE_CONFIG_DIR": str(self.configuration), **env}
        with unittest.mock.patch.dict(os.environ, env):
            return sessions.depart_de_la_session(self.racine, env)

    def test_la_session_nommee_puis_la_plus_recente(self):
        self.transcrire("ancienne", "2026-12-13T08:00:00.000Z", mtime=1_000)
        self.transcrire("courante", "2026-12-14T20:04:30.123Z", "2026-12-14T21:00:00Z", mtime=2_000)
        self.assertEqual(self.depart(), datetime(2026, 12, 14, 20, 4, 30, 123000, tzinfo=timezone.utc))
        self.assertEqual(self.depart(CLAUDE_CODE_SESSION_ID="ancienne"),
                         datetime(2026, 12, 13, 8, 0, tzinfo=timezone.utc))
        # Une session que le dossier n'a pas : la plus récente.
        self.assertEqual(self.depart(CLAUDE_CODE_SESSION_ID="absente").day, 14)

    def test_sans_transcription_aucun_depart(self):
        self.assertIsNone(self.depart())
        shutil.rmtree(self.transcriptions)
        self.assertIsNone(self.depart())


class TestLaCommande(unittest.TestCase):
    """`socle session-title` sur un dépôt : le lot en cours et son sujet, le
    fuseau des garde-fous, le prochain lot d'une session programmée."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-sessions-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "chess"
        self.racine.mkdir()
        git(self.racine, "init", "-q", "-b", "main")
        commiter(self.racine, "le projet", dict([
            entree("B-0001"),
            entree("T-0001", meta="besoin : B-0001"),
            entree("L-0001", "en cours", meta="après : T-0001"),
            (".socle/guardrails.toml", f'[sessions]\ntimezone = "{PARIS}"\n'),
        ]))

    def lancer(self, *args: str) -> tuple[int, str, str]:
        """`cmd_session_title`, par la ligne de commande."""
        sortie, erreur = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(erreur):
            code = cli.main(["--root", str(self.racine), "session-title", *args])
        return code, sortie.getvalue().strip(), erreur.getvalue()

    def test_le_lot_en_cours_son_sujet_et_le_fuseau_des_garde_fous(self):
        self.assertEqual(self.lancer("running", "--start", "2026-12-14T20:04:00Z"),
                         (0, "▶️ 14/12 21h04 · chess · L-0001 · L'entrée L-0001", ""))
        self.assertEqual(self.lancer("yours", "D-0007", "à", "trancher", "--start", "1797292800"),
                         (0, "✋ 15/12 01h00 · chess · L-0001 · D-0007 à trancher", ""))
        self.assertEqual(self.lancer("done", "--start", "2026-12-14T20:04:00Z", "--next", "2026-12-15T00:35:00Z",
                                     "--tz", "UTC"),
                         (0, "✅ 14/12 20h04 · chess · L-0001 · L'entrée L-0001 → 15/12 00h35", ""))

    def test_une_session_hors_lot_ne_porte_ni_le_lot_en_cours_ni_son_sujet(self):
        """T-0303 (B-0454) : `--batch none` nomme une session hors lot, une
        mise à jour du socle, quand une autre session mène le lot en cours."""
        self.assertEqual(self.lancer("running", "mise", "à", "jour", "du", "socle", "--batch", "none", "--start",
                                     "2026-12-14T20:04:00Z"),
                         (0, "▶️ 14/12 21h04 · chess · mise à jour du socle", ""))
        self.assertEqual(self.lancer("running", "--batch", "none", "--start", "2026-12-14T20:04:00Z"),
                         (0, "▶️ 14/12 21h04 · chess", ""))

    def test_sans_lot_en_cours_le_dernier_lot_clos_depuis_le_depart_puis_aucun(self):
        """Revue de L-0079 : le lot se clôt avant la fin du tour qui le livre,
        que le nom suit ; sans lot en cours, le nom garde le dernier lot clos
        depuis le départ de la session, rangé dans l'arbre puis commité, et
        n'en dit aucun quand aucun ne s'est clos depuis (`dernier_lot_clos`)."""
        for chemin, texte in dict([entree("T-0001", "fait", meta="besoin : B-0001"),
                                   entree("L-0001", "fait", meta="après : T-0001"),
                                   entree("T-0002", meta="besoin : B-0001"),
                                   entree("L-0002", meta="après : T-0002")]).items():
            (self.racine / chemin).parent.mkdir(parents=True, exist_ok=True)
            (self.racine / chemin).write_text(texte, encoding="utf-8")
        (self.racine / "memory/backlog/T-0001-essai.md").unlink()
        (self.racine / "memory/backlog/L-0001-essai.md").unlink()
        # Clos dans l'arbre, pas encore commité.
        self.assertEqual(self.lancer("done", "--start", "2026-12-14T20:04:00Z")[1],
                         "✅ 14/12 21h04 · chess · L-0001 · L'entrée L-0001")
        commiter(self.racine, "le lot fini", {}, date=datetime(2026, 12, 14, 21, 0, tzinfo=timezone.utc))
        self.assertEqual(self.lancer("done", "--start", "2026-12-14T20:04:00Z")[1],
                         "✅ 14/12 21h04 · chess · L-0001 · L'entrée L-0001")
        # Aucun lot clos depuis un départ plus tardif.
        self.assertEqual(self.lancer("done", "--start", "2026-12-14T22:00:00Z")[1], "✅ 14/12 23h00 · chess")
        # La session programmée mène le prochain lot.
        self.assertEqual(self.lancer("scheduled", "--start", "2026-12-14T20:04:00Z")[1],
                         "⏳ 14/12 21h04 · chess · L-0002 · L'entrée L-0002")
        self.assertEqual(self.lancer("done", "--batch", "L-0001", "--start", "2026-12-14T20:04:00Z")[1],
                         "✅ 14/12 21h04 · chess · L-0001 · L'entrée L-0001")

    def test_nom_de_la_session_sans_depart_prend_celui_de_la_transcription(self):
        """`nom_de_la_session` : sans `depart`, celui de la transcription que
        nomme l'environnement ; un sujet donné remplace celui du lot."""
        configuration = self.dossier / "claude"
        dossier = configuration / "projects" / "".join(c if c.isalnum() else "-" for c in str(self.racine.resolve()))
        dossier.mkdir(parents=True)
        (dossier / "s1.jsonl").write_text(json.dumps({"type": "user", "timestamp": "2026-12-14T20:04:00Z"}) + "\n",
                                          encoding="utf-8")
        projet = config.Projet.charger(self.racine)
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(configuration)}):
            self.assertEqual(sessions.nom_de_la_session(projet, "yours", "D-0007", environnement={
                "CLAUDE_CODE_SESSION_ID": "s1"}), "✋ 14/12 21h04 · chess · L-0001 · D-0007")

    def test_un_fuseau_inconnu_est_refuse_sans_nom(self):
        commiter(self.racine, "un fuseau faux", {".socle/guardrails.toml": '[sessions]\ntimezone = "Paris"\n'})
        code, sortie, erreur = self.lancer("running")
        self.assertEqual((code, sortie), (2, ""))
        self.assertIn("fuseau inconnu : Paris", erreur)

    def test_le_reglage_du_fuseau_est_libre_pour_le_cliquet(self):
        from socle import checks_ratchet as cliquet

        self.assertEqual(cliquet._regle(("sessions", "timezone")), "libre")


if __name__ == "__main__":
    unittest.main()
