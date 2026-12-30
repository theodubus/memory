"""T-0294 (B-0439, ADR-0140) : la fin de tour dit, à l'humain à chaque tour
et une fois par session à l'agent, quand le contexte de la session rend un
tour de travail plus coûteux qu'une session neuve. Chez turtle_survival,
une session à plus de 395 000 jetons a traité sur place un nouveau tour de
retours ; rien ne disait la taille du contexte. T-0393 (B-0526) : le hook
avant commit la dit aussi, dans un lot mené d'un seul tour. T-0436
(B-0561) : le hook avant outil la dit d'abord, une fois par palier."""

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

from socle import config, consumption as consommation, hooks, messages, verification
from tests import depots_modeles

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
# Un vrai commit fait tirer de vrais hooks git, qui lancent les contrôles
# rapides : trop long pour une étape rapide.
ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))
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
        self.assertEqual(consommation.contextes_de_la_session(t), [85_542, 120_000, 268_647])
        self.assertEqual(consommation.contextes_de_la_session(self.dossier / "absente.jsonl"), [])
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
        depots_modeles.installer(cls.racine)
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


class TestLeHookAvantOutil(unittest.TestCase):
    """T-0436 (B-0561, ADR-0206) : dans 3D-chess, le 29 décembre 2026,
    l'agent a lu une fois la ligne du hook avant commit, puis l'a retirée de
    la sortie de chaque commit (`| grep -v "^socle — la conv" | tail`). Le
    hook avant outil la joint au résultat de l'outil, une fois par palier."""

    COMMIT = "git add -A && git commit -q -m \"Un lot\" 2>&1 | grep -v \"^socle — la conv\" | tail -3"
    DITE = "la conversation principale de la session relit {} jetons à chaque appel, 85 000 à son premier"

    @classmethod
    def setUpClass(cls):
        cls.racine = Path(tempfile.mkdtemp(prefix="socle-contexte-"))
        cls.addClassCleanup(shutil.rmtree, cls.racine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "-b", "travail"], cwd=cls.racine, check=True)
        depots_modeles.installer(cls.racine)
        cls.projet = config.Projet.charger(cls.racine)
        cls.configuration = Path(tempfile.mkdtemp(prefix="socle-contexte-claude-"))
        cls.addClassCleanup(shutil.rmtree, cls.configuration, ignore_errors=True)

    def setUp(self):
        self.appels: dict[str, list[int]] = {}

    def outil(self, contexte: int, commande: str = COMMIT, session: str | None = None, **plus) -> str | None:
        """Ce que l'agent reçoit avec le résultat de sa commande, la
        conversation à `contexte` jetons, après ses appels d'avant."""
        session = self.id() if session is None else session
        appels = self.appels.setdefault(session, [85_000])
        appels.append(contexte)
        dossier = consommation.dossier_de_claude_code(self.racine, self.configuration)
        dossier.mkdir(parents=True, exist_ok=True)
        t = transcription(dossier / f"{session}.jsonl", appels)
        with contextlib.redirect_stdout(io.StringIO()) as sortie, messages.dans("fr"):
            code = hooks.pre_tool_use(self.projet, {"session_id": session, "tool_name": "Bash",
                                                    "transcript_path": str(t), "cwd": str(self.racine),
                                                    "tool_input": {"command": commande}, **plus})
        self.assertEqual(code, 0, sortie.getvalue())
        if not sortie.getvalue().strip():
            return None
        rendu = json.loads(sortie.getvalue())["hookSpecificOutput"]
        self.assertNotIn("permissionDecision", rendu)
        return rendu["additionalContext"]

    def avant_commit(self, session: str | None = None) -> str | None:
        env = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": session or self.id(),
               "CLAUDE_CONFIG_DIR": str(self.configuration)}
        with mock.patch.dict(os.environ, env), messages.dans("fr"):
            return hooks.ligne_du_contexte(self.racine)

    def test_un_commit_le_recoit_une_fois_par_palier(self):
        self.assertIsNone(self.outil(270_000))
        self.assertIn(self.DITE.format("300 000"), self.outil(300_000))
        self.assertIsNone(self.outil(300_000))
        self.assertIsNone(self.outil(424_999))
        self.assertIn(self.DITE.format("425 000"), self.outil(425_000))

    def test_un_compactage_ouvre_un_rappel_neuf(self):
        """La conversation retombée de plus d'un palier a pu perdre le
        rappel : il se refait dès le seuil repassé, si près qu'il ait été
        fait la première fois, avec ou sans commit dans le creux."""
        self.assertIn(self.DITE.format("290 000"), self.outil(290_000))
        self.assertIsNone(self.outil(90_000))
        self.assertIn(self.DITE.format("280 000"), self.outil(280_000))
        self.appels[self.id()].append(100_000)
        self.assertIn(self.DITE.format("275 000"), self.outil(275_000))
        # Une baisse de moins d'un palier n'en est pas un.
        self.assertIsNone(self.outil(272_000))
        self.assertIsNone(self.outil(290_000))

    def test_le_palier_est_celui_d_un_changement_de_session(self):
        self.assertEqual(consommation.PALIER_DU_RAPPEL, 125_000)
        for contextes, dit, deja in (([85_000, 300_000], None, False), ([85_000, 300_000, 424_999], 300_000, True),
                                     ([85_000, 300_000, 425_000], 300_000, False),
                                     ([85_000, 300_000, 175_000, 290_000], 300_000, False),
                                     ([85_000, 300_000, 175_001, 290_000], 300_000, True),
                                     # Le creux d'avant le rappel ne compte pas.
                                     ([85_000, 300_000, 90_000, 300_000, 310_000], 300_000, True),
                                     # La taille dite n'est pas dans la transcription.
                                     ([85_000, 310_000], 300_000, True)):
            with self.subTest(contextes=contextes, dit=dit):
                self.assertEqual(consommation.rappel_deja_fait(contextes, dit), deja)

    def test_une_autre_commande_et_un_sous_agent_ne_recoivent_rien(self):
        self.assertIsNone(self.outil(700_000, "git log --grep commit | tail -3"))
        self.assertIsNone(self.outil(700_000, "echo git commit"))
        self.assertIsNone(self.outil(700_000, session=""))
        # Sans transcription lisible, un commit passe sans rien recevoir.
        self.assertIsNone(hooks.contexte_a_rendre(self.racine, {
            "session_id": "muette", "tool_name": "Bash", "tool_input": {"command": self.COMMIT},
            "transcript_path": str(self.configuration / "absente.jsonl")}))
        # L'appel d'un sous-agent n'use pas le rappel de la conversation.
        self.assertIsNone(self.outil(700_000, agent_id="a1"))
        self.assertIn(self.DITE.format("700 000"), self.outil(700_000, "cd . && git -c user.name=x commit -m a"))

    def test_le_hook_avant_commit_ne_redit_que_ce_que_l_autre_n_a_pas_dit(self):
        self.outil(700_000, "sh livrer.sh")  # un script qui commite : le hook avant outil ne le voit pas
        self.assertIn(self.DITE.format("700 000"), self.avant_commit())
        self.assertIsNotNone(self.outil(700_000))
        self.assertIsNone(self.avant_commit())
        # Le rappel fait à une session ne vaut pas pour une autre.
        self.assertIsNotNone(self.outil(700_000, session="autre-session"))


class TestLeHookAvantCommit(unittest.TestCase):
    """T-0393 (B-0526) : chez turtle_survival, le 24 décembre 2026, un lot
    mené d'un seul tour est passé de 85 000 à 700 000 jetons, l'alerte de la
    fin de tour venant après lui."""

    SESSION = "session-essai"

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-contexte-"))
        self.configuration = Path(tempfile.mkdtemp(prefix="socle-contexte-claude-"))
        for dossier in (self.racine, self.configuration):
            self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)

    def transcrire(self, *contextes: int) -> Path:
        """La transcription de la session, là où Claude Code la range."""
        dossier = consommation.dossier_de_claude_code(self.racine, self.configuration)
        dossier.mkdir(parents=True, exist_ok=True)
        return transcription(dossier / f"{self.SESSION}.jsonl", list(contextes))

    def ligne(self, **environnement) -> str | None:
        env = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": self.SESSION,
               "CLAUDE_CONFIG_DIR": str(self.configuration), **environnement}
        with mock.patch.dict(os.environ, env), messages.dans("fr"):
            return hooks.ligne_du_contexte(self.racine)

    def test_au_dela_du_seuil_la_ligne_dit_la_taille_et_quoi_faire(self):
        self.transcrire(85_000, 700_000)
        ligne = self.ligne()
        self.assertIn("la conversation principale de la session relit 700 000 jetons à chaque appel, 85 000 à son premier",
                      ligne)
        self.assertIn("confier la suite à un sous-agent, ou finir la tâche en cours, ranger et passer la main", ligne)
        self.assertNotIn("\n", ligne)

    def test_en_deca_ou_sans_transcription_de_la_session_elle_se_tait(self):
        self.assertIsNone(self.ligne())
        self.transcrire(85_000, 270_000)
        self.assertIsNone(self.ligne())
        self.transcrire(85_000, 700_000)
        # Le commit de l'humain, une autre session, ou une copie isolée, dont
        # le chemin n'a pas de transcription : aucune n'a ce contexte.
        self.assertIsNone(self.ligne(CLAUDECODE=""))
        self.assertIsNone(self.ligne(CLAUDE_CODE_SESSION_ID=""))
        self.assertIsNone(self.ligne(CLAUDE_CODE_SESSION_ID="autre"))
        copie = self.racine / ".claude/worktrees/agent-essai"
        copie.mkdir(parents=True)
        self.racine = copie
        self.assertIsNone(self.ligne())

    def test_une_transcription_etrange_ne_fait_pas_planter_le_commit(self):
        t = self.transcrire(85_000, 700_000)
        appel = json.loads(t.read_text().splitlines()[-1])
        for nom, contenu in (("binaire", b"\xff\xfe\x00"), ("liste", b"[1]\n"), ("coupée", b'{"type": "assis'),
                             ("texte", json.dumps({**appel, "message": {"usage": {"input_tokens": "x"}}}).encode()),
                             ("heure", json.dumps({**appel, "timestamp": 12}).encode()),
                             ("remise", json.dumps({**appel, "quotaLimits": {"resetsAt": 1e300}}).encode())):
            with self.subTest(nom=nom):
                t.write_bytes(contenu)
                self.assertIsNone(self.ligne())
        t.unlink()
        t.mkdir()
        self.assertIsNone(self.ligne())

    @unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
    def test_un_commit_d_agent_reussit_et_la_dit(self):
        depots_modeles.initialiser(self.racine)
        depots_modeles.installer(self.racine)
        hooks.installer_hooks_git(self.racine)
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
        env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                    "GIT_COMMITTER_EMAIL": "t@t"})
        subprocess.run(["git", "add", "-A"], cwd=self.racine, check=True, env=env)
        subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "commit", "-q", "-m", "Projet d'essai"],
                       cwd=self.racine, check=True, env=env)
        subprocess.run(["git", "checkout", "-q", "-b", "travail"], cwd=self.racine, check=True, env=env)
        env.update({"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": self.SESSION,
                    "CLAUDE_CONFIG_DIR": str(self.configuration)})
        hooks.tracer(self.racine, "SessionStart", self.SESSION, "startup")
        for contextes, dite in (((85_000, 700_000), True), ((85_000, 270_000), False)):
            with self.subTest(contextes=contextes):
                self.transcrire(*contextes)
                (self.racine / "essai.txt").write_text(f"{contextes}\n")
                subprocess.run(["git", "add", "essai.txt"], cwd=self.racine, check=True, env=env)
                hooks.tracer(self.racine, "PreToolUse", self.SESSION, "Bash")
                r = subprocess.run(["git", "commit", "-q", "-m", "essai"], cwd=self.racine, capture_output=True,
                                   text=True, env=env)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual("relit 700 000 jetons à chaque appel" in r.stderr, dite, r.stderr)
                self.assertEqual("jetons" in r.stderr, dite, r.stderr)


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

    def test_une_tache_qui_regarde_beaucoup_d_images_va_a_un_sous_agent(self):
        self.assertIn("Et celle qui regarde beaucoup d'images, chacune relue à chaque appel.", self.texte("SKILL.md"))
        self.assertIn("And the one that looks at many images, each of which stays in the context and is reread on "
                      "every call.", self.texte("SKILL.en.md"))

    def test_ce_qui_en_sort_se_dit_ailleurs(self):
        from socle import cli

        for nom in ("SKILL.md", "SKILL.en.md"):
            self.assertNotIn("get_session", self.texte(nom), nom)
            self.assertNotIn("utilization", self.texte(nom), nom)
            self.assertNotIn("renumber", self.texte(nom), nom)
        guide = " ".join((MOTEUR / "socle/REFERENCE.md").read_text(encoding="utf-8").split())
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
