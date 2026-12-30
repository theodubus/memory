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
