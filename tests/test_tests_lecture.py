import re
import tomllib
import unittest
from pathlib import Path

from socle import tests_reader as tests_lecture

ADAPTATEURS = Path(__file__).resolve().parent.parent / "engine/socle/adapters"


def cfg(langage):
    return tomllib.loads((ADAPTATEURS / f"{langage}.toml").read_text(encoding="utf-8"))["tests"]


DONNEES = Path(__file__).resolve().parent / "donnees"
# Hors des fichiers de test : sinon le contrôle des tests creux y verrait de
# vrais tests sans assertion.
RUST = (DONNEES / "exemple.rs.txt").read_text(encoding="utf-8")

PYTHON = (DONNEES / "exemple.py.txt").read_text(encoding="utf-8")


def analyser(langage, texte):
    c = cfg(langage)
    fonctions = tests_lecture.extraire(texte, "x", c)
    assertion = re.compile(c["assertion"])
    aides = tests_lecture.aides_qui_affirment(fonctions, assertion)
    return c, fonctions, assertion, aides


class TestRust(unittest.TestCase):
    def setUp(self):
        self.c, self.f, self.assertion, self.aides = analyser("rust", RUST)
        self.par_nom = {f.nom: f for f in self.f}

    def test_tests_reconnus(self):
        self.assertEqual(sorted(f.nom for f in self.f if f.est_test),
                         ["lent", "lent_mais_motive", "produit_un", "rien", "tautologie"])

    def test_assertion_par_aide(self):
        self.assertIn("verifie", self.aides)
        self.assertTrue(tests_lecture.affirme(self.par_nom["produit_un"], self.assertion, self.aides))

    def test_sans_assertion_malgre_l_accolade_dans_la_chaine(self):
        self.assertFalse(tests_lecture.affirme(self.par_nom["rien"], self.assertion, self.aides))

    def test_ignore_sans_et_avec_raison(self):
        ignore, raison = re.compile(self.c["ignore"]), re.compile(self.c["ignore_reason"])
        lent, motive = self.par_nom["lent"], self.par_nom["lent_mais_motive"]
        self.assertTrue(any(ignore.search(a) for a in lent.attributs))
        self.assertFalse(any(raison.search(a) for a in lent.attributs))
        self.assertTrue(any(raison.search(a) for a in motive.attributs))

    def test_tautologie(self):
        motifs = [re.compile(t) for t in self.c["tautology"]]
        corps = self.par_nom["tautologie"].corps
        self.assertTrue(any(m.search(corps) for m in motifs))
        self.assertFalse(any(m.search(self.par_nom["lent"].corps) for m in motifs))

    def test_zones_de_test_du_module(self):
        # Le module de tests entier, ses aides comprises ; un test hors du
        # module, depuis son commentaire et son attribut.
        texte = ("pub fn double(x: i32) -> i32 {\n    2 * x\n}\n\n// hors module\n#[test]\nfn seul() {\n"
                 "    assert_eq!(double(1), 2);\n}\n\n#[cfg(test)]\nmod tests {\n    use super::*;\n\n"
                 "    fn aide() -> i32 { 3 }\n\n    #[test]\n    fn trois() {\n        assert_eq!(double(aide()), 6);\n"
                 "    }\n}\n")
        lignes = texte.splitlines()
        zones = sorted(tests_lecture.zones_de_test(texte, "x", cfg("rust")))
        self.assertEqual([lignes[d:f] for d, f in zones][:2],
                         [lignes[4:9], lignes[10:21]])
        self.assertEqual(lignes[10], "#[cfg(test)]")
        self.assertEqual(lignes[20], "}")

    def zones(self, texte):
        lignes = texte.splitlines()
        return ["\n".join(lignes[d:f]) for d, f in sorted(tests_lecture.zones_de_test(texte, "x", self.c))]

    def test_un_cfg_test_ne_couvre_que_l_item_qu_il_marque(self):
        """B-0490 : sur un champ ou une instruction, la zone prenait le bloc
        suivant entier, du code, pour du test."""
        suite = "\nimpl Search {\n    fn cherche(&self) -> u8 {\n        1\n    }\n}\n"
        marque = "    #[cfg(test)]\n"
        for item in ("    path_base: usize,", "    pub(crate) vus: HashMap<String, Vec<u8>>,",
                     "    vus: HashMap<\n        String,\n        u8,\n    >,", "    dernier: u8",
                     "    Variante { a: u8, b: u8 },", "    #[allow(dead_code)]\n    // un {\n    x: u8,",
                     "    /* un {\n       deux */\n    x: u8,", "    #[doc(\n        hidden\n    )]\n    x: u8,"):
            with self.subTest(champ=item):
                self.assertEqual(self.zones(f"struct Search {{\n    a: u8,\n{marque}{item}\n}}\n{suite}"),
                                 [marque + item])
        for item in ("    self.compte += 1;", "    let x = S { a: 1, b: 2 };",
                     "    let f = |a: u8, b: u8| {\n        a\n    };",
                     "    let f = &mut |a: u8, b: u8| {\n        a\n    };",
                     "    let y = if a {\n        1\n    } else {\n        2\n    };", "    {\n        vu();\n    }",
                     "    let z = {\n        1\n    }\n    .max(2);", "    use a::{b, c};",
                     '    ouvre("r", {\n        "w"\n    });', "    if a < b {\n        vu();\n    }"):
            with self.subTest(instruction=item):
                self.assertEqual(self.zones(f"fn f() {{\n{marque}{item}\n    g(1);\n}}\n{suite}"), [marque + item])
        for item in ("mod tests;", "use std::fmt;", "const N: [u8; 2] = [1, 2];",
                     "type S<A, B> = Vue<\n    A,\n    <B as X>::Cle,\n    <<B as X>::Cle as Y>::Valeur,\n>;"):
            with self.subTest(item=item):
                self.assertEqual(self.zones(f"#[cfg(test)]\n{item}\n{suite}"), [f"#[cfg(test)]\n{item}"])
        self.assertEqual(self.zones(f"fn f() {{\n    match a {{\n{marque}        A => {{\n            1\n        }}\n"
                                    f"        B => 2,\n    }}\n}}\n{suite}"),
                         [f"{marque}        A => {{\n            1\n        }}"])

    def test_un_litteral_apres_un_bloc_marque_commence_un_autre_item(self):
        """Revue de L-0103 : effacé par des espaces, `"prod" =>` se lisait
        comme la suite du bras marqué."""
        for marque, autre in (('"essai"', '"prod"'), ("'a'", "'b'")):
            with self.subTest(marque=marque):
                bras = f"        #[cfg(test)]\n        {marque} => {{\n            1\n        }}"
                self.assertEqual(self.zones(f"fn f() {{\n    match s {{\n{bras}\n        {autre} => {{\n            2\n"
                                            "        }\n        _ => 0,\n    }\n}\n"), [bras])
        bloc = "    #[cfg(test)]\n    {\n        vu();\n    }"
        self.assertEqual(self.zones(f'fn f() -> String {{\n{bloc}\n    "x".to_string()\n}}\n'), [bloc])

    def test_une_virgule_dans_une_chaine_de_plusieurs_lignes_ne_finit_rien(self):
        for item in ('const SQL: &str = "\n    SELECT a, b;\n    FROM t\n";',
                     'const M: &str = "un, \\\n    deux, \\"trois\\", \\\n    quatre";',
                     'const J: &str = r#"{\n  "a": 1, "b": 2;\n"#;', 'const K: &str = r#"{"a": "b, c";"#;',
                     'static T: (&str, u8) = ("a,\n  b", 2);'):
            with self.subTest(item=item):
                self.assertEqual(self.zones(f"#[cfg(test)]\n{item}\nfn g() {{\n    1\n}}\n"), [f"#[cfg(test)]\n{item}"])

    def test_un_cfg_test_couvre_en_entier_un_item_a_accolades(self):
        corps = " {\n    fn aide(&self) -> (u8, u8) {\n        (1, 2)\n    }\n\n    const A: u8 = 1;\n}"
        for tete in ("mod tests", "pub(crate) mod tests", "#[allow(dead_code)]\nmod tests", "// dit { et ;\nmod tests",
                     "impl<A, B> Vue<A, B> for S<A, B>", "impl<A, B> Vue for S<A, B>\nwhere\n    A: X,\n    B: Y,\n",
                     "trait Vue", "impl<I: Iterator> Vue<<I as Iterator>::Item, I> for S<I>"):
            with self.subTest(tete=tete):
                item = f"#[cfg(test)]\n{tete}{corps}"
                self.assertEqual(self.zones(f"fn f() {{}}\n\n{item}\n\nfn g() {{\n    1\n}}\n"), [item])
        item = "#[cfg(test)]\nfn aide(a: [u8; 2], b: u8) -> Result<u8, E> {\n    Ok(1)\n}"
        self.assertEqual(self.zones(f"{item}\nfn g() {{\n    1\n}}\n"), [item])
        item = ("#[cfg(test)]\nfn aide<I: Iterator>(mut i: I) -> Result<<I as Iterator>::Item, String> {\n"
                '    i.next().ok_or("vide".to_string())\n}')
        self.assertEqual(self.zones(f"{item}\nfn g() {{\n    1\n}}\n"), [item])
        self.assertEqual(self.zones("#[cfg(test)]\nmod t {\n    fn a() {}\n} /* fin */\nfn g() {}\n"),
                         ["#[cfg(test)]\nmod t {\n    fn a() {}\n} /* fin */"])
        self.assertEqual(self.zones("#[cfg(test)] mod t {\n    fn a() {}\n}\nfn g() {}\n"),
                         ["#[cfg(test)] mod t {\n    fn a() {}\n}"])


class TestFonctionDansUneChaine(unittest.TestCase):
    """B-0025 : le banc garde le code de ses projets d'essai dans des
    chaînes ; un `def` en début de ligne, dans une chaîne de plusieurs
    lignes, était lu comme une fonction publique, qu'aucun test ne nomme."""

    def test_un_def_dans_une_chaine_n_est_pas_une_fonction(self):
        texte = (
            "# l'apostrophe d'un commentaire n'ouvre pas de chaîne\n"
            'PROJET = """\n'
            "def echelle(x):\n"
            "    return 3 * x\n"
            '"""\n'
            "\n"
            "def vraie(x):\n"
            "    '''Sa docstring, sur une ligne.'''\n"
            "    return x\n"
            "\n"
            "AUTRE = '''\n"
            "def fausse():\n"
            "    pass\n"
            "'''\n"
            "def aussi_vraie():\n"
            "    return 'une chaîne d\\'une ligne'\n"
        )
        noms = [f.nom for f in tests_lecture.extraire(texte, "x.py", cfg("python"))]
        self.assertEqual(noms, ["vraie", "aussi_vraie"])

    def test_sans_commentaires_declares_les_chaines_ne_cachent_rien(self):
        # Une apostrophe de commentaire ouvrirait une chaîne fantôme jusqu'à
        # la suivante : sans `line_comment`, les chaînes ne comptent pas.
        sans = {k: v for k, v in cfg("python").items() if k not in ("block_comment", "line_comment")}
        texte = "# l'apostrophe\ndef a():\n    pass\n# d'autres\ndef b():\n    pass\n"
        self.assertEqual([f.nom for f in tests_lecture.extraire(texte, "x.py", sans)], ["a", "b"])


class TestPython(unittest.TestCase):
    def setUp(self):
        self.c, self.f, self.assertion, self.aides = analyser("python", PYTHON)
        self.par_nom = {f.nom: f for f in self.f}

    def test_corps_par_indentation(self):
        self.assertEqual(self.par_nom["test_vide"].corps.strip(), "double(3)  # aucune assertion")

    def test_assertions(self):
        self.assertTrue(tests_lecture.affirme(self.par_nom["test_via_aide"], self.assertion, self.aides))
        self.assertFalse(tests_lecture.affirme(self.par_nom["test_vide"], self.assertion, self.aides))

    def test_une_raison_apres_une_condition_qui_appelle(self):
        # L6 : `skipIf(os.environ.get(X), "raison")` passait pour sans raison.
        raison = re.compile(self.c["ignore_reason"])
        self.assertTrue(raison.search("@unittest.skipIf(os.environ.get(X), 'la CI le lance')"))
        self.assertFalse(raison.search("@unittest.skipIf(os.environ.get(X))"))
        # Une raison entre guillemets doubles qui contient une apostrophe.
        self.assertTrue(raison.search("@unittest.skip(\"l'API est en panne\")"))

    def test_enonces_entiers_et_normalises(self):
        lignes = ["x = 1", "self.assertEqual(", "    double(2),", "    4,", ")", "assert y // 2 == 'a b'"]
        enonces = tests_lecture.enonces(lignes, self.assertion, self.c)
        self.assertEqual(enonces, {"self.assertEqual(double(2),4)": ["self.assertEqual("],
                                   "asserty//2=='a b'": ["assert y // 2 == 'a b'"]})

    def test_skip(self):
        ignore, raison = re.compile(self.c["ignore"]), re.compile(self.c["ignore_reason"])
        nu, motive = self.par_nom["test_saute"], self.par_nom["test_saute_motive"]
        self.assertTrue(any(ignore.search(a) for a in nu.attributs))
        self.assertFalse(any(raison.search(a) for a in nu.attributs))
        self.assertTrue(any(raison.search(a) for a in motive.attributs))

    def test_tautologie(self):
        motifs = [re.compile(t) for t in self.c["tautology"]]
        lignes = self.par_nom["test_tauto"].lignes_corps
        self.assertTrue(any(m.search(l) for m in motifs for l in lignes))


class TestFormesCourantes(unittest.TestCase):
    """Relevé de la passe de recul, F : quatre formes courantes cassaient la
    lecture des tests ; chacune avec un témoin creux, qui le reste."""

    def lire(self, langage, texte) -> dict[str, bool]:
        c = cfg(langage)
        assertion = re.compile(c["assertion"])
        return {f.nom: tests_lecture.affirme(f, assertion, set(), c)
                for f in tests_lecture.extraire(texte, "x", c) if f.est_test}

    def test_un_type_tableau_dans_la_signature_rust(self):
        texte = "#[test]\nfn sig(x: [u8; 4]) {\n    assert_eq!(x[0], 1);\n}\n#[test]\nfn vide() {\n    f();\n}\n"
        self.assertEqual(self.lire("rust", texte), {"sig": True, "vide": False})

    def test_une_fleche_sans_accolades_en_javascript(self):
        texte = 'test("un", () => expect(f()).toBe(1));\ntest("vide", () => f());\n'
        self.assertEqual(self.lire("javascript", texte), {"un": True, "vide": False})

    def test_une_expression_if_end_en_ruby(self):
        texte = ('it "calcule" do\n  r = if a\n    1\n  else\n    2\n  end\n  expect(r).to eq(1)\nend\n'
                 'it "vide" do\n  f\nend\n')
        self.assertEqual(self.lire("ruby", texte), {"calcule": True, "vide": False})

    def test_un_test_python_sur_une_ligne(self):
        texte = ("class T(unittest.TestCase):\n    def test_un(self): self.assertEqual(f(), 1)\n"
                 "    def test_vide(self): f()\n    def test_deux(self):\n        self.assertEqual(g(), 2)\n")
        self.assertEqual(self.lire("python", texte), {"test_un": True, "test_vide": False, "test_deux": True})


class TestNomEntreGuillemets(unittest.TestCase):
    """B-0562, T-0437 : relevé dans turtle_survival (issue 249). Le nom d'un
    test s'arrêtait au premier guillemet venu, l'apostrophe de « l'étoile »
    comprise : deux tests n'en faisaient qu'un, et la raison d'un test
    désactivé se perdait. Il va jusqu'au guillemet qui l'a ouvert."""

    def noms(self, langage, texte) -> list[str]:
        return [f.nom for f in tests_lecture.extraire(texte, "x", cfg(langage)) if f.est_test]

    def test_en_javascript_sous_les_trois_guillemets(self):
        texte = ("test(\"en mode nuit, l'étoile brille\", () => { expect(eclat()).toBe(3); });\n"
                 "test(\"en mode nuit, l'étoile compte pour une\", () => { expect(compte()).toBe(1); });\n"
                 "it('dit \"oui\"', () => { expect(dit()).toBe('oui'); });\n"
                 "it.only(`l'heure \"exacte\"`, () => { expect(heure()).toBe(1); });\n"
                 "test('l\\'eau monte', () => { expect(eau()).toBe(1); });\n")
        self.assertEqual(self.noms("javascript", texte),
                         ["en mode nuit, l'étoile brille", "en mode nuit, l'étoile compte pour une", 'dit "oui"',
                          "l'heure \"exacte\"", "l\\'eau monte"])

    def test_en_ruby_sous_les_deux_guillemets(self):
        texte = ("it \"double l'entrée\" do\n  expect(double(2)).to eq(4)\nend\n"
                 "it \"double l'opposé\" do\n  expect(double(-2)).to eq(-4)\nend\n"
                 "it 'dit \"oui\"' do\n  expect(dit).to eq('oui')\nend\n")
        self.assertEqual(self.noms("ruby", texte), ["double l'entrée", "double l'opposé", 'dit "oui"'])

    def test_la_raison_d_un_test_desactive_se_lit_apres_une_apostrophe(self):
        raison = re.compile(cfg("javascript")["ignore_reason"])
        for ligne, ecrite in (("test.skip(\"l'étoile brille — raison : attend le son\", () => {", True),
                              ("it.skip('dit \"oui\" — reason: later', () => {", True),
                              ("test.skip('l\\'eau monte — raison : attend la marée', () => {", True),
                              ("test.skip(\"l'étoile brille\", () => {", False),
                              # Une raison citée après le nom n'est pas la sienne.
                              ("test.skip(\"l'étoile brille\", { note: 'raison : aucune' }, () => {", False)):
            with self.subTest(ligne=ligne):
                self.assertEqual(bool(raison.search(ligne)), ecrite)


class TestParametresDestructures(unittest.TestCase):
    """B-0409, T-0249 : relevé dans turtle_survival (D-0261). Le corps d'un
    test commençait à la première accolade de sa ligne, celle de la
    déstructuration des fixtures de Playwright (`async ({ page }) => {`) :
    le corps lu se réduisait à ` page }) => {`, et le test passait pour
    creux. Une accolade ouverte dans les parenthèses des paramètres n'est
    pas le corps."""

    def fonctions(self, texte) -> dict[str, tests_lecture.Fonction]:
        return {f.nom: f for f in tests_lecture.extraire(texte, "x.spec.js", cfg("javascript"))}

    def affirme(self, texte) -> dict[str, bool]:
        c = cfg("javascript")
        assertion = re.compile(c["assertion"])
        fonctions = tests_lecture.extraire(texte, "x.spec.js", c)
        aides = tests_lecture.aides_qui_affirment(fonctions, assertion, c)
        return {f.nom: tests_lecture.affirme(f, assertion, aides, c) for f in fonctions if f.est_test}

    def test_les_fixtures_de_playwright_sur_une_ligne(self):
        f = self.fonctions("test('x', async ({ page }) => { expect(1).toBe(1) })\n")["x"]
        self.assertEqual(f.lignes_corps, [" expect(1).toBe(1) })"])
        self.assertEqual(self.affirme("test('x', async ({ page }) => { expect(1).toBe(1) })\n"), {"x": True})

    def test_les_fixtures_de_playwright_sur_plusieurs_lignes(self):
        texte = "test('x', async ({ page }) => {\n  await page.goto('/')\n  expect(1).toBe(1)\n})\n"
        f = self.fonctions(texte)["x"]
        self.assertEqual(f.lignes_corps, ["  await page.goto('/')", "  expect(1).toBe(1)", "})"])
        self.assertEqual(f.fin, 4)
        self.assertEqual(self.affirme(texte), {"x": True})

    def test_une_valeur_par_defaut_destructuree(self):
        texte = "it('x', async ({ a, b } = {}) => {\n  expect(a).toBe(b)\n})\n"
        self.assertEqual(self.fonctions(texte)["x"].lignes_corps, ["  expect(a).toBe(b)", "})"])
        self.assertEqual(self.affirme(texte), {"x": True})

    def test_une_fonction_aux_parametres_destructures(self):
        texte = "function f({ a }) {\n  expect(a).toBe(1)\n}\n"
        f = self.fonctions(texte)["f"]
        self.assertEqual(f.lignes_corps, ["  expect(a).toBe(1)", "}"])
        self.assertEqual(f.fin, 3)

    def test_un_corps_en_expression(self):
        texte = "function aide(page) {\n  expect(page).toBeTruthy()\n}\ntest('x', ({ page }) => aide(page));\n"
        f = self.fonctions(texte)["x"]
        self.assertEqual(f.lignes_corps, ["test('x', ({ page }) => aide(page));"])
        self.assertEqual(self.affirme(texte), {"x": True})

    def test_un_corps_en_expression_sans_point_virgule(self):
        # Revue de L-0066 : seul ou dernier de son fichier, il se lisait vide,
        # ou s'étendait au test suivant.
        texte = ("test('x', ({ page }) => expect(page).toBeTruthy())\n"
                 "test('y', () => expect(1).toBe(1))\ntest('z', async ({ page }) => {\n  expect(2).toBe(2)\n})\n")
        fonctions = self.fonctions(texte)
        self.assertEqual(fonctions["x"].lignes_corps, ["test('x', ({ page }) => expect(page).toBeTruthy())"])
        self.assertEqual(fonctions["y"].lignes_corps, ["test('y', () => expect(1).toBe(1))"])
        self.assertEqual(fonctions["z"].lignes_corps, ["  expect(2).toBe(2)", "})"])
        self.assertEqual(self.affirme("test('x', ({ page }) => expect(page).toBeTruthy())\n"), {"x": True})
        # Une flèche en valeur par défaut, l'accolade du corps sur sa ligne.
        texte = "function f(a = () => 1) {\n  expect(a()).toBe(1)\n}\n"
        self.assertEqual(self.fonctions(texte)["f"].lignes_corps, ["  expect(a()).toBe(1)", "}"])

    def test_les_details_d_un_test_de_playwright(self):
        texte = "test('x', { tag: '@rapide' }, async ({ page }) => {\n  expect(1).toBe(1)\n})\n"
        self.assertEqual(self.fonctions(texte)["x"].lignes_corps, ["  expect(1).toBe(1)", "})"])

    def test_le_cas_simple_se_lit_comme_avant(self):
        texte = "test('x', () => {\n  expect(1).toBe(1)\n})\ntest('vide', () => {\n  f()\n})\n"
        fonctions = self.fonctions(texte)
        self.assertEqual(fonctions["x"].lignes_corps, ["  expect(1).toBe(1)", "})"])
        self.assertEqual(fonctions["vide"].lignes_corps, ["  f()", "})"])
        self.assertEqual(self.affirme(texte), {"x": True, "vide": False})


if __name__ == "__main__":
    unittest.main()
