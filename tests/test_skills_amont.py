"""En mode amont, les copies des skills du socle et les tests de leur texte
suivent leur gabarit sans validation de l'humain (B-0353, ADR-0110) ; en
mode projet, rien ne change."""

import contextlib
import io
import os
import re
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import (checks_ratchet as controles_cliquet, checks_tests as controles_tests, config,
                   context as contexte, installer as installeur)
from socle.report import Rapport
from tests import depots_modeles

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
BATCH = "engine/socle/templates/skills/socle-batch/SKILL.md"
COPIE = ".claude/skills/socle-batch/SKILL.md"
PHRASE = "Un lot réunit ce qui se relit ensemble"
NOUVELLE = "Un lot rassemble ce qui se relit ensemble"
DU_MOTEUR = "Une phrase que le moteur imprime aussi."

TESTS = '''import re
import unittest
from pathlib import Path


def texte():
    gabarit = Path(__file__).resolve().parent.parent / "engine/socle/templates/skills/socle-batch/SKILL.md"
    return " ".join(gabarit.read_text(encoding="utf-8").split())


class TestTextes(unittest.TestCase):
    def test_le_skill_dit_ce_que_reunit_un_lot(self):
        """Le skill dit ce que réunit un lot, et pourquoi on le relit."""
        self.assertIn("Un lot réunit ce qui se relit ensemble", texte())

    def test_le_skill_dit_la_phrase_du_moteur(self):
        self.assertIn("Une phrase que le moteur imprime aussi.", texte())

    def test_le_skill_compte_ses_sections(self):
        self.assertEqual(texte().count("## "), 6)

    def test_le_skill_et_un_comportement(self):
        self.assertIn("Un lot réunit ce qui se relit ensemble", texte())
        self.assertEqual(len("abc"), 3)


class TestComportement(unittest.TestCase):
    def test_le_motif_ne_prend_pas_la_phrase(self):
        self.assertIsNone(re.search(r"^x$", "Un lot réunit ce qui se relit ensemble"))
'''


def git(cwd, *args):
    # Sans `CLAUDECODE` : un commit de ces tests est celui d'un humain.
    env = {**{k: v for k, v in os.environ.items() if k != "CLAUDECODE"}, "GIT_AUTHOR_NAME": "t",
           "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t",
           "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def changer(racine: Path, chemin: str, avant: str, apres: str):
    p = racine / chemin
    texte = p.read_text(encoding="utf-8")
    assert avant in texte, (chemin, avant)
    p.write_text(texte.replace(avant, apres, 1), encoding="utf-8")


class _Depot(unittest.TestCase):
    """Un dépôt d'essai installé et commité une fois ; chaque test travaille
    sur sa copie, jugée contre le commit d'installation."""

    MODE = config.MODE_AMONT
    modele: Path

    @classmethod
    def setUpClass(cls):
        racine = Path(tempfile.mkdtemp(prefix="socle-skills-amont-"))
        cls.modele = racine
        depots_modeles.initialiser(racine)
        (racine / "calc.py").write_text("X = 1\n")
        (racine / "tests").mkdir()
        (racine / "tests/__init__.py").write_text("")
        (racine / "tests/test_textes.py").write_text(TESTS, encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            if cls.MODE == config.MODE_AMONT:
                shutil.copytree(MOTEUR, racine / "engine", ignore=shutil.ignore_patterns("__pycache__"))
                # Une phrase du skill que le moteur imprime aussi.
                changer(racine, BATCH, "\n## ", f"\n{DU_MOTEUR}\n\n## ")
                with open(racine / "engine/socle/utils.py", "a", encoding="utf-8") as f:
                    # En deux littéraux concaténés, comme le moteur écrit ses messages.
                    f.write('\n_ESSAI = ("Une phrase que le moteur " "imprime aussi.")\n')
                installeur.installer(racine, "python", "@essai", mode=config.MODE_AMONT, source=racine / "engine")
            else:
                installeur.installer(racine, "python", "@essai", source=MOTEUR)
        cls.preparer(racine)
        git(racine, "add", "-A")
        git(racine, "commit", "-qm", "installation", "--no-verify")
        cls.sha = git(racine, "rev-parse", "HEAD").strip()

    @classmethod
    def preparer(cls, racine: Path):
        """Ce qu'une classe ajoute au dépôt d'essai avant son commit."""

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.modele, ignore_errors=True)

    def setUp(self):
        self.enterContext(unittest.mock.patch.dict(os.environ))
        os.environ.pop("CLAUDECODE", None)
        dossier = Path(tempfile.mkdtemp(prefix="socle-skills-amont-copie-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        self.racine = dossier / "depot"
        shutil.copytree(self.modele, self.racine, symlinks=True)

    def contexte(self):
        return contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.sha)

    def poser(self, gabarit: str = BATCH, copie: str = COPIE):
        """La copie que l'installeur du dépôt d'essai poserait : son gabarit
        tel quel (`installer.skills_du_socle`)."""
        (self.racine / copie).write_text((self.racine / gabarit).read_text(encoding="utf-8"), encoding="utf-8")

    def juger(self, controle) -> Rapport:
        r = Rapport()
        controle(self.contexte(), r)
        return r


class TestLesCopiesEnModeAmont(_Depot):
    """T-0184 : la copie d'un skill du socle identique à son gabarit passe
    sans demande ; toute autre écriture reste refusée."""

    def test_une_copie_remise_par_l_installeur_passe_sans_demande(self):
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        self.poser()
        self.assertIn(NOUVELLE, (self.racine / COPIE).read_text(encoding="utf-8"))
        r = self.juger(controles_cliquet.proteges)
        self.assertEqual([c.chemin for c in r.erreurs("protege.fichiers")], [])
        self.assertIn(f"copie identique à son gabarit `{BATCH}`, en mode amont", r.texte())

    def test_une_copie_qui_differe_de_son_gabarit_reste_refusee(self):
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        self.poser()
        changer(self.racine, COPIE, NOUVELLE, NOUVELLE + ", sauf ce que l'agent préfère")
        r = self.juger(controles_cliquet.proteges)
        self.assertEqual([c.chemin for c in r.erreurs("protege.fichiers")], [COPIE])
        self.assertIsNone(controles_cliquet.suit_son_gabarit(self.contexte(), COPIE))

    def test_une_copie_changee_sans_son_gabarit_reste_refusee(self):
        changer(self.racine, COPIE, PHRASE, NOUVELLE)
        r = self.juger(controles_cliquet.proteges)
        self.assertEqual([c.chemin for c in r.erreurs("protege.fichiers")], [COPIE])

    def test_une_copie_retiree_avec_son_gabarit_passe(self):
        shutil.rmtree(self.racine / "engine/socle/templates/skills/socle-resume")
        (self.racine / ".claude/skills/socle-resume/SKILL.md").unlink()
        r = self.juger(controles_cliquet.proteges)
        self.assertEqual(r.erreurs("protege.fichiers"), [])
        # Le gabarit gardé, la copie retirée reste refusée.
        git(self.racine, "checkout", "-q", "--", "engine/socle/templates/skills/socle-resume")
        r = self.juger(controles_cliquet.proteges)
        self.assertEqual([c.chemin for c in r.erreurs("protege.fichiers")], [".claude/skills/socle-resume/SKILL.md"])

    def test_le_gabarit_est_celui_de_la_langue_de_la_memoire(self):
        ctx = self.contexte()
        self.assertEqual(controles_cliquet.gabarit_de_la_copie(ctx, COPIE), BATCH)
        self.assertIsNone(controles_cliquet.gabarit_de_la_copie(ctx, ".claude/skills/livrer/SKILL.md"))
        self.assertIsNone(controles_cliquet.gabarit_de_la_copie(ctx, ".claude/settings.json"))
        politique = self.racine / ".socle/policy.toml"
        politique.write_text(politique.read_text(encoding="utf-8") + '\n[memory]\nlanguage = "en"\n',
                             encoding="utf-8")
        self.assertEqual(controles_cliquet.gabarit_de_la_copie(self.contexte(), COPIE),
                         BATCH.replace("SKILL.md", "SKILL.en.md"))


class TestLesTestsDuTexteEnModeAmont(_Depot):
    """T-0185 : un test qui perd des phrases qu'un gabarit de skill a
    quittées passe sans validation ; tout autre changement de valeur
    attendue reste refusé."""

    def erreurs(self) -> list[str]:
        r = self.juger(controles_tests.attendus)
        self.rapport = r
        return [c.message for c in r.erreurs("tests.attendus")]

    def test_une_assertion_qui_suit_le_gabarit_passe_sans_validation(self):
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        changer(self.racine, "tests/test_textes.py", PHRASE, NOUVELLE)
        self.assertEqual(self.erreurs(), [])
        self.assertIn(f"il suit le gabarit `{BATCH}`, en mode amont", self.rapport.texte())

    def test_un_test_supprime_qui_suivait_le_gabarit_passe_sans_validation(self):
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        texte = (self.racine / "tests/test_textes.py").read_text(encoding="utf-8")
        debut = texte.index("    def test_le_skill_dit_ce_que_reunit_un_lot")
        fin = texte.index("    def test_le_skill_dit_la_phrase_du_moteur")
        (self.racine / "tests/test_textes.py").write_text(texte[:debut] + texte[fin:], encoding="utf-8")
        self.assertEqual(self.erreurs(), [])

    def test_une_phrase_que_le_moteur_imprime_reste_refusee(self):
        changer(self.racine, BATCH, DU_MOTEUR, "")
        changer(self.racine, "tests/test_textes.py", DU_MOTEUR, PHRASE)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_skill_dit_la_phrase_du_moteur", fautes[0])

    def test_une_phrase_que_le_gabarit_garde_reste_refusee(self):
        changer(self.racine, BATCH, "# Mener un lot", "# Mener un lot du backlog")
        changer(self.racine, "tests/test_textes.py", PHRASE, "Mener un lot du backlog")
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_skill_dit_ce_que_reunit_un_lot", fautes[0])

    def test_une_assertion_sans_phrase_reste_refusee(self):
        changer(self.racine, BATCH, PHRASE, NOUVELLE + "\n\n## Une section de plus\n")
        changer(self.racine, "tests/test_textes.py", 'count("## "), 6)', 'count("## "), 7)')
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_skill_compte_ses_sections", fautes[0])

    def test_une_assertion_sans_phrase_ne_passe_pas_avec_la_phrase_du_meme_test(self):
        """ADR-0111 : chaque assertion perdue a ses phrases ; une valeur de
        comportement ne passe pas avec la phrase d'un skill."""
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        avant = f'self.assertIn("{PHRASE}", texte())\n        self.assertEqual(len("abc"), 3)'
        changer(self.racine, "tests/test_textes.py", avant,
                f'self.assertIn("{NOUVELLE}", texte())\n        self.assertEqual(len("abc"), 4)')
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_skill_et_un_comportement", fautes[0])
        # Supprimé en entier, le test garde son assertion sans phrase.
        changer(self.racine, "tests/test_textes.py", "len(\"abc\"), 4)", "len(\"abc\"), 3)")
        texte = (self.racine / "tests/test_textes.py").read_text(encoding="utf-8")
        debut = texte.index("    def test_le_skill_et_un_comportement")
        fin = texte.index("class TestComportement")
        (self.racine / "tests/test_textes.py").write_text(texte[:debut] + "\n" + texte[fin:], encoding="utf-8")
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_skill_et_un_comportement", fautes[0])

    def test_un_test_qui_ne_lit_aucun_skill_reste_refuse(self):
        """ADR-0111 : la phrase d'un gabarit, entrée d'un test de comportement
        (le motif d'un hook), ne le fait pas juger sur le texte des skills."""
        changer(self.racine, BATCH, PHRASE, NOUVELLE)
        changer(self.racine, "tests/test_textes.py", f'r"^x$", "{PHRASE}"', 'r"^x$", "autre chose encore"')
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_motif_ne_prend_pas_la_phrase", fautes[0])

    def test_sans_gabarit_de_skill_change_le_juge_ne_dit_rien(self):
        juge = controles_tests.juge_des_skills(self.contexte())
        self.assertIsNone(juge([PHRASE]))
        changer(self.racine, "tests/test_textes.py", PHRASE, NOUVELLE)
        self.assertEqual(len(self.erreurs()), 1)


class TestLesPhrases(unittest.TestCase):
    """Ce que le juge lit d'un test : ses phrases, sans sa documentation ; et
    du moteur : ses chaînes assemblées, coupées à leurs paramètres."""

    def test_les_chaines_du_moteur_assemblees_et_coupees_a_leurs_parametres(self):
        module = 'X = trad("fichier protégé {f} modifié " "sans validation humaine", f=f)\nY = f"court {a} b"\n'
        self.assertEqual(controles_tests.chaines_du_moteur(module),
                         ["fichier protégé", "modifié sans validation humaine"])
        self.assertEqual(controles_tests.chaines_du_moteur("def ("), ["def ("])

    def test_un_test_lit_un_skill_par_son_corps_ou_par_une_aide_qu_il_nomme(self):
        cfg = {**self.CFG, "function": r"^\s*def\s+(\w+)\s*\(", "marker_name": "^test", "block": "indent"}
        texte = ("def lire():\n    return open('engine/socle/templates/skills/x/SKILL.md').read()\n\n\n"
                 "def test_par_l_aide():\n    assert 'une phrase' in lire()\n\n\n"
                 "def test_par_son_corps():\n    assert 'une phrase' in open('SKILL.md').read()\n\n\n"
                 "def test_du_hook():\n    assert motif('une phrase') is None\n")
        tests = {f.nom: f for f in controles_tests.tests_lecture.extraire(texte, "tests/test_x.py", cfg)}
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_l_aide"], cfg))
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_son_corps"], cfg))
        self.assertFalse(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_du_hook"], cfg))

    def test_une_valeur_de_phrase(self):
        self.assertTrue(controles_tests.valeurs_de_phrase(['"une phrase assez longue"', '""']))
        self.assertFalse(controles_tests.valeurs_de_phrase(['"une phrase assez longue"', "3"]))
        self.assertFalse(controles_tests.valeurs_de_phrase(['"fr"']))

    CFG = {"strings": r'"(?:\\.|[^"\\])*"'}

    def test_les_phrases_d_un_test_sans_guillemets_ni_nombres(self):
        texte = 'self.assertIn("Un lot réunit ce qui\\n se relit", t)\nself.assertEqual(n, 123456789012345)\n' \
                'x = {"fr": "court", "en": "--unprompted --relayed"}'
        self.assertEqual(controles_tests.phrases([texte], self.CFG),
                         ["Un lot réunit ce qui\\n se relit", "--unprompted --relayed"])
        self.assertEqual(controles_tests.phrases(['"a b"', "12"], self.CFG), [])

    def test_la_documentation_qui_ouvre_le_corps_n_est_pas_une_phrase(self):
        corps = '        """Le skill dit ce que réunit\n        un lot."""\n        self.assertIn("Une phrase du skill", t)\n'
        reste = controles_tests.sans_documentation(corps)
        self.assertNotIn("réunit", reste)
        self.assertEqual(controles_tests.phrases([reste], self.CFG), ["Une phrase du skill"])
        # Une chaîne qui n'est pas seule sur sa ligne n'est pas une documentation.
        corps = '        "Une phrase du skill" in t or self.fail()\n'
        self.assertEqual(controles_tests.sans_documentation(corps), corps)


class TestEnModeProjet(_Depot):
    """En mode projet (chess), la copie suit son gabarit sous une demande,
    comme avant : rien ne change."""

    MODE = config.MODE_PROJET

    def test_la_copie_identique_a_son_gabarit_reste_refusee_et_le_juge_ne_dit_rien(self):
        gabarit = ".socle/engine/socle/templates/skills/socle-batch/SKILL.md"
        changer(self.racine, gabarit, PHRASE, NOUVELLE)
        self.poser(gabarit)
        self.assertEqual((self.racine / COPIE).read_text(encoding="utf-8"),
                         (self.racine / gabarit).read_text(encoding="utf-8"))
        ctx = self.contexte()
        self.assertIsNone(controles_cliquet.gabarit_de_la_copie(ctx, COPIE))
        r = self.juger(controles_cliquet.proteges)
        self.assertIn(COPIE, [c.chemin for c in r.erreurs("protege.fichiers")])
        self.assertIsNone(controles_tests.juge_des_skills(ctx)([PHRASE]))


# T-0275 (B-0428, D-0281) : le gabarit d'`AGENTS.md` et le guide sont des
# textes de l'agent, comme un skill ; une phrase de leurs sections gardées,
# d'un autre fichier du paquet ou d'un module du moteur reste sous
# validation. Chaque phrase d'essai est posée dans le paquet du dépôt d'essai.
AGENTS_LIBRE = "Une phrase libre du gabarit, pour l'essai."
AGENTS_GARDEE = "Une phrase gardée du gabarit, pour l'essai."
AUSSI_DU_GUIDE = "Une phrase gardée que le guide dit aussi."
GUIDE_LIBRE = "Une phrase libre du guide, pour l'essai."
DU_FORMAT = "Une phrase d'un format validé, pour l'essai."
# T-0422 (D-0394) : la référence et le fonctionnement, où est passé le détail
# du guide, se suivent comme lui.
REFERENCE_LIBRE = "Une phrase libre de la référence, pour l'essai."
FONCTIONNEMENT_LIBRE = "Une phrase libre du fonctionnement, pour l'essai."
AUSSI_DE_LA_REFERENCE = "Une phrase gardée que la référence dit aussi."
REFERENCE_DU_FORMAT = "Une phrase d'un format, que la référence redit."
REFERENCE_DU_MOTEUR = "Une phrase de la référence que le moteur imprime."
AGENTS_DU_MOTEUR = "Une phrase du gabarit que le moteur imprime."
AUTREMENT = "Autrement dit, une phrase neuve de l'essai."

TESTS_AGENTS = '''import unittest
from pathlib import Path

PAQUET = Path(__file__).resolve().parent.parent / "{paquet}"


def agents():
    return " ".join((PAQUET / "templates/AGENTS.md").read_text(encoding="utf-8").split())


def guide():
    return " ".join((PAQUET / "HELP.md").read_text(encoding="utf-8").split())


def reference():
    return " ".join((PAQUET / "REFERENCE.md").read_text(encoding="utf-8").split())


def fonctionnement():
    return " ".join((PAQUET / "HOW-IT-WORKS.md").read_text(encoding="utf-8").split())


class TestAgents(unittest.TestCase):
    def test_le_gabarit_dit_la_phrase_libre(self):
        self.assertIn("{libre}", agents())

    def test_le_gabarit_dit_la_phrase_gardee(self):
        self.assertIn("{gardee}", agents())

    def test_le_guide_dit_la_phrase_gardee(self):
        self.assertIn("{aussi}", guide())

    def test_le_gabarit_dit_la_phrase_du_format(self):
        self.assertIn("{format}", agents())

    def test_le_gabarit_dit_la_phrase_du_moteur(self):
        self.assertIn("{moteur}", agents())

    def test_le_guide_dit_la_phrase_libre(self):
        self.assertIn("{guide}", guide())

    def test_la_reference_dit_la_phrase_libre(self):
        self.assertIn("{reference}", reference())

    def test_la_reference_dit_la_phrase_gardee(self):
        self.assertIn("{aussi_reference}", reference())

    def test_la_reference_dit_la_phrase_du_format(self):
        self.assertIn("{reference_format}", reference())

    def test_la_reference_dit_la_phrase_du_moteur(self):
        self.assertIn("{reference_moteur}", reference())

    def test_le_fonctionnement_dit_la_phrase_libre(self):
        self.assertIn("{fonctionnement}", fonctionnement())
'''


def apres_le_titre(racine: Path, chemin: str, titre: str, phrases: list[str]):
    """Les phrases, un paragraphe chacune, juste après le titre de section
    qui commence par `titre`."""
    p = racine / chemin
    texte = p.read_text(encoding="utf-8")
    m = re.search(rf"^{re.escape(titre)}.*$", texte, re.M)
    assert m, (chemin, titre)
    p.write_text(texte[:m.end()] + "\n\n" + "\n\n".join(phrases) + texte[m.end():], encoding="utf-8")


class _DepotDesTextes(_Depot):
    """Le dépôt d'essai, ses phrases posées dans le gabarit d'`AGENTS.md`, le
    guide, la référence, le fonctionnement, `FORMAT.md` et un module du
    paquet, et le test qui les lit."""

    PAQUET = "engine/socle"
    FICHIER = "tests/test_agents.py"

    @classmethod
    def preparer(cls, racine: Path):
        agents = f"{cls.PAQUET}/templates/AGENTS.md"
        apres_le_titre(racine, agents, "### Les skills", [AGENTS_LIBRE, DU_FORMAT, AGENTS_DU_MOTEUR])
        apres_le_titre(racine, agents, "### Ne jamais", [AGENTS_GARDEE, AUSSI_DU_GUIDE, AUSSI_DE_LA_REFERENCE])
        for chemin, phrases in (("HELP.md", [GUIDE_LIBRE, AUSSI_DU_GUIDE]),
                                ("FORMAT.md", [DU_FORMAT, REFERENCE_DU_FORMAT]),
                                ("REFERENCE.md", [REFERENCE_LIBRE, AUSSI_DE_LA_REFERENCE, REFERENCE_DU_FORMAT,
                                                  REFERENCE_DU_MOTEUR]),
                                ("HOW-IT-WORKS.md", [FONCTIONNEMENT_LIBRE])):
            with open(racine / cls.PAQUET / chemin, "a", encoding="utf-8") as f:
                f.write("".join(f"\n{p}\n" for p in phrases))
        with open(racine / cls.PAQUET / "utils.py", "a", encoding="utf-8") as f:
            f.write(f"\n_ESSAI_DU_GABARIT = {AGENTS_DU_MOTEUR!r}\n_ESSAI_DE_LA_REFERENCE = {REFERENCE_DU_MOTEUR!r}\n")
        (racine / cls.FICHIER).write_text(TESTS_AGENTS.format(
            paquet=cls.PAQUET, libre=AGENTS_LIBRE, gardee=AGENTS_GARDEE, aussi=AUSSI_DU_GUIDE, format=DU_FORMAT,
            moteur=AGENTS_DU_MOTEUR, guide=GUIDE_LIBRE, reference=REFERENCE_LIBRE,
            aussi_reference=AUSSI_DE_LA_REFERENCE, reference_format=REFERENCE_DU_FORMAT,
            reference_moteur=REFERENCE_DU_MOTEUR, fonctionnement=FONCTIONNEMENT_LIBRE), encoding="utf-8")

    def suivre(self, chemin: str, phrase: str):
        """La phrase change dans un texte du paquet, et le test la suit."""
        changer(self.racine, f"{self.PAQUET}/{chemin}", phrase, AUTREMENT)
        changer(self.racine, self.FICHIER, phrase, AUTREMENT)

    def erreurs(self) -> list[str]:
        r = self.juger(controles_tests.attendus)
        self.rapport = r
        return [c.message for c in r.erreurs("tests.attendus")]


class TestLesTextesDeLAgentEnModeAmont(_DepotDesTextes):
    """En mode amont, un test qui ne perd que des phrases que le gabarit
    d'`AGENTS.md` ou le guide a quittées passe sans validation ; une phrase
    des sections « Politique d'autonomie » et « Ne jamais », d'un autre
    fichier du paquet ou d'un module du moteur reste refusée."""

    def test_une_assertion_qui_suit_le_gabarit_d_agents_passe_sans_validation(self):
        self.suivre("templates/AGENTS.md", AGENTS_LIBRE)
        self.assertEqual(self.erreurs(), [])
        self.assertIn(f"il suit le gabarit `{self.PAQUET}/templates/AGENTS.md`, en mode amont", self.rapport.texte())

    def test_une_assertion_qui_suit_le_guide_passe_sans_validation(self):
        self.suivre("HELP.md", GUIDE_LIBRE)
        self.assertEqual(self.erreurs(), [])
        self.assertIn(f"il suit le gabarit `{self.PAQUET}/HELP.md`, en mode amont", self.rapport.texte())

    def test_une_assertion_qui_suit_la_reference_ou_le_fonctionnement_passe_sans_validation(self):
        self.suivre("REFERENCE.md", REFERENCE_LIBRE)
        self.suivre("HOW-IT-WORKS.md", FONCTIONNEMENT_LIBRE)
        self.assertEqual(self.erreurs(), [])
        for nom in ("REFERENCE.md", "HOW-IT-WORKS.md"):
            self.assertIn(f"il suit le gabarit `{self.PAQUET}/{nom}`, en mode amont", self.rapport.texte())

    def test_une_phrase_que_la_reference_dit_encore_reste_refusee(self):
        """Le test change, le texte non : il ne suit rien."""
        changer(self.racine, self.FICHIER, REFERENCE_LIBRE, AUTREMENT)
        changer(self.racine, f"{self.PAQUET}/REFERENCE.md", "# Le socle : référence", "# Le socle : la référence")
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_la_reference_dit_la_phrase_libre", fautes[0])

    def test_les_gardes_du_guide_valent_pour_la_reference(self):
        """Une phrase de la référence qui est aussi dans une section gardée,
        dans un format validé ou dans un module du moteur reste refusée."""
        for phrase, ailleurs in ((AUSSI_DE_LA_REFERENCE, "templates/AGENTS.md"), (REFERENCE_DU_FORMAT, "FORMAT.md"),
                                 (REFERENCE_DU_MOTEUR, "utils.py")):
            changer(self.racine, f"{self.PAQUET}/{ailleurs}", phrase, AUTREMENT)
            self.suivre("REFERENCE.md", phrase)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 3, fautes)
        for nom in ("gardee", "du_format", "du_moteur"):
            self.assertIn(f"test_la_reference_dit_la_phrase_{nom}", " ".join(fautes))

    def test_une_phrase_d_une_section_gardee_reste_refusee(self):
        self.suivre("templates/AGENTS.md", AGENTS_GARDEE)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_gabarit_dit_la_phrase_gardee", fautes[0])

    def test_une_phrase_d_une_section_gardee_que_le_guide_dit_aussi_reste_refusee(self):
        """Lue à la base : la plage la retire de la section gardée et du
        guide, que le test suit ; elle reste gardée."""
        changer(self.racine, f"{self.PAQUET}/templates/AGENTS.md", AUSSI_DU_GUIDE, AUTREMENT)
        self.suivre("HELP.md", AUSSI_DU_GUIDE)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_guide_dit_la_phrase_gardee", fautes[0])

    def test_une_phrase_d_un_autre_fichier_du_paquet_reste_refusee(self):
        self.suivre("templates/AGENTS.md", DU_FORMAT)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_gabarit_dit_la_phrase_du_format", fautes[0])

    def test_une_phrase_d_un_module_du_moteur_reste_refusee(self):
        self.suivre("templates/AGENTS.md", AGENTS_DU_MOTEUR)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 1, fautes)
        self.assertIn("test_le_gabarit_dit_la_phrase_du_moteur", fautes[0])


class TestLesSectionsGardees(unittest.TestCase):
    def test_une_section_gardee_va_jusqu_au_titre_suivant_de_meme_niveau(self):
        texte = ("## Socle\n\nA.\n\n### Politique d'autonomie (la politique)\n\nB.\n\n#### Détail\n\nC.\n\n"
                 "### Demandes\n\nD.\n\n### Ne jamais\n\nE.\n")
        gardees, reste = controles_tests.sections_gardees(texte)
        self.assertEqual(gardees, ["### Politique d'autonomie (la politique)\n\nB.\n\n#### Détail\n\nC.\n\n",
                                   "### Ne jamais\n\nE.\n"])
        self.assertEqual(reste, "## Socle\n\nA.\n\n\n\x00\n### Demandes\n\nD.\n\n\n\x00\n")
        self.assertEqual(controles_tests.sections_gardees("## Socle\n\nA.\n"), ([], "## Socle\n\nA.\n"))

    def test_le_gabarit_d_agents_a_ses_deux_sections_gardees_dans_chaque_langue(self):
        """Le titre d'une section gardée changé, la garde se perdrait : chaque
        langue du gabarit a les deux."""
        for nom, titres in (("AGENTS.md", ("### Politique d'autonomie", "### Ne jamais")),
                            ("AGENTS.en.md", ("### Autonomy policy", "### Never"))):
            with self.subTest(gabarit=nom):
                gardees, reste = controles_tests.sections_gardees(
                    (MOTEUR / "socle/templates" / nom).read_text(encoding="utf-8"))
                self.assertEqual([g.split("\n")[0][:len(t)] for g, t in zip(gardees, titres)], list(titres))
                self.assertEqual(len(gardees), 2)
                self.assertFalse(any(g in reste for g in gardees))

    def test_un_test_lit_le_gabarit_d_agents_ou_le_guide(self):
        cfg = {"strings": r'"(?:\\.|[^"\\])*"', "function": r"^\s*def\s+(\w+)\s*\(", "marker_name": "^test",
               "block": "indent"}
        texte = ("def agents():\n    return open('engine/socle/templates/AGENTS.md').read()\n\n\n"
                 "def test_par_l_aide():\n    assert 'une phrase' in agents()\n\n\n"
                 "def test_par_le_guide():\n    assert 'une phrase' in open('HELP.md').read()\n\n\n"
                 "def test_par_la_reference():\n    assert 'une phrase' in open('REFERENCE.en.md').read()\n\n\n"
                 "def test_par_le_fonctionnement():\n    assert 'une phrase' in open('HOW-IT-WORKS.md').read()\n\n\n"
                 "def test_des_mots():\n    assert langue.REFERENCES['fichier'] == 'une phrase'\n\n\n"
                 "def test_du_hook():\n    assert motif('une phrase') is None\n")
        tests = {f.nom: f for f in controles_tests.tests_lecture.extraire(texte, "tests/test_x.py", cfg)}
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_l_aide"], cfg))
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_le_guide"], cfg))
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_la_reference"], cfg))
        self.assertTrue(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_par_le_fonctionnement"], cfg))
        self.assertFalse(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_des_mots"], cfg))
        self.assertFalse(controles_tests.lit_un_skill(texte, "tests/test_x.py", tests["test_du_hook"], cfg))


class TestLesTextesDeLAgentEnModeProjet(_DepotDesTextes):
    """En mode projet (chess), un test qui suit le gabarit d'`AGENTS.md` ou
    le guide reste refusé sans validation : rien ne change."""

    MODE = config.MODE_PROJET
    PAQUET = ".socle/engine/socle"

    def test_une_assertion_qui_suit_le_gabarit_d_agents_ou_le_guide_reste_refusee(self):
        self.suivre("templates/AGENTS.md", AGENTS_LIBRE)
        self.suivre("HELP.md", GUIDE_LIBRE)
        fautes = self.erreurs()
        self.assertEqual(len(fautes), 2, fautes)
        self.assertIn("test_le_gabarit_dit_la_phrase_libre", " ".join(fautes))
        self.assertIn("test_le_guide_dit_la_phrase_libre", " ".join(fautes))
        self.assertIsNone(controles_tests.juge_des_skills(self.contexte())([AGENTS_LIBRE]))


# La revue de L-0074 : les tests de la garde attendent l'étape qu'elle choisit
# par sa clé, écrite dans une assertion que `tests.attendus` reconnaît à son
# nom (`assertEtapes`, `tests/test_passation.py`).
TESTS_ETAPES = '''import unittest


def etape(cle, **parametres):
    return cle, parametres


class TestLesEtapes(unittest.TestCase):
    def assertEtapes(self, racine, attendues):
        self.assertIsInstance(attendues, list)

    def test_la_garde_choisit_son_etape(self):
        """La session reprend sur une tête qui lit son AGENTS.md."""
        self.assertEtapes("AGENTS.md", [etape("autre-branche", branche="travail"), etape("prune")])
'''


class TestLesClesDesEtapes(_Depot):
    """B-0428 : l'étape que la garde choisit reste sous validation. En mode
    amont, dans un test qui nomme `AGENTS`, la clé changée d'une étape fait
    refuser le test : une clé n'est la phrase d'aucun texte de l'agent, et
    une clé courte n'est pas une phrase."""

    @classmethod
    def preparer(cls, racine: Path):
        (racine / "tests/test_etapes.py").write_text(TESTS_ETAPES, encoding="utf-8")

    def erreurs(self) -> list[str]:
        r = self.juger(controles_tests.attendus)
        return [c.message for c in r.erreurs("tests.attendus")]

    def test_la_cle_changee_d_une_etape_reste_refusee(self):
        for avant, apres in (('etape("autre-branche", branche="travail")', 'etape("sa-pull-request", branche="travail")'),
                             ('etape("prune")', 'etape("prune-apres-fusion")')):
            with self.subTest(avant=avant):
                changer(self.racine, "tests/test_etapes.py", avant, apres)
                fautes = self.erreurs()
                self.assertEqual(len(fautes), 1, fautes)
                self.assertIn("test_la_garde_choisit_son_etape", fautes[0])
                changer(self.racine, "tests/test_etapes.py", apres, avant)

    def test_la_garde_de_l_atelier_attend_ses_etapes_par_une_assertion(self):
        """Les tests de la garde du dépôt nomment leur aide `assert…`, et
        n'attendent leurs étapes que par elle ou par `texte_des_etapes`,
        chaque clé écrite dans l'appel : aucune constante d'étape partagée."""
        texte = (Path(__file__).resolve().parent / "test_passation.py").read_text(encoding="utf-8")
        self.assertIn("    def assertEtapes(self, racine: Path, attendues: list[tuple[str, dict]]):", texte)
        self.assertNotIn("self.attendre(", texte)
        self.assertEqual(re.findall(r"^[A-Z_]+ = etape\(", texte, flags=re.M), [])


if __name__ == "__main__":
    unittest.main()
