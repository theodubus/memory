"""ADR-0117 (T-0214) : `socle close` clôt une entrée du backlog en un
geste, son statut, sa référence et son rangement, sans rien cocher ; la
valeur `ce commit` du champ `ref` désigne le commit qui la clôt, que
l'historique de son fichier retrouve."""

import contextlib
import io
import os
import unittest
from argparse import Namespace

from socle import archive as archivage, cli, config, context as contexte, memory as memoire, verification
from socle import selftest as autotest
from tests.test_format_3 import Format3, git

# L'un des plus longs modules de la suite (52 s de calcul
# mesurées le 22 décembre) : il se met de côté pendant les étapes rapides
# (T-0348, D-0348), et la CI, qui le lance sans `SOCLE_RAPIDE`, le joue à
# chaque push.
ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))

TACHE = """
## T-0001 — Écrire triple et son test

> statut : en cours · origine : fichier:calc.py · besoin : B-0001{champs}

Pour l'essai.

## Fait quand

{criteres}
"""


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class Cloture(Format3):
    """Le projet du format 3 : B-0001 ouvert, B-0002 clos et rangé ; plus
    T-0001, la tâche de B-0001, commitée."""

    criteres = "- [x] triple existe\n- [x] son test passe"
    champs = ""

    def setUp(self):
        super().setUp()
        autotest.ajouter_sujet(self.racine, TACHE.format(criteres=self.criteres, champs=self.champs))
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "la tâche", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.ouverte = self.racine / "memory/backlog/T-0001-ecrire-triple-et-son-test.md"
        self.close = self.racine / "memory/backlog/closed/T-0001-ecrire-triple-et-son-test.md"

    def constats_de_cloture(self) -> list[str]:
        """Les erreurs des contrôles qui jugent une entrée close."""
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="git", base=self.base)
        return [c.message for c in contexte.executer(ctx, archivage.CONTROLES_DE_CLOTURE).erreurs()]


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestUneTacheCochee(Cloture):
    def test_se_clot_reference_et_rangee_en_une_commande(self):
        code, sortie = self.socle("close", "T-0001")
        self.assertEqual(code, 0, sortie)
        self.assertIn("`T-0001` clos « fait », ref : ce commit", sortie)
        self.assertFalse(self.ouverte.exists())
        texte = self.close.read_text()
        self.assertIn("> statut : fait · origine : fichier:calc.py · besoin : B-0001 · ref : ce commit\n", texte)
        # Les cases restent comme l'agent les a cochées.
        self.assertIn("- [x] triple existe\n- [x] son test passe", texte)
        # Le déplacement est dans l'index, comme celui de `socle archive`.
        self.assertIn("memory/backlog/closed/T-0001-ecrire-triple-et-son-test.md",
                      git(self.racine, "diff", "--cached", "--name-only"))
        self.assertEqual(self.constats_de_cloture(), [])
        self.assertEqual(self.erreurs(), [])

    def test_show_resout_ce_commit_par_l_historique_du_fichier(self):
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        code, sortie = self.socle("show", "T-0001")
        self.assertIn("--- ref « ce commit » : pas encore commité, le commit à venir ---", sortie)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "triple, et sa tâche close", "--no-verify")
        # Un commit d'après qui touche la ligne ne change pas le commit qui clôt.
        self.close.write_text(self.close.read_text().replace("> statut : fait", "> statut : fait · pour : humain"))
        git(self.racine, "commit", "-qam", "plus tard", "--no-verify")
        court = git(self.racine, "rev-parse", "--short", "HEAD~1").strip()
        code, sortie = self.socle("show", "T-0001")
        self.assertEqual(code, 0, sortie)
        self.assertIn(f"--- ref « ce commit » : {court} triple, et sa tâche close ---", sortie)

    def test_commit_qui_clot_rien_avant_le_commit_puis_lui(self):
        self.assertIsNone(archivage.commit_qui_clot(self.racine, memoire.Memoire.charger(self.racine).entree("T-0001")))
        with contextlib.redirect_stdout(io.StringIO()) as sortie:
            self.assertEqual(archivage.cloturer(config.Projet.charger(self.racine), "T-0001"), 0)
        self.assertIn("Ensuite : le commiter avec le travail qui le fait", sortie.getvalue())
        e = memoire.Memoire.charger(self.racine).entree("T-0001")
        self.assertIsNone(archivage.commit_qui_clot(self.racine, e))
        git(self.racine, "commit", "-qm", "T-0001 close", "--no-verify")
        self.assertEqual(archivage.commit_qui_clot(self.racine, e),
                         git(self.racine, "rev-parse", "--short", "HEAD").strip() + " T-0001 close")

    def test_la_commande_est_celle_de_l_agent(self):
        """`cli.cmd_close`, rangée parmi les commandes de l'agent, `--ref` facultatif."""
        args = cli.analyseur()[0].parse_args(["close", "T-0001"])
        self.assertIs(args.f, cli.cmd_close)
        self.assertIsNone(args.ref)
        self.assertIn("close", cli.GROUPES["pour l'agent"])
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli.cmd_close(Namespace(root=str(self.racine), id="T-0099", ref=None)), 1)

    def test_une_ref_donnee_remplace_ce_commit(self):
        code, sortie = self.socle("close", "T-0001", "--ref", "fichier:calc.py")
        self.assertEqual(code, 0, sortie)
        self.assertIn("· besoin : B-0001 · ref : fichier:calc.py\n", self.close.read_text())
        self.assertEqual(self.constats_de_cloture(), [])

    def test_puis_son_besoin_se_clot_de_meme(self):
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        code, sortie = self.socle("close", "B-0001")
        self.assertEqual(code, 0, sortie)
        self.assertTrue(next((self.racine / "memory/backlog/closed").glob("B-0001-*.md")).is_file())
        self.assertEqual(self.constats_de_cloture(), [])


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestUneRefDejaPortee(Cloture):
    champs = " · ref : fichier:calc.py"

    def test_la_reference_s_ajoute_a_celle_qu_elle_porte(self):
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        self.assertIn("· besoin : B-0001 · ref : fichier:calc.py, ce commit\n", self.close.read_text())

    def test_une_reference_deja_portee_ne_se_double_pas(self):
        self.assertEqual(self.socle("close", "T-0001", "--ref", "fichier:calc.py")[0], 0)
        self.assertIn("· besoin : B-0001 · ref : fichier:calc.py\n", self.close.read_text())


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestUneCaseVide(Cloture):
    criteres = "- [x] triple existe\n- [ ] le guide le dit"

    def test_refuse_et_ne_change_rien(self):
        avant = self.ouverte.read_text()
        code, sortie = self.socle("close", "T-0001")
        self.assertEqual(code, 1)
        self.assertIn("`T-0001` ne se clôt pas, rien n'est changé ; les contrôles du backlog le refuseraient clos :",
                      sortie)
        self.assertIn("non coché : le guide le dit", sortie)
        self.assertEqual(self.ouverte.read_text(), avant)
        self.assertFalse(self.close.exists())
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestUnFichierDejaALaPlace(Cloture):
    criteres = "- [x] triple existe\n- [ ] le guide le dit"

    def test_ni_ecrase_ni_perdu(self):
        """La revue de L-0053 : un fichier non suivi déjà à la place où
        l'entrée se range (une copie, une fusion) n'est ni écrasé, ni
        effacé par la remise d'un refus."""
        self.close.parent.mkdir(parents=True, exist_ok=True)
        self.close.write_text("une copie que git ne suit pas\n")
        avant = self.ouverte.read_text()
        code, sortie = self.socle("close", "T-0001")
        self.assertEqual(code, 1)
        self.assertIn("`T-0001` ne se clôt pas : `memory/backlog/closed/T-0001-ecrire-triple-et-son-test.md` existe "
                      "déjà, à la place où elle se range", sortie)
        self.assertEqual(self.close.read_text(), "une copie que git ne suit pas\n")
        self.assertEqual(self.ouverte.read_text(), avant)


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestLeSkillDuLot(unittest.TestCase):
    def test_la_cloture_du_lot_range_encore_les_consignes_levees(self):
        """La revue de L-0053 : `socle close` ne range pas les consignes
        levées ; la clôture du lot garde `socle archive`, qui les range."""
        from socle.templates import DOSSIER

        for lg, attendu in (("SKILL.md", "`python3 .socle/socle archive` range les consignes levées"),
                            ("SKILL.en.md", "`python3 .socle/socle archive` files the lifted directives")):
            texte = (DOSSIER / "skills/socle-batch" / lg).read_text(encoding="utf-8")
            self.assertIn(attendu, " ".join(texte.split()), lg)


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestLesRefus(Cloture):
    def test_un_besoin_dont_une_tache_reste_ouverte(self):
        code, sortie = self.socle("close", "B-0001")
        self.assertEqual(code, 1)
        self.assertIn("`B-0001` est clos (« fait ») avec une tâche ouverte : T-0001", sortie)
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")

    def test_une_entree_deja_close_hors_du_backlog_ou_inconnue(self):
        for ident, attendu in (("B-0002", "`B-0002` est déjà clos (« fait »)"),
                               ("ADR-0001", "`ADR-0001` n'est pas une entrée du backlog"),
                               ("T-0099", "T-0099 : aucune entrée de ce nom dans la mémoire")):
            code, sortie = self.socle("close", ident)
            self.assertEqual(code, 1, ident)
            self.assertIn(attendu, sortie)


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestUnBesoinSansTache(Format3):
    """ADR-0119 (T-0227) : un besoin qui n'a jamais eu de tâche, une attente
    levée ou un besoin pour l'humain, se clôt « fait » en un geste sur sa
    section « Satisfait quand » cochée ; sans case, une case vide, ou ses
    tâches toutes abandonnées, il reste refusé."""

    def besoin(self, meta: str = "", section: str = ""):
        """B-0001 du projet du format 3, sans tâche, commité."""
        b = next((self.racine / "memory/backlog").glob("B-0001-*.md"))
        b.write_text(b.read_text().replace("> statut : ouvert", "> statut : " + (meta or "ouvert"), 1) + section)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "le besoin", "--no-verify")

    def refus(self, attendu: str):
        code, sortie = self.socle("close", "B-0001")
        self.assertEqual(code, 1, sortie)
        self.assertIn(attendu, sortie)
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")

    def test_pour_l_humain_ses_cases_cochees_se_clot_en_un_geste(self):
        self.besoin("ouvert · pour : humain", "\n## Satisfait quand\n\n- [x] le contrat est signé\n")
        code, sortie = self.socle("close", "B-0001")
        self.assertEqual(code, 0, sortie)
        self.assertIn("`B-0001` clos « fait », ref : ce commit", sortie)
        self.assertTrue(list((self.racine / "memory/backlog/closed").glob("B-0001-*.md")))

    def test_une_attente_bloquee_ses_cases_cochees_se_clot_de_meme(self):
        self.besoin("bloqué", "\n## Satisfait quand\n\n- [x] le contrat est signé\n")
        code, sortie = self.socle("close", "B-0001")
        self.assertEqual(code, 0, sortie)

    def test_sans_case_il_est_refuse(self):
        self.refus("`B-0001` est fait sans tâche ni case")

    def test_une_case_vide_est_refusee(self):
        self.besoin(section="\n## Satisfait quand\n\n- [x] le contrat est signé\n- [ ] il est payé\n")
        self.refus("non coché : il est payé")

    def test_ses_taches_toutes_abandonnees_il_est_refuse(self):
        self.besoin(section="\n## Satisfait quand\n\n- [x] le contrat est signé\n")
        autotest.ajouter_sujet(self.racine, TACHE.format(criteres="- [ ] triple existe", champs="")
                               .replace("> statut : en cours", "> statut : abandonné · ref : fichier:calc.py"))
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "la tâche abandonnée", "--no-verify")
        self.refus("`B-0001` est fait sans tâche faite : un besoin qui a eu des tâches")


LOT = """
## L-0001 — Le lot du triple

> statut : ouvert · origine : fichier:calc.py · après : T-0001

Pour l'essai.
"""


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestLUtilisationDUnLot(Cloture):
    """ADR-0120 (T-0232, B-0389) : `socle start` passe une entrée du backlog
    en cours, `socle close` la clôt ; l'un et l'autre inscrivent sur sa ligne
    l'utilisation de chaque fenêtre, qu'ils exigent d'un lot, et la clôture
    d'un lot imprime son coût."""

    def setUp(self):
        super().setUp()
        autotest.ajouter_sujet(self.racine, LOT)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "le lot", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.lot = self.racine / "memory/backlog/L-0001-le-lot-du-triple.md"
        self.lot_clos = self.racine / "memory/backlog/closed/L-0001-le-lot-du-triple.md"

    def test_un_lot_demarre_et_se_clot_avec_l_utilisation_de_chaque_fenetre(self):
        avant = self.lot.read_text()
        code, sortie = self.socle("start", "L-0001")
        self.assertEqual(code, 1)
        self.assertIn("`L-0001` est un lot : `socle start` exige l'utilisation de chaque fenêtre, `--usage <cinq "
                      "heures>,<semaine>` (en %), ou `--usage unknown`", sortie)
        self.assertEqual(self.lot.read_text(), avant)
        code, sortie = self.socle("start", "L-0001", "--usage", "26,40")
        self.assertEqual(code, 0, sortie)
        self.assertIn("`L-0001` en cours, utilisation au départ : 26 %, 40 %", sortie)
        self.assertIn("> statut : en cours · origine : fichier:calc.py · après : T-0001 · utilisation-début : 26 %, "
                      "40 %\n", self.lot.read_text())
        code, sortie = self.socle("start", "L-0001", "--usage", "27,40")
        self.assertEqual(code, 1)
        self.assertIn("`L-0001` est déjà en cours", sortie)
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        code, sortie = self.socle("close", "L-0001")
        self.assertEqual(code, 1)
        self.assertIn("`L-0001` est un lot : `socle close` exige l'utilisation de chaque fenêtre", sortie)
        self.assertTrue(self.lot.is_file())
        code, sortie = self.socle("close", "L-0001", "--usage", "44 %, 45 %")
        self.assertEqual(code, 0, sortie)
        self.assertIn("coût de `L-0001` : cinq heures +18 points (26 % → 44 %), semaine +5 points (40 % → 45 %) — "
                      "pour l'entrée du journal de la clôture", sortie)
        self.assertIn("> statut : fait · origine : fichier:calc.py · après : T-0001 · utilisation-début : 26 %, 40 % · "
                      "ref : ce commit · utilisation-fin : 44 %, 45 %\n", self.lot_clos.read_text())
        self.assertEqual(self.constats_de_cloture(), [])
        self.assertEqual(self.erreurs(), [])

    def test_une_utilisation_inconnue_se_dit_et_le_cout_aussi(self):
        self.assertEqual(self.socle("start", "L-0001", "--usage", "unknown")[0], 0)
        self.assertIn("· utilisation-début : inconnue\n", self.lot.read_text())
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        code, sortie = self.socle("close", "L-0001", "--usage", "44,45")
        self.assertEqual(code, 0, sortie)
        self.assertIn("coût de `L-0001` : inconnu, faute de l'utilisation de chaque fenêtre", sortie)
        self.assertEqual(self.erreurs(), [])

    def test_deux_remises_a_zero_differentes_donnent_un_cout_inconnu(self):
        """T-0256 (B-0417) : chez chess, un lot mené sur plusieurs fenêtres de
        cinq heures notait « +57 points » ; `start` et `close` notent la remise
        à zéro de chaque fenêtre, et deux remises différentes font un coût
        inconnu, même quand l'écart est positif."""
        code, sortie = self.socle("start", "L-0001", "--usage", "10@2026-12-06T17:30:00Z,40@1796760000")
        self.assertEqual(code, 0, sortie)
        self.assertIn("· utilisation-début : 10 % @ 2026-12-06T17:30:00Z, 40 % @ 2026-12-08T20:00:00Z\n",
                      self.lot.read_text())
        self.assertEqual(self.socle("close", "T-0001")[0], 0)
        code, sortie = self.socle("close", "L-0001", "--usage", "30@2026-12-06T22:30:00Z,45@2026-12-08T20:00:00Z")
        self.assertEqual(code, 0, sortie)
        self.assertIn("coût de `L-0001` : cinq heures inconnu, le lot courant sur deux fenêtres (10 % → 30 %), qui ne "
                      "compte pas, semaine +5 points (40 % → 45 %)", sortie)
        self.assertIn("· utilisation-fin : 30 % @ 2026-12-06T22:30:00Z, 45 % @ 2026-12-08T20:00:00Z\n",
                      self.lot_clos.read_text())
        self.assertEqual(self.erreurs(), [])
        code, sortie = self.socle("start", "B-0001", "--usage", "10@hier,40")
        self.assertEqual(code, 1)
        self.assertIn("chacun peut porter sa remise à zéro (`26@1764370800,40@2026-12-01T08:00:00Z`)", sortie)

    def test_une_autre_entree_l_accepte_sans_l_exiger(self):
        code, sortie = self.socle("start", "B-0001")
        self.assertEqual(code, 0, sortie)
        self.assertEqual(sortie.splitlines()[0], "`B-0001` en cours")
        self.assertIn("# B-0001", next((self.racine / "memory/backlog").glob("B-0001-*.md")).read_text())
        self.assertIn("> statut : en cours", next((self.racine / "memory/backlog").glob("B-0001-*.md")).read_text())
        code, sortie = self.socle("close", "T-0001", "--usage", "30,41")
        self.assertEqual(code, 0, sortie)
        self.assertIn("· utilisation-fin : 30 %, 41 %\n", self.close.read_text())

    def test_ses_refus(self):
        for args, attendu in ((("start", "B-0002", "--usage", "1,2"), "`B-0002` est déjà clos (« fait »)"),
                              (("start", "ADR-0001"), "`ADR-0001` n'est pas une entrée du backlog : `socle start` ne "
                                                      "démarre que le backlog"),
                              (("start", "T-0099"), "T-0099 : aucune entrée de ce nom dans la mémoire"),
                              (("start", "L-0001", "--usage", "26"), "--usage 26 : deux pourcentages, les cinq heures "
                                                                     "puis la semaine (`26,40`), ou `unknown`"),
                              (("close", "L-0001", "--usage", "26,140"), "--usage 26,140 : deux pourcentages")):
            with self.subTest(args=args):
                code, sortie = self.socle(*args)
                self.assertEqual(code, 1)
                self.assertIn(attendu, sortie)
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")

    def test_la_commande_est_celle_de_l_agent(self):
        args = cli.analyseur()[0].parse_args(["start", "L-0001", "--usage", "26,40"])
        self.assertIs(args.f, cli.cmd_start)
        self.assertEqual(args.usage, "26,40")
        self.assertIn("start", cli.GROUPES["pour l'agent"])
        self.assertIsNone(cli.analyseur()[0].parse_args(["close", "T-0001"]).usage)
        # Les fonctions du moteur, sous les commandes.
        projet = config.Projet.charger(self.racine)
        self.assertEqual(archivage.commencer(projet, "L-0001", "unknown"), "inconnue")
        with self.assertRaises(archivage.DemarrageRefuse):
            archivage.commencer(projet, "L-0001", "26,40")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(archivage.demarrer(projet, "B-0001"), 0)
        self.assertEqual(archivage.clore(projet, "T-0001", usage="30,41")[2], "ce commit")
        with self.assertRaises(archivage.ClotureRefusee):
            archivage.clore(projet, "L-0001")


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestCeCommit(unittest.TestCase):
    def entree(self, ref: str) -> memoire.Entree:
        texte = f"<!-- socle: couche=backlog zone=publique -->\n# T-0001 — Essai\n\n> statut : fait · ref : {ref}\n"
        return memoire.analyser("memory/backlog/closed/T-0001-essai.md", texte).entrees[0]

    def test_seule_parmi_d_autres_dans_les_deux_langues(self):
        self.assertEqual(memoire.ref_ce_commit(self.entree("ce commit")), "ce commit")
        self.assertEqual(memoire.ref_ce_commit(self.entree("D-0001, Ce commit")), "Ce commit")
        self.assertEqual(memoire.ref_ce_commit(self.entree("this commit")), "this commit")

    def test_une_autre_reference_n_est_pas_ce_commit(self):
        self.assertIsNone(memoire.ref_ce_commit(self.entree("commit:abc1234")))
        self.assertIsNone(memoire.ref_ce_commit(self.entree("le prochain commit")))


if __name__ == "__main__":
    unittest.main()
