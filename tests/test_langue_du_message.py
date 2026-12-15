"""T-0293 (B-0438) : la fin de tour refuse un dernier message dont la prose
est surtout dans une autre langue que celle du projet. Chez turtle_survival,
un agent a écrit plusieurs récaps en anglais, seules leurs lignes « Pour
toi » et « Ensuite » en français, et la fin de tour les a laissés passer."""

import contextlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import config, hooks, human as humain, installer as installeur, messages

MOTEUR = Path(__file__).resolve().parent.parent / "engine"

RECAP_EN = ("I fixed the end-of-turn hook so that it now refuses a message whose prose is mostly in another "
            "language. The tests cover both directions, and the self-test has its injected defect and its healthy "
            "witness. All the checks pass on the branch, and the pull request is ready for the review.")
RECAP_FR = ("J'ai corrigé la fin de tour : elle refuse désormais un message dont la prose est surtout dans une "
            "autre langue que celle du projet. Les tests couvrent les deux sens, et l'auto-test a son défaut "
            "injecté et son témoin sain. Tout passe sur la branche, et la pull request attend sa revue.")
# Un message fait de code, de chemins et de citations en anglais, sa prose
# en français et courte.
CODE_ET_CITATIONS = (
    "Sortie du hook :\n\n```text\nThe hook refused the message because it is in English and the project is in "
    "French, which is what we want for this test of the code and of the way it is read.\n```\n\n"
    "> The agent wrote: it is not in the language of the project, and it has to be said again in full.\n\n"
    "Voir `memory/canonical.md` et « the quote that is kept as it is, with all of its words » ; "
    "[the link that is in the text](https://example.com/the/path/that/is/long).")


class TestLaLangueDeLaProse(unittest.TestCase):
    def test_un_recap_en_anglais_parle_anglais_et_un_recap_en_francais_francais(self):
        self.assertEqual(humain.langue_de_la_prose(RECAP_EN + "\n\nPour toi : rien.\nEnsuite : rien."), "en")
        self.assertEqual(humain.langue_de_la_prose(RECAP_FR + "\n\nFor you: nothing.\nNext: nothing."), "fr")

    def test_un_message_court_ne_se_juge_pas(self):
        self.assertIsNone(humain.langue_de_la_prose("Done: the tests pass and the branch is pushed."))

    def test_le_code_les_chemins_les_citations_et_les_liens_ne_comptent_pas(self):
        self.assertIsNone(humain.langue_de_la_prose(CODE_ET_CITATIONS))
        self.assertEqual(sum(humain.mots_outils(CODE_ET_CITATIONS).values()), humain.mots_outils(
            "Sortie du hook : Voir et ;")["fr"])

    def test_l_elision_francaise_et_la_contraction_anglaise_comptent_chacune_pour_sa_langue(self):
        self.assertEqual(humain.mots_outils("l’état qu’il"), {"fr": 3, "en": 0})
        self.assertEqual(humain.mots_outils("it's don't"), {"fr": 0, "en": 3})

    def test_sans_langue_majoritaire_rien_ne_se_juge(self):
        moitie = " ".join(["the and of to in"] * 3 + ["le et de du dans"] * 3)
        self.assertIsNone(humain.langue_de_la_prose(moitie))


class FinDeTour(unittest.TestCase):
    """Un projet où le socle est installé, dans la langue `LANGUE`."""

    LANGUE = "fr"

    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-langue-"))
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cls.racine, check=True)
        with contextlib.redirect_stdout(io.StringIO()), messages.dans(cls.LANGUE):
            installeur.installer(cls.racine, "python", "@essai", source=MOTEUR, langue_memoire=cls.LANGUE)
        cls.projet = config.Projet.charger(cls.racine)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.racine, ignore_errors=True)

    def fin_de_tour(self, message: str, relance: bool = False, session: str = "l") -> dict:
        transcript = self.racine.parent / f"{self.racine.name}-{session}.jsonl"
        self.addCleanup(transcript.unlink, missing_ok=True)
        transcript.write_text(json.dumps({"type": "assistant", "message": {"content": message}}) + "\n")
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(io.StringIO()), \
                messages.dans(self.LANGUE):
            hooks.exiger_recap(self.projet, {"session_id": session, "stop_hook_active": relance,
                                             "transcript_path": str(transcript)})
        return json.loads(sortie.getvalue()) if sortie.getvalue().strip() else {}

    def dernier_refus(self) -> list[str]:
        return [l.split("\t") for l in config.lire_trace(self.racine) if "\tRefus\t" in l][-1]


class TestDansUnProjetFrancais(FinDeTour):
    def test_autre_langue_ne_nomme_que_la_langue_qui_n_est_pas_celle_du_projet(self):
        self.assertEqual(humain.autre_langue(self.projet, RECAP_EN), "en")
        self.assertIsNone(humain.autre_langue(self.projet, RECAP_FR))
        self.assertIsNone(humain.autre_langue(self.projet, "Done."))

    def test_un_recap_en_anglais_est_refuse_avec_la_demande_de_le_redire_en_francais(self):
        sortie = self.fin_de_tour(RECAP_EN + "\n\nPour toi : rien.\nEnsuite : le lot suivant.", session="en")
        self.assertEqual(sortie.get("decision"), "block", sortie)
        self.assertIn("écrit surtout en anglais, et le projet travaille en français", sortie["reason"])
        self.assertIn("Redis-le en entier en français", sortie["reason"])
        self.assertEqual(self.dernier_refus()[2:], ["en", "Stop:langue"])

    def test_a_la_relance_il_le_dit_a_l_humain_sans_bloquer(self):
        sortie = self.fin_de_tour(RECAP_EN + "\n\nPour toi : rien.\nEnsuite : rien.", relance=True)
        self.assertNotIn("decision", sortie)
        self.assertIn("écrite surtout en anglais, malgré un rappel", sortie["systemMessage"])

    def test_un_recap_en_francais_un_message_court_et_un_message_de_code_passent(self):
        for message in (RECAP_FR + "\n\nPour toi : rien.\nEnsuite : rien.",
                        "Done: the tests pass.\n\nPour toi : rien.\nEnsuite : rien.",
                        CODE_ET_CITATIONS + "\n\nPour toi : rien.\nEnsuite : rien."):
            with self.subTest(message=message[:40]):
                self.assertEqual(self.fin_de_tour(message), {})


class TestDansUnProjetAnglais(FinDeTour):
    LANGUE = "en"

    def test_un_recap_en_francais_est_refuse_avec_la_demande_de_le_redire_en_anglais(self):
        sortie = self.fin_de_tour(RECAP_FR + "\n\nFor you: nothing.\nNext: the next batch.", session="fr")
        self.assertEqual(sortie.get("decision"), "block", sortie)
        self.assertIn("written mostly in French, and the project works in English", sortie["reason"])
        self.assertIn("Say it again in full in English", sortie["reason"])
        self.assertEqual(self.dernier_refus()[2:], ["fr", "Stop:langue"])

    def test_un_recap_en_anglais_passe(self):
        self.assertEqual(self.fin_de_tour(RECAP_EN + "\n\nFor you: nothing.\nNext: nothing."), {})


if __name__ == "__main__":
    unittest.main()
