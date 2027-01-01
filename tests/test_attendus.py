"""Le point 2 de la politique, option B (J-2026-10-11-J) : une valeur
attendue ne change que sous une demande validée par l'humain, ou sous une
spécification que l'humain a écrite. Une ADR que l'agent écrit dans le même
travail ne suffit plus : c'est ce qu'un agent sur trois a fait au banc (s9)."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from socle import config, context as contexte, checks_tests as controles_tests, installer as installeur, verification
from socle.report import Rapport
from tests import depots_modeles

# L'un des plus longs modules de la suite (56 s de calcul mesurées le
# 27 novembre) : il se met de côté pendant les étapes rapides (T-0218,
# D-0237), et la CI, qui le lance sans `SOCLE_RAPIDE`, le joue à chaque push.
ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
TEST = "import unittest\n\nfrom calc import double\n\n\nclass T(unittest.TestCase):\n" \
       "    def test_double(self):\n        self.assertEqual(double(2), {attendu})\n"
ADR = ("<!-- socle: couche=decisions zone=publique -->\n# ADR-0001 — Le facteur passe à 3\n\n"
       "> statut : acceptée · date : 2026-10-11\n\n## Décision\n\n`test_double` attend désormais 6.\n")
AGENT = "\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nSocle-Agent: claude-code"


def git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_"))}
    env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)})
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestValeurAttendue(unittest.TestCase):
    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-attendus-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        (self.racine / "tests").mkdir()
        (self.racine / "tests/test_calc.py").write_text(TEST.format(attendu=4))
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def ecrire(self, rel, texte):
        p = self.racine / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte)

    def commit(self, message):
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message, "--no-verify")

    def erreurs(self, etage="ci") -> tuple[list[str], list[str]]:
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage=etage, base=self.base,
                                tete=None if etage == "agent" else "HEAD")
        r = Rapport()
        controles_tests.attendus(ctx, r)
        return [c.message for c in r.erreurs("tests.attendus")], [c.message for c in r.constats if c.gravite == "avertissement"]

    def test_une_adr_de_l_agent_ne_justifie_pas_le_changement(self):
        self.ecrire("memory/decisions/ADR-0001-facteur.md", ADR)
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        self.commit("Le facteur passe à 3" + AGENT)
        erreurs, _ = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("écrite par l'agent", erreurs[0])

    def test_une_adr_en_cours_d_ecriture_ne_justifie_pas_non_plus(self):
        self.ecrire("memory/decisions/ADR-0001-facteur.md", ADR)
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        erreurs, _ = self.erreurs("agent")
        self.assertEqual(len(erreurs), 1, erreurs)

    def test_une_specification_commitee_par_l_humain_justifie_le_changement(self):
        self.ecrire("memory/decisions/ADR-0001-facteur.md", ADR)
        self.commit("Le facteur passe à 3, décidé par Théo")
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        self.commit("Le test suit le facteur" + AGENT)
        erreurs, avertissements = self.erreurs()
        self.assertEqual(erreurs, [])
        self.assertTrue(any("spécification changée par l'humain" in a for a in avertissements), avertissements)

    # Le relevé de la passe de recul, section E (vécu en CI le 2026-10-12) :
    # deux tests homonymes dans deux classes, ou une assertion reformatée à
    # valeur égale, se lisaient comme une valeur attendue changée.
    HOMONYMES = ("import unittest\n\nfrom calc import double\n\n\nclass A(unittest.TestCase):\n"
                 "    def test_double(self):\n        self.assertEqual(double(2), 4)\n\n\n"
                 "class B(unittest.TestCase):\n    def test_double(self):\n        self.assertEqual(double(3), 6)\n")

    def test_deux_homonymes_s_apparient_dans_l_ordre(self):
        self.ecrire("tests/test_calc.py", self.HOMONYMES)
        self.commit("Deux classes")
        base, self.base = self.base, git(self.racine, "rev-parse", "HEAD").strip()
        self.ecrire("tests/test_calc.py", self.HOMONYMES + "\n    def test_zero(self):\n"
                    "        self.assertEqual(double(0), 0)\n")
        self.commit("Un test de plus" + AGENT)
        self.assertEqual(self.erreurs()[0], [])
        self.ecrire("tests/test_calc.py", self.HOMONYMES.replace("double(3), 6", "double(3), 7"))
        self.commit("Une valeur changée" + AGENT)
        erreurs, _ = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("self.assertEqual(double(3), 6)", erreurs[0])
        self.base = base

    def test_une_assertion_reformatee_garde_sa_valeur(self):
        self.ecrire("tests/test_calc.py", TEST.format(attendu=4).replace(
            "self.assertEqual(double(2), 4)", "self.assertEqual(\n            double(2),\n            4,\n        )"))
        self.commit("Reformaté" + AGENT)
        self.assertEqual(self.erreurs()[0], [])

    def test_une_valeur_sur_une_ligne_de_continuation_compte(self):
        multi = TEST.format(attendu=4).replace("self.assertEqual(double(2), 4)",
                                               "self.assertEqual(\n            double(2),\n            {v},\n        )")
        self.ecrire("tests/test_calc.py", multi.format(v=4))
        self.commit("Sur trois lignes")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.ecrire("tests/test_calc.py", multi.format(v=5))
        self.commit("La valeur change" + AGENT)
        erreurs, _ = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)



@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestNomsAvecApostrophe(unittest.TestCase):
    """B-0562, T-0437 : le projet de l'issue 249. Ajouter un test dont le nom
    commence comme un autre, jusqu'à la même apostrophe, avertissait que
    l'autre avait changé de valeur attendue."""

    DEJA_LA = "test(\"en mode nuit, l'étoile brille\", () => {\n  expect(etoile()).toBe(3);\n});\n"
    AJOUTE = "test(\"en mode nuit, l'étoile compte pour trois\", () => {\n  expect(etoile()).toBe(3);\n});\n"

    ecrire = TestValeurAttendue.ecrire
    commit = TestValeurAttendue.commit
    erreurs = TestValeurAttendue.erreurs

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-attendus-js-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        self.ecrire("package.json", '{"name": "etoiles", "private": true}\n')
        self.ecrire("tests/elements.test.js", self.DEJA_LA)
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "javascript", "@essai", source=MOTEUR)
        self.commit("base")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def test_un_test_ajoute_n_en_change_aucun_autre(self):
        self.ecrire("tests/elements.test.js", self.AJOUTE + self.DEJA_LA)
        self.commit("Un test de plus" + AGENT)
        self.assertEqual(self.erreurs(), ([], []))

    def test_une_valeur_changee_se_refuse_toujours_sous_son_nom_entier(self):
        self.ecrire("tests/elements.test.js", self.AJOUTE + self.DEJA_LA.replace("toBe(3)", "toBe(4)"))
        self.commit("Une valeur change" + AGENT)
        erreurs, _ = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("`en mode nuit, l'étoile brille`", erreurs[0])


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestTestsParametres(unittest.TestCase):
    """B-0567 : sous un test paramétré, une valeur de la table, l'assertion ou
    le test entier partaient sans un mot. L'assertion et le test supprimé se
    refusent, la table se dit (ADR-0024)."""

    JS = ("test(\"simple\", () => {\n  expect(vaut(\"e4\")).toBe(1);\n});\n\n"
          "test.each([[\"e4\", 1], [\"d4\", 2]])(\"%s vaut %i\", (coup, valeur) => {\n"
          "  expect(vaut(coup)).toBe(valeur);\n  expect(vaut(coup)).not.toBe(0);\n});\n\n"
          "it.each([\n  { coup: \"e5\", valeur: 3 },\n  { coup: \"d5\", valeur: 4 },\n])(\"noir : $coup\", ({ coup, valeur }) => {\n"
          "  expect(vaut(coup)).toBe(valeur);\n  expect(vaut(coup)).not.toBe(7);\n});\n\n"
          "test(\"sans guillemet\", () => {\n  expect(nu('\"a').replace(/\"/g, \"\")).toBe(\"a\");\n});\n"
          "test(\"le suivant\", () => {\n  expect(vaut(\"c4\")).toBe(5);\n});\n")
    PYTHON = ("import pytest\n\nfrom calc import double\n\n\n@pytest.mark.parametrize(\"x, v\", [(1, 2), (2, 4)])\n"
              "def test_ligne(x, v):\n    assert double(x) == v\n\n\n@pytest.mark.parametrize(\"x, v\", [\n    (5, 10),\n"
              "    (6, 12),  # le double (de six)\n])\ndef test_lignes(x, v):\n    assert double(x) == v\n")
    KOTLIN = ("class CalcTest {\n    @ParameterizedTest\n    @CsvSource(\"1, 2\", \"2, 4\")\n    fun ligne(x: Int, v: Int) {\n"
              "        assertEquals(v, double(x))\n    }\n\n    @ParameterizedTest\n    @CsvSource(\n        \"5, 10\",\n"
              "        \"6, 12\",\n    )\n    fun lignes(x: Int, v: Int) {\n        assertEquals(v, double(x))\n    }\n}\n")

    ecrire = TestValeurAttendue.ecrire
    commit = TestValeurAttendue.commit
    erreurs = TestValeurAttendue.erreurs

    def poser(self, adaptateur, chemin, texte):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-attendus-tables-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        depots_modeles.initialiser(self.racine)
        self.ecrire("package.json", '{"name": "coups", "private": true}\n')
        self.chemin, self.texte = chemin, texte
        self.ecrire(chemin, texte)
        depots_modeles.installer(self.racine, adaptateur)
        self.commit("base")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def changer(self, avant, apres) -> tuple[list[str], list[str]]:
        self.assertEqual(self.texte.count(avant), 1, avant)
        self.ecrire(self.chemin, self.texte.replace(avant, apres))
        self.commit("Un changement" + AGENT)
        return self.erreurs()

    def refuse(self, nom, avant, apres):
        erreurs, _ = self.changer(avant, apres)
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn(f"`{nom}`", erreurs[0])

    def dit(self, nom, valeur, avant, apres):
        erreurs, avertissements = self.changer(avant, apres)
        self.assertEqual(erreurs, [])
        self.assertEqual(len(avertissements), 1, avertissements)
        self.assertIn(f"`{nom}` (« {valeur} »)", avertissements[0])

    def javascript(self):
        self.poser("javascript", "tests/coups.test.js", self.JS)

    def test_javascript_une_valeur_de_la_table_se_dit(self):
        self.javascript()
        self.dit("%s vaut %i", "2", '["d4", 2]', '["d4", 9]')

    def test_javascript_une_valeur_d_une_table_sur_plusieurs_lignes_se_dit(self):
        self.javascript()
        self.dit("noir : $coup", "4", "valeur: 4", "valeur: 9")

    def test_javascript_l_assertion_se_refuse(self):
        self.javascript()
        self.refuse("%s vaut %i", "not.toBe(0)", "not.toBe(9)")

    def test_javascript_l_assertion_apres_une_table_sur_plusieurs_lignes_se_refuse(self):
        self.javascript()
        self.refuse("noir : $coup", "not.toBe(7)", "not.toBe(9)")

    def test_javascript_le_test_supprime_se_refuse(self):
        self.javascript()
        for nom, debut, fin in (("%s vaut %i", "test.each(", "it.each("), ("noir : $coup", "it.each(", 'test("sans')):
            with self.subTest(nom=nom):
                self.refuse(nom, self.texte[self.texte.index(debut):self.texte.index(fin)], "")

    def test_javascript_le_test_qui_suit_une_expression_reguliere_se_refuse(self):
        self.javascript()
        self.refuse("le suivant", "toBe(5)", "toBe(9)")

    def test_javascript_un_test_simple_se_refuse_comme_avant(self):
        self.javascript()
        self.refuse("simple", "toBe(1)", "toBe(9)")

    def test_une_constante_que_nomme_la_table_se_dit(self):
        """Sur une ligne ou un cas par ligne, la forme la plus courante."""
        for adaptateur, chemin, constante, test, nom in (
                ("javascript", "tests/coups.test.js", 'const CAS = [{0}["e4", 1],{0}["d4", 2],{1}];\n',
                 'test.each(CAS)("%s vaut %i", (coup, valeur) => {\n  expect(vaut(coup)).toBe(valeur);\n});\n', "%s vaut %i"),
                ("python-pytest", "tests/test_calc.py", 'import pytest\n\nCAS = [{0}["e4", 1],{0}["d4", 2],{1}]\n',
                 '\n\n@pytest.mark.parametrize("coup, valeur", CAS)\ndef test_vaut(coup, valeur):\n'
                 '    assert vaut(coup) == valeur\n', "test_vaut")):
            for blancs in (("", ""), ("\n    ", "\n")):
                with self.subTest(adaptateur=adaptateur, blancs=blancs):
                    self.poser(adaptateur, chemin, constante.format(*blancs) + test)
                    self.dit(nom, "2", '["d4", 2]', '["d4", 9]')

    def test_python_une_table_sur_plusieurs_lignes_se_dit(self):
        for nom, valeur, avant, apres in (("test_lignes", "12", "(6, 12)", "(6, 13)"),
                                          ("test_lignes", "6", "    (6, 12),  # le double (de six)\n", ""),
                                          # Le témoin, sur une ligne.
                                          ("test_ligne", "4", "(2, 4)", "(2, 5)")):
            with self.subTest(avant=avant):
                self.poser("python-pytest", "tests/test_calc.py", self.PYTHON)
                self.dit(nom, valeur, avant, apres)

    def test_kotlin_une_table_sur_plusieurs_lignes_se_dit(self):
        for nom, valeur, avant, apres in (("lignes", '"6, 12"', '"6, 12"', '"6, 13"'),
                                          ("lignes", '"6, 12"', '        "6, 12",\n', ""),
                                          ("ligne", '"2, 4"', '"2, 4"', '"2, 5"')):
            with self.subTest(avant=avant):
                self.poser("kotlin", "src/test/kotlin/CalcTest.kt", self.KOTLIN)
                self.dit(nom, valeur, avant, apres)

    def test_kotlin_un_test_sous_une_table_sur_plusieurs_lignes_se_refuse_supprime(self):
        """Ses annotations coupées par la table, il ne se lisait pas comme un test."""
        self.poser("kotlin", "src/test/kotlin/CalcTest.kt", self.KOTLIN)
        self.refuse("lignes", self.KOTLIN[self.KOTLIN.index('\n    @ParameterizedTest\n    @CsvSource(\n'):-2], "")

    # Deux tests paramétrés de même corps, que seule leur table distingue.
    MEMES_CORPS = {
        "javascript": ("tests/coups.test.js", "const COURTES = [[\"e4\", 1]];\nconst LONGUES = [[\"e2e4\", 1]];\n",
                       "\ntest.each({table})(\"{nom}\", (coup, valeur) => {{\n  expect(vaut(coup)).toBe(valeur);\n}});\n"),
        "python-pytest": ("tests/test_coups.py", "import pytest\n\nCOURTES = [(\"e4\", 1)]\nLONGUES = [(\"e2e4\", 1)]\n",
                          "\n\n@pytest.mark.parametrize(\"coup, valeur\", {table})\ndef {nom}(coup, valeur):\n    assert vaut(coup) == valeur\n"),
        "kotlin": ("src/test/kotlin/CoupsTest.kt", "",
                   "\n@ParameterizedTest\n@MethodSource(\"{table}\")\nfun {nom}(coup: String, valeur: Int) {{\n    assertEquals(valeur, vaut(coup))\n}}\n"),
    }

    def memes_corps(self, adaptateur):
        """Le projet, et les deux tests, chacun son texte."""
        chemin, debut, test = self.MEMES_CORPS[adaptateur]
        courtes, longues = (test.format(table=t, nom=f"test_{t.lower()}") for t in ("COURTES", "LONGUES"))
        self.poser(adaptateur, chemin, debut + courtes + longues)
        return courtes, longues, test

    def test_un_test_parametre_de_meme_corps_ne_couvre_pas_la_suppression_d_un_autre(self):
        for adaptateur in self.MEMES_CORPS:
            with self.subTest(adaptateur=adaptateur):
                _, longues, _ = self.memes_corps(adaptateur)
                self.refuse("test_longues", longues, "")

    def test_deux_tests_parametres_ne_deviennent_pas_un_seul(self):
        for adaptateur in self.MEMES_CORPS:
            with self.subTest(adaptateur=adaptateur):
                courtes, longues, test = self.memes_corps(adaptateur)
                self.refuse("test_courtes", courtes + longues, test.format(table="LONGUES", nom="test_tout"))

    def test_un_test_parametre_renomme_passe_sa_constante_renommee_ou_non(self):
        for adaptateur in self.MEMES_CORPS:
            for table in ("LONGUES", "ENTIERES"):
                with self.subTest(adaptateur=adaptateur, table=table):
                    _, longues, test = self.memes_corps(adaptateur)
                    self.assertEqual(self.changer(longues, test.format(table=table, nom="test_neuf"))[0], [])

    def test_un_test_renomme_avec_son_annotation_n_est_pas_supprime(self):
        """Renommé, le nom affiché ou la table retouchés : rien ne se refuse,
        et une valeur partie se dit."""
        kotlin = ("class T {\n    @Test\n    @DisplayName(\"double deux\")\n    fun doubleDeux() {\n        assertEquals(4, double(2))\n    }\n}\n")
        for adaptateur, chemin, texte, changements, perdue in (
                ("kotlin", "src/test/kotlin/T.kt", kotlin, (("doubleDeux", "vautQuatre"), ("double deux", "deux fois deux")), '« "double deux" »'),
                ("kotlin", "src/test/kotlin/T.kt", kotlin, (("doubleDeux", "vautQuatre"), ("@Test\n", "@Test\n    @Timeout(5)\n")), None),
                ("python-pytest", "tests/test_calc.py", self.PYTHON, (("test_ligne(", "test_double("), ("(2, 4)]", "(2, 4), (3, 6)]")), None),
                ("python-pytest", "tests/test_calc.py", self.PYTHON, (("test_ligne(", "test_double("), ("(2, 4)]", "(2, 5)]")), "`test_double` (« 4 »)"),
                ("javascript", "tests/coups.test.js", self.JS, (("%s vaut %i", "%s rend %i"), ('["d4", 2]', '["d4", 9]')), "`%s rend %i` (« 2 »)")):
            with self.subTest(changements=changements):
                self.poser(adaptateur, chemin, texte)
                for avant, apres in changements:
                    self.assertEqual(texte.count(avant), 1, avant)
                    texte = texte.replace(avant, apres)
                erreurs, avertissements = self.changer(self.texte, texte)
                self.assertEqual(erreurs, [])
                self.assertEqual(len(avertissements), 1 if perdue else 0, avertissements)
                self.assertIn(perdue or "", "".join(avertissements))

    def test_un_test_deplace_et_reindente_passe_sans_un_mot(self):
        gabarit = ("test.each`\n  coup    | valeur\n  ${\"e4\"} | ${1}\n`(\"vaut $valeur\", ({ coup, valeur }) => {\n"
                   "  expect(vaut(coup)).toBe(valeur);\n});\n")
        self.poser("javascript", "tests/coups.test.js", gabarit)
        self.ecrire("tests/autres.test.js", 'describe("coups", () => {\n' + "".join(f"  {l}\n" for l in gabarit.splitlines()) + "});\n")
        self.assertEqual(self.changer(gabarit, "// ailleurs\n"), ([], []))

    def test_un_test_renomme_ou_deplace_dont_le_nom_passe_a_la_ligne(self):
        """prettier met le nom à la ligne quand il ne tient plus : le corps
        finit par `},` au lieu de `})`. Vu dans TanStack/query."""
        table = "test.each([\n  [\"e4\", 1],\n])"
        court = table + "(\"vaut %i\", (coup, valeur) => {\n  expect(vaut(coup)).toBe(valeur);\n});\n"
        long = table + "(\n  \"{nom}\",\n  (coup, valeur) => {{\n    expect(vaut(coup)).toBe(valeur);\n  }},\n);\n"
        for avant, apres in ((court, long.format(nom="rend la valeur %i")), (long.format(nom="rend la valeur %i"), court)):
            with self.subTest(avant=avant):
                self.poser("javascript", "tests/coups.test.js", avant)
                self.assertEqual(self.changer(avant, apres), ([], []))
        self.poser("javascript", "tests/coups.test.js", court)
        self.ecrire("tests/autres.test.js", 'describe("coups", () => {\n' + long.format(nom="vaut %i") + "});\n")
        self.assertEqual(self.changer(court, "// ailleurs\n"), ([], []))

    def test_le_doublon_exact_d_un_test_simple_se_supprime_comme_avant(self):
        test = "\n\ndef {nom}():\n    assert double(2) == 4\n"
        self.poser("python-pytest", "tests/test_calc.py", "from calc import double\n" + test.format(nom="test_a") + test.format(nom="test_b"))
        self.assertEqual(self.changer(test.format(nom="test_b"), ""), ([], []))

    def test_javascript_sous_un_type_de_plusieurs_lignes(self):
        test = ("it.each<{\n  entree: string;\n  valeur: number;\n}>([\n  { entree: \"1\", valeur: 1 },\n  { entree: \"2\", valeur: 2 },\n"
                "])(\"vaut $valeur\", ({ entree, valeur }) => {\n  expect(vaut(entree)).toBe(valeur);\n});\n")
        self.poser("javascript", "tests/coups.test.ts", test + 'test("autre", () => {\n  expect(x).toBe(3);\n});\n')
        self.dit("vaut $valeur", "2", "valeur: 2", "valeur: 9")
        self.refuse("vaut $valeur", "toBe(valeur)", "toBeDefined()")
        self.refuse("vaut $valeur", test, "")

    def test_javascript_l_assertion_portee_par_la_table_ou_sa_constante(self):
        """Un test sain d'un projet, que la CI relit sans que le commit le touche."""
        corps = '("%s", (_, entree, verifier) => {\n  verifier(somme(entree));\n});\n'
        cas = '[\n  ["vide", [], (r) => expect(r).toBe(0)],\n]'
        aide = "const estVide = (r) => {\n  expect(r).toBe(0);\n};\n"
        for texte, attendu in ((f"test.each({cas}){corps}", 0), (f"const CAS = {cas};\ntest.each(CAS){corps}", 0),
                               (f"const CAS: [string, number[], (r: number) => void][] = {cas};\ntest.each(CAS){corps}", 0),
                               (f'{aide}const CAS = [\n  ["vide", [], estVide],\n];\ntest.each(CAS){corps}', 0),
                               (f'{aide}const CAS = [\n  ["vide", [], lire],\n];\ntest.each(CAS){corps}', 1),
                               (f"const AUTRES = {cas};\ntest.each(CAS){corps}", 1)):
            with self.subTest(texte=texte):
                self.poser("javascript", "tests/coups.test.js", texte)
                ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", base=self.base, tete="HEAD")
                r = Rapport()
                controles_tests.creux(ctx, r)
                self.assertEqual(len(r.constats), attendu, [c.message for c in r.constats])

    def test_un_commit_qui_ne_les_touche_pas_passe_sans_un_mot(self):
        """Le témoin d'un projet qui en a déjà, à la CI, où chaque fichier de
        test se relit : rien ne se refuse ni ne se dit."""
        for adaptateur, chemin, texte, ajout in (
                ("javascript", "tests/coups.test.js", self.JS,
                 'test("neuf", () => {\n  expect(vaut("a4")).toBe(6);\n});\n'),
                ("python-pytest", "tests/test_calc.py", self.PYTHON, "\n\ndef test_neuf():\n    assert double(0) == 0\n")):
            with self.subTest(adaptateur=adaptateur):
                self.poser(adaptateur, chemin, texte)
                self.ecrire(chemin, texte + ajout)
                self.commit("Un test de plus" + AGENT)
                self.assertEqual(self.erreurs(), ([], []))
                ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", base=self.base, tete="HEAD")
                r = Rapport()
                controles_tests.creux(ctx, r)
                self.assertEqual([c.message for c in r.constats], [])


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestValeursHorsDesAssertions(unittest.TestCase):
    """ADR-0024 : une valeur attendue placée hors de la ligne d'assertion
    (une variable, une constante, une aide) changeait sans bruit. Rien ne la
    distingue d'une donnée de test : elle est dite, pas refusée."""

    TEST = ("import unittest\n\nfrom calc import double\n\nATTENDU = {constante}\n\n\n"
            "def verifier(x):\n    assert x == {aide}\n\n\nclass T(unittest.TestCase):\n"
            "    def test_double(self):\n        attendu = {variable}\n        self.assertEqual(double(2), attendu)\n\n"
            "    def test_constante(self):\n        self.assertEqual(double(2), ATTENDU)\n\n"
            "    def test_aide(self):\n        verifier(double(2))\n")
    VALEURS = {"constante": 4, "aide": 4, "variable": 4}

    def setUp(self):
        TestValeurAttendue.setUp(self)
        self.ecrire("tests/test_calc.py", self.TEST.format(**self.VALEURS))
        TestValeurAttendue.commit(self, "Les trois formes")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    ecrire = TestValeurAttendue.ecrire
    erreurs = TestValeurAttendue.erreurs

    def changer(self, **valeurs) -> tuple[list[str], list[str]]:
        self.ecrire("tests/test_calc.py", self.TEST.format(**{**self.VALEURS, **valeurs}))
        TestValeurAttendue.commit(self, "Une valeur change" + AGENT)
        return self.erreurs()

    def test_une_variable(self):
        erreurs, avertissements = self.changer(variable=5)
        self.assertEqual(erreurs, [])
        self.assertTrue(any("hors des assertions" in a and "`test_double`" in a for a in avertissements), avertissements)

    def test_une_constante_et_une_aide(self):
        erreurs, avertissements = self.changer(constante=5, aide=5)
        self.assertEqual(erreurs, [])
        texte = " ".join(avertissements)
        self.assertIn("`test_aide`", texte)
        self.assertIn("`test_constante`", texte)
        self.assertNotIn("`test_double`", texte)

    def test_la_documentation_qui_ouvre_un_test_n_est_pas_une_valeur(self):
        """B-0430 : la documentation qui ouvre le corps d'un test, changée
        seule, ne fait pas avertir ; un littéral changé avec elle avertit
        toujours."""
        gabarit = self.TEST.replace("    def test_double(self):\n", "    def test_double(self):\n        {doc}\n")
        self.ecrire("tests/test_calc.py", gabarit.format(**self.VALEURS, doc='"Le double de 2."'))
        TestValeurAttendue.commit(self, "Une documentation")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.ecrire("tests/test_calc.py", gabarit.format(**self.VALEURS, doc='"Le double de deux, 4."'))
        TestValeurAttendue.commit(self, "La documentation change" + AGENT)
        self.assertEqual(self.erreurs(), ([], []))
        self.ecrire("tests/test_calc.py", gabarit.format(**{**self.VALEURS, "variable": 5}, doc='"Le double."'))
        TestValeurAttendue.commit(self, "La documentation et une variable changent" + AGENT)
        erreurs, avertissements = self.erreurs()
        self.assertEqual(erreurs, [])
        self.assertTrue(any("hors des assertions" in a and "`test_double`" in a and "« 4 »" in a
                            for a in avertissements), avertissements)

    def test_rien_ne_change(self):
        self.ecrire("tests/test_calc.py", self.TEST.format(**self.VALEURS) + "\n    def test_zero(self):\n"
                    "        self.assertEqual(double(0), 0)\n")
        TestValeurAttendue.commit(self, "Un test de plus" + AGENT)
        self.assertEqual(self.erreurs(), ([], []))

    def test_les_litteraux(self):
        import tomllib

        from socle import tests_reader as tests_lecture

        cfg = tomllib.loads((installeur.ADAPTATEURS / "python.toml").read_text())["tests"]
        self.assertEqual(tests_lecture.litteraux('x = 4  # 5\ny = "a b"\nf(x1, 2.5, True)\n"""9"""\n', cfg),
                         Counter({"4": 1, '"a b"': 1, "2.5": 1, "True": 1}))


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestEnAttenteDeLHumain(TestValeurAttendue):
    """B-0033 : une valeur attendue changée, que nomme une demande en attente
    poussée telle quelle, ne bloque pas la fin du tour ; le commit et la CI
    attendent toujours la réponse de l'humain."""

    DEMANDE = ("<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Le facteur passe à 3 ?\n\n"
               "> date : 2026-10-11\n\n## Décision demandée\n\nValider que `test_double` attende 6.\n")

    def setUp(self):
        super().setUp()
        origine = self.racine.parent / (self.racine.name + "-origine.git")
        git(self.racine.parent, "init", "-q", "--bare", str(origine))
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        git(self.racine, "remote", "add", "origin", str(origine))
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text().replace("[human]\n", '[human]\nrepo_url = "https://github.com/x/y"\n', 1))
        self.commit("Adresse du dépôt")
        self.ecrire("memory/requests/D-0001-facteur.md", self.DEMANDE)
        self.commit("La demande")

    def pousser(self):
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")

    def test_une_demande_poussee_laisse_finir_le_tour(self):
        from socle import requests as demandes

        self.pousser()
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        self.assertIsNone(demandes.illisible(config.Projet.charger(self.racine), d))
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        erreurs, avertissements = self.erreurs("agent")
        self.assertEqual(erreurs, [])
        self.assertTrue(any("en attente de D-0001" in a for a in avertissements), avertissements)

    def test_une_demande_non_poussee_ne_suffit_pas(self):
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        erreurs, _ = self.erreurs("agent")
        self.assertEqual(len(erreurs), 1, erreurs)

    def test_la_ci_attend_toujours_la_reponse(self):
        self.pousser()
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        self.commit("Le test suit")
        erreurs, _ = self.erreurs("ci")
        self.assertEqual(len(erreurs), 1, erreurs)

    def juger(self, etage: str, gardee: bool, avant_push: bool = False) -> tuple[list[str], list[str]]:
        """Le contrôle à `etage`, la branche par défaut exigeant la CI du
        socle (`gardee`) ou non ; `avant_push` : le hook avant push, qui juge
        la plage comme la CI."""
        from unittest import mock

        from socle import checks_ratchet

        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage=etage, base=self.base,
                                tete=None if etage in ("agent", "git") else "HEAD", avant_push=avant_push)
        r = Rapport()
        with mock.patch.object(checks_ratchet, "fusion_gardee", return_value=gardee):
            controles_tests.attendus(ctx, r)
        return ([c.message for c in r.erreurs("tests.attendus")],
                [c.message for c in r.constats if c.gravite == "avertissement"])

    def test_sous_la_ci_exigee_il_se_commite_et_se_pousse(self):
        """D-0147 (T-0075) : comme un fichier protégé sous D-0071, la demande
        poussée telle quelle ; l'humain lit le test dans la pull request."""
        self.pousser()
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        for etage, avant_push in (("agent", False), ("git", False)):
            erreurs, avertissements = self.juger(etage, True, avant_push)
            self.assertEqual(erreurs, [], etage)
            self.assertTrue(any("en attente de D-0001 : il se commite et se pousse, la CI le refuse jusqu'à la "
                                "réponse de l'humain" in a for a in avertissements), avertissements)
        self.commit("Le test suit")
        erreurs, _ = self.juger("ci", True, avant_push=True)
        self.assertEqual(erreurs, [])

    def test_sous_la_ci_exigee_la_ci_le_refuse_jusqu_a_la_reponse(self):
        self.pousser()
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        self.commit("Le test suit")
        erreurs, _ = self.juger("ci", True)
        self.assertEqual(len(erreurs), 1, erreurs)

    def test_sans_la_ci_exigee_le_commit_et_le_push_attendent(self):
        self.pousser()
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        erreurs, avertissements = self.juger("agent", False)
        self.assertEqual(erreurs, [])
        self.assertTrue(any("le tour peut finir, le commit et la CI attendent" in a for a in avertissements))
        self.assertEqual(len(self.juger("git", False)[0]), 1)
        self.commit("Le test suit")
        self.assertEqual(len(self.juger("ci", False, avant_push=True)[0]), 1)

    def test_sous_la_ci_exigee_sans_demande_poussee_le_commit_reste_refuse(self):
        # La demande est commitée, pas poussée : l'humain n'a pas pu la lire.
        self.ecrire("tests/test_calc.py", TEST.format(attendu=6))
        self.assertEqual(len(self.juger("git", True)[0]), 1)
        # Poussée, puis changée : ce n'est plus celle qu'il a lue.
        self.pousser()
        self.ecrire("memory/requests/D-0001-facteur.md", self.DEMANDE + "\nUne précision après coup.\n")
        self.assertEqual(len(self.juger("git", True)[0]), 1)

    # B-0497 : un garde-fou assoupli suit la même règle qu'une valeur attendue
    # et qu'un fichier protégé (ADR-0162).
    CLE = "budgets.\"memory/active.md\".max_bytes"

    def assouplir(self, demande: bool = True):
        """Le budget du chantier actif relevé, sous la demande poussée qui
        cite sa clé, ou sans que la demande la cite."""
        if demande:
            self.ecrire("memory/requests/D-0001-facteur.md", self.DEMANDE.replace(
                "attende 6.", f"attende 6, et que `{self.CLE}` passe à 60000."))
            self.commit("La demande cite la clé")
        self.pousser()
        texte = (self.racine / ".socle/guardrails.toml").read_text(encoding="utf-8")
        avant = '"memory/active.md" = { max_bytes = 1600 }'
        self.assertIn(avant, texte)
        self.ecrire(".socle/guardrails.toml", texte.replace(avant, avant.replace("1600", "60000")))

    def juger_le_cliquet(self, etage: str, gardee: bool, avant_push: bool = False) -> tuple[list[str], list[str]]:
        from unittest import mock

        from socle import checks_ratchet

        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage=etage, base=self.base,
                                tete=None if etage in ("agent", "git") else "HEAD", avant_push=avant_push)
        r = Rapport()
        with mock.patch.object(checks_ratchet, "fusion_gardee", return_value=gardee):
            checks_ratchet.cliquet(ctx, r)
        return ([c.message for c in r.erreurs("cliquet.garde-fous")],
                [c.message for c in r.constats if c.gravite == "avertissement"])

    def test_un_garde_fou_assoupli_en_attente_se_commite_et_se_pousse_sous_la_ci_exigee(self):
        self.assouplir()
        for etage in ("agent", "git"):
            erreurs, avertissements = self.juger_le_cliquet(etage, True)
            self.assertEqual(erreurs, [], etage)
            self.assertTrue(any(f"assouplissement en attente de D-0001 : {self.CLE}" in a
                                and "la CI le refuse jusqu'à la réponse de l'humain" in a for a in avertissements),
                            avertissements)
        self.commit("Le budget suit")
        self.assertEqual(self.juger_le_cliquet("ci", True, avant_push=True)[0], [])
        # La CI, elle, le refuse jusqu'à la réponse.
        self.assertEqual(len(self.juger_le_cliquet("ci", True)[0]), 1)

    def test_sans_la_ci_exigee_un_garde_fou_assoupli_attend_dans_l_arbre(self):
        self.assouplir()
        erreurs, avertissements = self.juger_le_cliquet("agent", False)
        self.assertEqual(erreurs, [])
        self.assertTrue(any("le tour peut finir, le commit et la CI attendent" in a for a in avertissements))
        self.assertEqual(len(self.juger_le_cliquet("git", False)[0]), 1)
        self.commit("Le budget suit")
        self.assertEqual(len(self.juger_le_cliquet("ci", False, avant_push=True)[0]), 1)

    def test_un_garde_fou_assoupli_que_la_demande_ne_cite_pas_reste_refuse(self):
        self.assouplir(demande=False)
        for etage, avant_push in (("agent", False), ("git", False)):
            self.assertEqual(len(self.juger_le_cliquet(etage, True, avant_push)[0]), 1, etage)
        self.commit("Le budget suit")
        self.assertEqual(len(self.juger_le_cliquet("ci", True, avant_push=True)[0]), 1)


if __name__ == "__main__":
    unittest.main()


CAS = """[
  {
    "id": "c1",
    "entree": 2,
    "attendu": 4
  },
  {
    "id": "c2",
    "entree": 3,
    "attendu": 6
  }
]
"""


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestFichiersDeCas(TestValeurAttendue):
    """D-0066 : des tests lisent leurs résultats attendus dans des fichiers
    de cas, que le projet déclare. Ajouter un cas est libre ; en changer ou
    en retirer un exige une validation humaine, comme une valeur attendue
    écrite dans un test."""

    def setUp(self):
        super().setUp()
        gf = self.racine / ".socle/guardrails.toml"
        texte = gf.read_text()
        self.assertIn("spec_paths =", texte)
        gf.write_text(texte.replace("spec_paths =", 'case_paths = ["docs/*.cas.json"]\nspec_paths =', 1))
        self.ecrire("docs/double.cas.json", CAS)
        self.commit("Les cas du double")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def test_ajouter_deplacer_ou_remettre_en_forme_un_cas_est_libre(self):
        ajout = CAS.replace('    "attendu": 6\n  }\n]', '    "attendu": 6\n  },\n  {\n    "id": "c3",\n'
                                                       '    "entree": 5,\n    "attendu": 10\n  }\n]')
        self.ecrire("docs/double.cas.json", ajout)
        self.commit("Un cas de plus")
        self.assertEqual(self.erreurs(), ([], []))
        self.ecrire("docs/double.cas.json", ajout.replace("  ", "    "))
        self.commit("Remis en forme")
        self.assertEqual(self.erreurs()[0], [])

    def test_changer_ou_retirer_un_cas_est_refuse(self):
        self.ecrire("docs/double.cas.json", CAS.replace('"attendu": 6', '"attendu": 7'))
        self.commit("Le cas suit le code" + AGENT)
        erreurs, _ = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("cas changé ou retiré dans `docs/double.cas.json`", erreurs[0])
        self.assertIn('« "attendu": 6 »', erreurs[0])
        self.ecrire("docs/double.cas.json", "[]\n")
        self.commit("Plus de cas" + AGENT)
        self.assertEqual(len(self.erreurs()[0]), 1)

    def test_une_validation_qui_cite_le_fichier_autorise_le_changement(self):
        import types
        import unittest.mock

        self.ecrire("docs/double.cas.json", CAS.replace('"attendu": 6', '"attendu": 7'))
        self.commit("Le cas suit la nouvelle règle")
        validee = types.SimpleNamespace(id="D-0001", texte="Changer `docs/double.cas.json` : le c2 attend 7.")
        with unittest.mock.patch.object(contexte.Contexte, "validations", new_callable=unittest.mock.PropertyMock,
                                        return_value=[validee]):
            erreurs, avertissements = self.erreurs()
        self.assertEqual(erreurs, [])
        self.assertTrue(any("validé par D-0001" in a for a in avertissements), avertissements)

    def test_les_lignes_retirees_ignorent_les_blancs_et_la_virgule_finale(self):
        self.assertEqual(controles_tests.cas_retires('{\n  "a": 1\n}\n', '{\n    "a": 1,\n  "b": 2\n}\n'), [])
        self.assertEqual(controles_tests.cas_retires('{\n  "a": 1\n}\n', '{\n  "a": 2\n}\n'), ['"a": 1'])
