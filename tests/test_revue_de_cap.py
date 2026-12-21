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
from tests.test_ordre import memoire_de, sujet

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


class ProjetInstalle(unittest.TestCase):
    """Un projet installé, ses lots et sa revue posés à la demande."""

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


class TestProjetInstalle(ProjetInstalle):
    """Dans un projet installé : le skill posé, l'état, le dossier."""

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

    def test_dans_un_clone_superficiel_la_limite_n_est_pas_le_commit_de_l_entree(self):
        """Relevé par la revue de L-0093 : la limite d'un clone superficiel
        montre tout son arbre comme ajouté, et `git log -G` la rendait pour
        le commit qui a écrit l'entrée ; le dossier la prenait sans le dire."""
        self.poser_lots(1)
        self.poser_revue("L-0001")
        self.commiter()
        for n in (1, 2):
            (self.backlog / f"B-000{n}-essai.md").write_text(sujet(f"B-000{n}"))
            self.commiter()
        clone = Path(tempfile.mkdtemp(prefix="socle-cap-clone-")) / "c"
        self.addCleanup(shutil.rmtree, clone.parent, ignore_errors=True)
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{self.racine}", str(clone)], check=True,
                       capture_output=True)
        self.assertEqual(direction.limites_superficielles(self.racine), set())
        self.assertEqual(len(direction.limites_superficielles(clone)), 1)
        revue = direction.derniere_revue(config.Projet.charger(clone), memoire.Memoire.charger(clone))
        self.assertEqual(revue.entree.id, "J-2026-12-01-A")
        self.assertIsNone(revue.commit)
        self.assertIn("le commit qui l'a écrite : introuvable", direction.dossier(config.Projet.charger(clone)))

    def test_le_dossier_dit_le_commit_introuvable(self):
        self.poser_lots(3)
        self.poser_revue("L-0002")
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("le commit qui l'a écrite : introuvable", texte)


class TestPartCalculee(unittest.TestCase):
    """T-0326 : la part calculée, une mesure par test, entre la mémoire du
    commit de la dernière revue (`avant`) et celle d'aujourd'hui."""

    def part(self, avant: list[str], apres: list[str]) -> direction.Part:
        return direction.part_calculee(memoire_de(*avant), memoire_de(*apres))

    def test_entrees_ouvertes_et_closes_par_forme(self):
        p = self.part([sujet("B-0001"), sujet("T-0001", besoin="B-0001"), sujet("T-0003", "fait", besoin="B-0001")],
                      [sujet("B-0001", "fait"), sujet("T-0001", "fait", besoin="B-0001"),
                       sujet("T-0003", "fait", besoin="B-0001"), sujet("B-0002"),
                       sujet("T-0002", "abandonné", besoin="B-0002"), sujet("L-0001", "fait", apres="T-0001")])
        self.assertEqual(p.ouvertes, {"B": ["B-0002"], "T": ["T-0002"], "L": ["L-0001"], "JA": []})
        # T-0003, close avant la revue, ne compte pas.
        self.assertEqual(p.faites, {"B": ["B-0001"], "T": ["T-0001"], "L": ["L-0001"], "JA": []})
        self.assertEqual(p.abandonnees, {"B": [], "T": ["T-0002"], "L": [], "JA": []})

    def test_besoins_rouverts(self):
        p = self.part([sujet("B-0001", "fait"), sujet("B-0002", "fait"), sujet("B-0003")],
                      [sujet("B-0001"), sujet("B-0002", "fait"), sujet("B-0003"), sujet("B-0004")])
        self.assertEqual(p.rouverts, ["B-0001"])

    def test_lots_repousses(self):
        p = self.part([sujet("L-0001"), sujet("L-0002", "en cours"), sujet("L-0003")],
                      [sujet("L-0001"), sujet("L-0002", "en cours"), sujet("L-0003", "fait"), sujet("L-0004")])
        self.assertEqual(p.lots_repousses, ["L-0001", "L-0002"])

    def test_taches_passees_d_un_lot_a_un_autre(self):
        taches = [sujet("B-0001"), sujet("T-0001", besoin="B-0001"), sujet("T-0002", besoin="B-0001")]
        p = self.part(taches + [sujet("L-0001", apres="T-0001, T-0002")],
                      taches + [sujet("L-0001", apres="T-0002"), sujet("L-0002", apres="T-0001")])
        self.assertEqual(p.taches_deplacees, [("T-0001", "L-0001", "L-0002")])

    def test_la_reserve_qui_grossit(self):
        jalon = sujet("JA-0001", apres="B-0001")
        p = self.part([jalon, sujet("B-0001"), sujet("B-0002")],
                      [jalon, sujet("B-0001"), sujet("B-0002"), sujet("B-0003"), sujet("B-0004")])
        self.assertEqual((p.reserve_avant, p.reserve_apres), (["B-0002"], ["B-0002", "B-0003", "B-0004"]))
        self.assertEqual((p.entres_en_reserve, p.sortis_de_reserve), (["B-0003", "B-0004"], []))

    def test_les_lignes_de_la_part_comptent_et_plafonnent_les_identifiants(self):
        besoins = [sujet(f"B-{n:04d}") for n in range(1, 13)]
        lignes = direction.lignes_de_la_part(self.part([], besoins))
        self.assertIn("- entrées ouvertes : 12 (besoins 12)", lignes)
        self.assertIn("- entrées closes : 0 faites, 0 abandonnées", lignes)
        self.assertIn("- la réserve : 0 besoin(s) alors, 12 aujourd'hui ; entrés : 12 — B-0001, B-0002, B-0003, "
                      "B-0004, B-0005, B-0006, B-0007, B-0008, B-0009, B-0010, et 2 autre(s) ; sortis : 0", lignes)


class TestLeDossierPorteLaPart(ProjetInstalle):
    def test_le_dossier_porte_la_part_depuis_le_commit_de_la_derniere_revue(self):
        self.poser_lots(2)
        (self.backlog / "B-0001-essai.md").write_text(sujet("B-0001", "fait"))
        self.poser_revue("L-0002")
        self.commiter()
        (self.backlog / "B-0001-essai.md").write_text(sujet("B-0001"))
        (self.backlog / "B-0002-essai.md").write_text(sujet("B-0002"))
        (self.backlog / "L-0003-essai.md").write_text(sujet("L-0003", "fait"))
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("## La part calculée", texte)
        self.assertIn("comparé à celui du commit de la dernière revue", texte)
        self.assertIn("- entrées ouvertes : 2 (besoins 1, lots 1)", texte)
        self.assertIn("- entrées closes : 1 (lots 1) faites, 0 abandonnées", texte)
        self.assertIn("- besoins rouverts, clos alors et ouverts aujourd'hui : 1 — B-0001", texte)
        self.assertIn("- la réserve : 0 besoin(s) alors, 2 aujourd'hui ; entrés : 2 — B-0001, B-0002", texte)

    def test_la_premiere_revue_compare_a_une_memoire_vide(self):
        self.poser_lots(2)
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("comparé à une mémoire vide : c'est la première revue", texte)
        self.assertIn("- entrées ouvertes : 2 (lots 2)", texte)

    def test_le_commit_introuvable_compare_a_une_memoire_vide_et_le_dit(self):
        self.poser_lots(2)
        self.poser_revue("L-0001")
        texte = direction.dossier(config.Projet.charger(self.racine))
        self.assertIn("comparé à une mémoire vide : le commit de la dernière revue est introuvable", texte)


if __name__ == "__main__":
    unittest.main()
