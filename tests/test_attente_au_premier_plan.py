"""B-0456 (T-0305) : une attente lancée au premier plan, une boucle qui
dort ou `gh run watch`, retient les messages de l'humain tout le temps
qu'elle dure. Le hook avant outil la refuse et dit d'attendre en
arrière-plan ; les skills `socle-batch` et `socle-handoff` le disent
aussi, dans les deux langues."""

import contextlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import config, hooks, installer as installeur

MOTEUR = Path(__file__).resolve().parent.parent / "engine"


class TestLeHookRefuseUneAttenteAuPremierPlan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-attente-"))
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cls.racine, check=True)
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(cls.racine, "python", "@essai", source=MOTEUR)
        cls.projet = config.Projet.charger(cls.racine)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.racine, ignore_errors=True)

    def decision(self, commande: str, arriere_plan: bool = False) -> str | None:
        """La raison du refus du hook avant outil, ou `None` s'il laisse passer."""
        entree = {"session_id": "a", "tool_name": "Bash", "tool_input": {"command": commande}}
        if arriere_plan:
            entree["tool_input"]["run_in_background"] = True
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(io.StringIO()):
            hooks.pre_tool_use(self.projet, entree)
        if not sortie.getvalue().strip():
            return None
        d = json.loads(sortie.getvalue())["hookSpecificOutput"]
        return d["permissionDecisionReason"] if d["permissionDecision"] == "deny" else None

    ATTENTES = (
        "while true; do gh api repos/o/d/actions/runs/1 --jq .status | grep -q completed && break; sleep 30; done",
        "until gh run view 1 --json status | grep -q completed; do sleep 30; done",
        "for i in $(seq 1 20); do test -f fini && break; sleep 30; done",
        "gh run watch 123 --exit-status",
        "gh pr checks 12 --watch",
    )

    def test_une_attente_au_premier_plan_est_refusee_avec_la_maniere_d_attendre(self):
        for commande in self.ATTENTES:
            with self.subTest(commande=commande):
                raison = self.decision(commande)
                self.assertIsNotNone(raison)
                self.assertIn("attente au premier plan", raison)
                self.assertIn("en arrière-plan (`run_in_background`)", raison)
                self.assertIn("`Monitor`", raison)
                self.assertIn("rendre la main", raison)

    def test_la_meme_attente_en_arriere_plan_passe(self):
        for commande in self.ATTENTES:
            with self.subTest(commande=commande):
                self.assertIsNone(self.decision(commande, arriere_plan=True))
                # Lancée en arrière-plan par le shell lui-même, de même.
                self.assertIsNone(self.decision(commande + " &"))

    def test_une_boucle_de_reprise_courte_ou_d_un_delai_calcule_passe(self):
        for commande in ("for i in 1 2 3 4; do git fetch origin && break; sleep 2; done",
                         "while true; do sleep 19; done",
                         "d=30; until test -f fini; do sleep \"$d\"; done",
                         "sleep 30",
                         "echo 'while true; do sleep 30; done'",
                         "gh run view 123", "gh pr checks 12"):
            with self.subTest(commande=commande):
                self.assertIsNone(self.decision(commande))

    def test_la_duree_s_ecrit_comme_sleep_la_lit(self):
        """Les unités de `sleep` et ses arguments sommés comptent ; une boucle
        dans un `if` ou un sous-shell au premier plan aussi."""
        for commande in ("for i in 1 2; do sleep 1m; done", "for i in 1 2; do sleep 10 10; done",
                         "while sleep 30; do echo encore; done",
                         "if true; then while true; do sleep 25; done; fi",
                         "( while true; do sleep 30; done )",
                         "while true; do sleep 30; done | tail -1"):
            with self.subTest(commande=commande):
                self.assertIsNotNone(hooks.attente_au_premier_plan(commande))
        self.assertIsNone(hooks.attente_au_premier_plan("( while true; do sleep 30; done ) &"))

    def test_refus_d_attente_nomme_ce_qui_attend(self):
        self.assertIn("une boucle qui dort 60 secondes à chaque tour",
                      hooks.refus_d_attente("for i in 1 2; do sleep 1m; done"))
        self.assertIn("`gh run watch`", hooks.refus_d_attente("gh run watch 1"))
        self.assertIsNone(hooks.refus_d_attente("gh run view 1"))


class TestLesSkillsDisentDAttendreEnArrierePlan(unittest.TestCase):
    PHRASES = {
        "fr": ("en arrière-plan", "la main rendue"),
        "en": ("in the background", "control handed back"),
    }

    def test_socle_batch_et_socle_handoff_posent_l_attente_en_arriere_plan(self):
        for lg, (fond, main) in self.PHRASES.items():
            racine = Path(tempfile.mkdtemp(prefix="socle-attente-skills-"))
            self.addCleanup(shutil.rmtree, racine, True)
            installeur.poser_skills(racine, lg)
            for skill in ("socle-batch", "socle-handoff"):
                texte = " ".join((racine / installeur.SKILLS / skill / "SKILL.md").read_text(
                    encoding="utf-8").split())
                with self.subTest(langue=lg, skill=skill):
                    self.assertTrue(any(fond in p and main in p for p in texte.split(". ")), texte)


if __name__ == "__main__":
    unittest.main()
