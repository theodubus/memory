"""T-0294 (B-0439, ADR-0140) : la fin de tour dit, à l'humain à chaque tour
et une fois par session à l'agent, quand le contexte de la session rend un
tour de travail plus coûteux qu'une session neuve. Chez turtle_survival,
une session à plus de 395 000 jetons a traité sur place un nouveau tour de
retours ; rien ne disait la taille du contexte."""

import contextlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import config, consumption as consommation, hooks, installer as installeur, messages

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
RECAP = "J'ai fini la tâche.\n\nPour toi : rien.\nEnsuite : la tâche suivante."


def transcription(chemin: Path, contextes: list[int], dernier_message: str = RECAP) -> Path:
    """Une transcription au format de Claude Code : un appel du modèle par
    contexte, le dernier portant `dernier_message`."""
    lignes = [{"type": "user", "message": {"role": "user", "content": "fais le travail"},
               "timestamp": "2026-12-15T07:00:00Z"}]
    for i, c in enumerate(contextes):
        texte = dernier_message if i == len(contextes) - 1 else "Je lis le code."
        lignes.append({"type": "assistant", "requestId": f"r{i}", "timestamp": f"2026-12-15T07:{i % 60:02d}:30Z",
                       "message": {"model": "claude-essai", "content": [{"type": "text", "text": texte}],
                                   "usage": {"input_tokens": 10, "cache_creation_input_tokens": 0,
                                             "cache_read_input_tokens": c - 10, "output_tokens": 100}}})
    chemin.write_text("\n".join(json.dumps(l, ensure_ascii=False) for l in lignes) + "\n")
    return chemin


class TestLeCalcul(unittest.TestCase):
    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-contexte-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)

    def test_le_contexte_du_premier_et_du_dernier_appel_se_lit_dans_la_transcription(self):
        t = transcription(self.dossier / "t.jsonl", [85_542, 120_000, 268_647])
        self.assertEqual(consommation.contexte_de_la_session(t), (85_542, 268_647))
        self.assertIsNone(consommation.contexte_de_la_session(self.dossier / "absente.jsonl"))
        vide = self.dossier / "vide.jsonl"
        vide.write_text("")
        self.assertIsNone(consommation.contexte_de_la_session(vide))
        # Un refus de la fin de tour sans horodatage, comme dans la
        # transcription de l'auto-test : la lecture ne plante pas.
        sans_heure = self.dossier / "sans-heure.jsonl"
        sans_heure.write_text(json.dumps({"type": "attachment", "attachment": {"type": "hook_blocking_error",
                                                                               "hookEvent": "Stop"}}) + "\n")
        self.assertIsNone(consommation.contexte_de_la_session(sans_heure))

    def test_ce_qu_une_session_neuve_relirait_se_deduit_du_contexte(self):
        # (C − B − R) × 40, R = 60 000 : nul tant que C − B ne passe pas R.
        self.assertEqual(consommation.surcout_d_un_tour(85_542, 100_000), 0)
        self.assertEqual(consommation.surcout_d_un_tour(50_000, 300_000), 190_000 * 40)

    def test_changer_paie_au_dela_de_185_000_jetons_de_plus_qu_au_premier_appel(self):
        self.assertFalse(consommation.changer_de_session_paie(85_000, 85_000 + 185_000))
        self.assertTrue(consommation.changer_de_session_paie(85_000, 85_000 + 185_001))
        # Le cas qui a fait contester le critère par Théo (J-2026-12-15-C) :
        # 252 000 jetons pour 85 542 au premier appel ne le passent plus.
        self.assertFalse(consommation.changer_de_session_paie(85_542, 252_000))


class TestLaFinDeTour(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-contexte-"))
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cls.racine, check=True)
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(cls.racine, "python", "@essai", source=MOTEUR)
        cls.projet = config.Projet.charger(cls.racine)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.racine, ignore_errors=True)

    def fin_de_tour(self, contextes: list[int], session: str, relance: bool = False, message: str = RECAP) -> dict:
        t = transcription(self.racine.parent / f"{self.racine.name}-{session}.jsonl", contextes, message)
        self.addCleanup(t.unlink, missing_ok=True)
        entree = {"session_id": session, "stop_hook_active": relance, "transcript_path": str(t)}
        mesure = hooks.mesure_du_contexte(entree)
        hooks.tracer(self.racine, "Stop", session)  # ce que `stop` trace avant de juger
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(io.StringIO()), \
                messages.dans("fr"):
            hooks.exiger_recap(self.projet, entree, avertissement=hooks.alerte_du_contexte(mesure), contexte=mesure)
        return json.loads(sortie.getvalue()) if sortie.getvalue().strip() else {}

    def test_au_dela_du_seuil_l_humain_le_lit_et_l_agent_le_recoit_une_fois_par_session(self):
        premiere = self.fin_de_tour([50_000, 300_000], "lourde")
        self.assertEqual(premiere.get("decision"), "block", premiere)
        self.assertIn("Le contexte de cette session atteint 300 000 jetons, 50 000 à son premier appel",
                      premiere["reason"])
        self.assertIn("quelque 7,6 millions de jetons de plus", premiere["reason"])
        self.assertIn("range et passe la main", premiere["reason"])
        self.assertIn("Ton récap, l'humain l'a lu", premiere["reason"])
        self.assertIn("Contexte de la session : 300 000 jetons, 50 000 à son premier appel",
                      premiere["systemMessage"])
        refus = [l.split("\t") for l in config.lire_trace(self.racine) if "\tRefus\t" in l][-1]
        self.assertEqual(refus[2:], ["lourde", "Stop:contexte"])
        # Le tour suivant de la même session : l'humain le lit encore,
        # l'agent ne le reçoit plus.
        suivante = self.fin_de_tour([50_000, 310_000], "lourde")
        self.assertNotIn("decision", suivante)
        self.assertIn("Contexte de la session : 310 000 jetons", suivante["systemMessage"])

    def test_le_message_qui_suit_le_rappel_n_a_pas_a_redire_le_recap(self):
        self.fin_de_tour([50_000, 300_000], "relue")
        hooks.tracer(self.racine, "Stop", "relue")  # la relance du hook
        t = transcription(self.racine.parent / f"{self.racine.name}-relue-2.jsonl", [50_000, 300_000])
        self.addCleanup(t.unlink, missing_ok=True)
        with t.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"type": "attachment", "attachment": {"type": "hook_blocking_error",
                                                                     "hookEvent": "Stop"}}) + "\n")
            f.write(json.dumps({"type": "assistant", "requestId": "r9", "timestamp": "2026-12-15T07:59:00Z",
                                "message": {"content": [{"type": "text", "text": "Je passe la main."}]}}) + "\n")
        self.assertTrue(hooks.recap_deja_lu(self.projet, {"session_id": "relue", "stop_hook_active": True,
                                                          "transcript_path": str(t)}))

    def test_en_deca_du_seuil_rien_n_est_dit(self):
        self.assertEqual(self.fin_de_tour([85_542, 252_000], "legere"), {})
        self.assertIsNone(hooks.alerte_du_contexte(None))
        self.assertIsNone(hooks.mesure_du_contexte({"session_id": "sans"}))


class TestLaRegleDuSkill(unittest.TestCase):
    """Le skill `socle-batch` dit le critère au début d'un tour qui reprend un
    lot ouvert sur un message de l'humain, comme à la fin d'un lot ; la place
    se dégage sans perdre de règle : la commande qui répare un identifiant
    en double passe au refus, `utilization` à l'aide de `--usage`, la raison
    de lire la transcription au guide."""

    GABARITS = MOTEUR / "socle/templates/skills/socle-batch"

    def texte(self, nom: str) -> str:
        return " ".join((self.GABARITS / nom).read_text(encoding="utf-8").split())

    def test_le_critere_vaut_au_debut_d_un_tour_qui_reprend_un_lot_ouvert(self):
        self.assertIn("sinon, elle change de session. De même au début d'un tour qui reprend un lot ouvert sur un "
                      "message de l'humain, C diminué de ce qu'une session neuve relirait pour le finir.",
                      self.texte("SKILL.md"))
        self.assertIn("otherwise, it changes sessions. Likewise at the start of a turn that resumes an open batch on "
                      "a message from the human, C less what a new session would reread to finish it.",
                      self.texte("SKILL.en.md"))

    def test_ce_qui_en_sort_se_dit_ailleurs(self):
        from socle import cli

        for nom in ("SKILL.md", "SKILL.en.md"):
            self.assertNotIn("get_session", self.texte(nom), nom)
            self.assertNotIn("utilization", self.texte(nom), nom)
            self.assertNotIn("renumber", self.texte(nom), nom)
        guide = " ".join((MOTEUR / "socle/HELP.md").read_text(encoding="utf-8").split())
        self.assertIn("Le contexte se lit dans la transcription : `get_session` le donne en retard.", guide)
        aide = io.StringIO()
        with messages.dans("fr"), contextlib.redirect_stdout(aide), self.assertRaises(SystemExit):
            cli.main(["start", "--help"])
        self.assertIn("son `utilization` fois 100", " ".join(aide.getvalue().split()))


class TestLeNombreSelonLaLangue(unittest.TestCase):
    def test_un_nombre_s_ecrit_dans_la_langue_des_messages(self):
        with messages.dans("fr"):
            self.assertEqual(hooks._nombre(268_647), "268 647")
            self.assertEqual(hooks._nombre(7_600_000 / 1e6, 1), "7,6")
        with messages.dans("en"):
            self.assertEqual(hooks._nombre(268_647), "268,647")
            self.assertEqual(hooks._nombre(7.6, 1), "7.6")


if __name__ == "__main__":
    unittest.main()
