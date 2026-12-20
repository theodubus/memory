"""La revue de cap du produit (B-0466, T-0325) : le skill que pose
l'installeur, le rythme des garde-fous, le champ `revue-de-cap` du journal
d'où se comptent les lots clos, la ligne de l'état quand elle est due, et le
dossier du relecteur (`socle direction`)."""

import argparse
import contextlib
import io
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

from socle import config, direction, installer as installeur, memory as memoire, state as etat
from socle.checks_ratchet import assouplissements
from socle.checks_skills import DU_SOCLE
from tests.test_ordre import sujet

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
SKILL = "socle-direction-review"


def journal(*entrees: tuple[str, str]) -> str:
    """Un fichier de journal, ses entrées par (identifiant, métadonnées)."""
    corps = "".join(f"\n## {i} — L'entrée {i}\n\n> {meta}\n\nPour l'essai.\n" for i, meta in entrees)
    return f"<!-- socle: couche=journal zone=publique -->\n# Journal\n{corps}"


def memoire_avec(lots: dict[str, str], *entrees: tuple[str, str]) -> memoire.Memoire:
    """Une mémoire de lots, par identifiant et statut, et d'un journal."""
    mem = memoire.Memoire(Path("."), None)
    for ident, statut in lots.items():
        chemin = f"memory/backlog/{ident}.md"
        mem.fichiers[chemin] = memoire.analyser(chemin, sujet(ident, statut))
    mem.fichiers["memory/journal/2026-12.md"] = memoire.analyser("memory/journal/2026-12.md", journal(*entrees))
    return mem


def lots(clos: int, ouverts: int = 0) -> dict[str, str]:
    """`clos` lots faits, puis `ouverts` lots ouverts, numérotés à la suite."""
    return {f"L-{n:04d}": "fait" if n <= clos else "ouvert" for n in range(1, clos + ouverts + 1)}


def ids(mem: memoire.Memoire) -> list[str]:
    return [e.id for e in memoire.lots_clos_depuis_la_revue_de_cap(mem)]


class TestCompte(unittest.TestCase):
    def test_sans_revue_au_journal_tous_les_lots_clos_comptent(self):
        mem = memoire_avec(lots(3, ouverts=1), ("J-2026-12-01-A", "ref : L-0002"))
        self.assertEqual(ids(mem), ["L-0001", "L-0002", "L-0003"])
        self.assertEqual(memoire.lots_de_la_revue_de_cap(mem), {False: 0, True: 0})

    def test_les_lots_clos_au_dela_de_la_derniere_revue_comptent(self):
        mem = memoire_avec(lots(5), ("J-2026-12-01-A", "ref : L-0002 · revue-de-cap : L-0002"))
        self.assertEqual(ids(mem), ["L-0003", "L-0004", "L-0005"])

    def test_la_revue_qui_nomme_le_plus_haut_lot_fait_foi(self):
        mem = memoire_avec(lots(5), ("J-2026-12-01-A", "revue-de-cap : L-0004"),
                           ("J-2026-12-02-A", "revue-de-cap : L-0001"))
        self.assertEqual(ids(mem), ["L-0005"])

    def test_un_lot_ouvert_abandonne_ou_bascule_ne_compte_pas(self):
        mem = memoire_avec({"L-0001": "fait", "L-0002": "abandonné", "L-0003": "en cours", "L-0004": "ouvert"})
        chemin = "memory/backlog/L-0005.md"
        mem.fichiers[chemin] = memoire.analyser(chemin, sujet("L-0005", "fait").replace(
            " · ref : J-2026-10-30-B", " · ref : J-2026-10-30-B · basculée : 2026-10-11"))
        self.assertEqual(ids(mem), ["L-0001"])

    def test_le_champ_se_lit_en_anglais(self):
        mem = memoire_avec(lots(3), ("J-2026-12-01-A", "direction-review: L-0002"))
        self.assertEqual(ids(mem), ["L-0003"])

    def test_la_valeur_a_ecrire_est_le_plus_haut_lot_ouvert_ou_clos(self):
        self.assertEqual(memoire.valeur_de_revue_de_cap(memoire_avec(lots(2, ouverts=1))), "L-0003")
        self.assertIsNone(memoire.valeur_de_revue_de_cap(memoire_avec({})))


class TestRythme(unittest.TestCase):
    def rythme(self, garde_fous: dict):
        return config.Projet(Path("."), garde_fous=garde_fous).rythme_revue_de_cap()

    def test_le_rythme_des_garde_fous_et_sa_valeur_par_defaut(self):
        self.assertEqual(config.RYTHME_REVUE_DE_CAP, 5)
        self.assertEqual(self.rythme({}), 5)
        self.assertEqual(self.rythme({"direction_review": {"every_batches": 3}}), 3)
        self.assertEqual(self.rythme({"direction_review": {"every_batches": "souvent"}}), 5)
        self.assertEqual(self.rythme({"direction_review": {"every_batches": float("nan")}}), 0)

    def test_le_gabarit_pose_le_rythme_par_defaut_dans_les_deux_langues(self):
        for nom in ("guardrails.toml", "guardrails.en.toml"):
            gabarit = tomllib.loads((MOTEUR / "socle/templates" / nom).read_text())
            self.assertEqual(gabarit["direction_review"]["every_batches"], config.RYTHME_REVUE_DE_CAP, nom)

    def test_le_cliquet_refuse_le_rythme_releve_et_laisse_le_baisser(self):
        self.assertEqual(assouplissements({}, {"direction_review": {"every_batches": 5}}), [])
        self.assertEqual(assouplissements({}, {"direction_review": {"every_batches": 3}}), [])
        self.assertEqual(assouplissements({}, {"direction_review": {"every_batches": 8}}),
                         [("direction_review.every_batches", "5 → 8")])


class TestDue(unittest.TestCase):
    def due(self, mem: memoire.Memoire, rythme: int | None = None) -> str | None:
        garde_fous = {"direction_review": {"every_batches": rythme}} if rythme is not None else {}
        return etat.revue_de_cap_due(config.Projet(Path("."), garde_fous=garde_fous), mem)

    def test_due_au_n_ieme_lot_clos_depuis_la_derniere_et_pas_avant(self):
        revue = ("J-2026-12-01-A", "revue-de-cap : L-0002")
        self.assertIsNone(self.due(memoire_avec(lots(6), revue)))
        ligne = self.due(memoire_avec(lots(7), revue))
        self.assertIn("revue de cap due : 5 lot(s) clos depuis la dernière, tenue à L-0002", ligne)
        self.assertIn("rythme : 5, `[direction_review] every_batches`", ligne)
        self.assertIn(f"le skill `{SKILL}`", ligne)

    def test_le_rythme_se_regle(self):
        revue = ("J-2026-12-01-A", "revue-de-cap : L-0002")
        self.assertIsNone(self.due(memoire_avec(lots(3), revue), rythme=2))
        self.assertIn("2 lot(s) clos", self.due(memoire_avec(lots(4), revue), rythme=2))

    def test_sans_revue_au_journal_la_premiere_est_due_au_n_ieme_lot_clos(self):
        self.assertIsNone(self.due(memoire_avec(lots(4, ouverts=3))))
        self.assertIn("revue de cap due : 5 lot(s) clos, et aucune au journal", self.due(memoire_avec(lots(5))))

    def test_sans_lot_clos_rien_meme_au_rythme_le_plus_strict(self):
        self.assertIsNone(self.due(memoire_avec(lots(0, ouverts=2)), rythme=0))
        self.assertIn("1 lot(s) clos", self.due(memoire_avec(lots(1)), rythme=0))

    def test_le_skill_que_nomme_l_etat_est_un_skill_du_produit(self):
        self.assertIn(SKILL, DU_SOCLE)


class TestProjetInstalle(unittest.TestCase):
    """Dans un projet installé : le skill posé, l'état, le dossier."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-cap-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.racine, check=True)
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        self.backlog = self.racine / "memory/backlog"
        self.backlog.mkdir(parents=True, exist_ok=True)

    def poser_lots(self, n: int):
        for ident, statut in lots(n).items():
            (self.backlog / f"{ident}-essai.md").write_text(sujet(ident, statut))

    def poser_revue(self, lot: str):
        chemin = self.racine / "memory/journal/2026-12.md"
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(journal(("J-2026-12-01-A", f"ref : {lot} · revue-de-cap : {lot}")))

    def commiter(self):
        for cmd in (["add", "-A"], ["-c", "user.name=essai", "-c", "user.email=essai@example.org", "commit", "-q",
                                    "--no-verify", "-m", "essai"]):
            subprocess.run(["git", *cmd], cwd=self.racine, check=True)

    def test_l_installeur_pose_le_skill_dans_les_deux_langues(self):
        for lg, debut in (("fr", "description: Tenir la revue de cap"),
                          ("en", "description: Hold the project's direction review")):
            installeur.poser_skills(self.racine, lg)
            texte = (self.racine / installeur.SKILLS / SKILL / "SKILL.md").read_text()
            self.assertTrue(texte.startswith(f"---\nname: {SKILL}\n{debut}"), lg)
            self.assertIn("python3 .socle/socle direction", texte, lg)

    def test_l_etat_dit_la_revue_due_au_cinquieme_lot_clos(self):
        self.poser_lots(4)
        self.assertNotIn("revue de cap due", etat.calculer(config.Projet.charger(self.racine)))
        self.poser_lots(5)
        self.assertIn("revue de cap due : 5 lot(s) clos, et aucune au journal",
                      etat.calculer(config.Projet.charger(self.racine)))
        self.poser_revue("L-0005")
        self.assertNotIn("revue de cap due", etat.calculer(config.Projet.charger(self.racine)))

    def test_le_dossier_de_la_premiere_revue(self):
        self.poser_lots(2)
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("Première revue : aucune entrée du journal ne porte le champ `revue-de-cap`", texte)
        self.assertIn("Lots clos depuis : 2 — L-0001, L-0002.", texte)
        self.assertIn("`AGENTS.md`, sa partie qui précède la section du socle", texte)
        self.assertIn("`revue-de-cap : L-0002`", texte)
        self.assertIn("Au plus trois suggestions", texte)

    def test_le_dossier_nomme_la_derniere_revue_et_le_commit_qui_l_a_ecrite(self):
        self.poser_lots(3)
        self.poser_revue("L-0002")
        self.commiter()
        tete = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.racine, capture_output=True, text=True,
                              check=True).stdout.strip()
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn(f"Depuis la dernière revue de cap, J-2026-12-01-A « L'entrée J-2026-12-01-A », tenue à "
                      f"L-0002 ; le commit qui l'a écrite : {tete[:10]}.", texte)
        self.assertIn("Lots clos depuis : 1 — L-0003.", texte)
        self.assertIn(f"--date=short {tete[:10]}..HEAD -- <dossier>", texte)

    def test_derniere_revue_et_commit_de_l_entree(self):
        self.assertIsNone(direction.derniere_revue(config.Projet.charger(self.racine),
                                                   memoire.Memoire.charger(self.racine)))
        self.poser_lots(3)
        self.poser_revue("L-0002")
        projet = config.Projet.charger(self.racine)
        revue = direction.derniere_revue(projet, memoire.Memoire.charger(self.racine))
        self.assertEqual((revue.entree.id, revue.lots, revue.commit), ("J-2026-12-01-A", "L-0002", None))
        self.commiter()
        tete = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.racine, capture_output=True, text=True,
                              check=True).stdout.strip()
        self.assertEqual(direction.commit_de_l_entree(self.racine, revue.entree), tete)

    def test_sources_du_but_ce_qui_existe(self):
        projet = config.Projet.charger(self.racine)
        (self.racine / "memory/archives").mkdir(parents=True, exist_ok=True)
        (self.racine / "memory/archives/cadrage.md").write_text("# Cadrage\n")
        (self.backlog / "JA-0001-essai.md").write_text(sujet("JA-0001", apres="B-0001"))
        (self.backlog / "B-0001-essai.md").write_text(sujet("B-0001"))
        sources = direction.sources_du_but(projet, memoire.Memoire.charger(self.racine))
        self.assertIn("`AGENTS.md`, sa partie qui précède la section du socle", sources)
        self.assertIn("le jalon ouvert JA-0001 — Le sujet JA-0001", sources)
        self.assertIn("`memory/archives/cadrage.md`", sources)

    def test_la_commande_imprime_le_dossier(self):
        from socle import cli

        self.poser_lots(1)
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = cli.cmd_direction(argparse.Namespace(root=str(self.racine)))
        self.assertEqual(code, 0)
        self.assertIn("# Le dossier de la revue de cap", sortie.getvalue())

    def test_le_dossier_dit_le_commit_introuvable(self):
        self.poser_lots(3)
        self.poser_revue("L-0002")
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("le commit qui l'a écrite : introuvable", texte)


if __name__ == "__main__":
    unittest.main()
