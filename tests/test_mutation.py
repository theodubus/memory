import json
import shutil
import tempfile
import unittest
from pathlib import Path

from socle import config, mutation
from tests.projet_d_essai import git


def projet(caps, parser="cargo-mutants"):
    p = config.Projet(racine=Path("."))
    p.adaptateur = {"capabilities": {"mutation": {"command": "x", "parser": parser}}}
    p.garde_fous = {"mutation": {"caps": caps}}
    return p


class TestVerdict(unittest.TestCase):
    """Des cas fabriqués, rejoués sur le verdict générique : un survivant
    sous son plafond, au-dessus, un module absent, un analyseur inconnu."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp())
        out = self.dossier / "eval/mutants.out"
        out.mkdir(parents=True)
        (out / "missed.txt").write_text("src/parse.rs:10:5: replace + with -\nsrc/parse.rs:12:5: replace > with >=\n")
        (out / "caught.txt").write_text("src/parse.rs:20:5: replace x\nsrc/table.rs:3:1: replace y\n")

    def tearDown(self):
        shutil.rmtree(self.dossier)

    def test_hausse_casse(self):
        r = mutation.verdict(projet({"src/parse.rs": {"max": 1}, "src/table.rs": {"max": 0}}), self.dossier)
        self.assertFalse(r.reussi)
        self.assertIn("2 survivant(s) pour un plafond de 1", r.erreurs()[0].message)

    def test_egalite_passe_et_baisse_signalee(self):
        r = mutation.verdict(projet({"src/parse.rs": {"max": 2}, "src/table.rs": {"max": 1}}), self.dossier)
        self.assertTrue(r.reussi)
        self.assertTrue(any("resserrer" in c.message for c in r.constats))

    def test_module_jamais_balaye_casse(self):
        r = mutation.verdict(projet({"src/parse.rs": {"max": 2}, "src/score.rs": {"max": 0}}), self.dossier)
        self.assertEqual([c.message.split(" :")[0] for c in r.erreurs()], ["src/score.rs"])

    def test_une_ligne_de_cargo_mutants_repetee_compte_une_fois(self):
        # Deux balayages gardés côte à côte (`mutants.out`, `mutants.out.old`) redisent les mêmes mutants.
        shutil.copytree(self.dossier / "eval/mutants.out", self.dossier / "eval/mutants.out.old")
        res = mutation.lire_cargo_mutants(self.dossier)
        self.assertEqual(res, {"src/parse.rs": {"survivants": 2, "attrapes": 1}, "src/table.rs": {"attrapes": 1}})

    def test_plafond_vide_casse(self):
        self.assertFalse(mutation.verdict(projet({}), self.dossier).reussi)

    def test_lecteur_inconnu_casse(self):
        self.assertFalse(mutation.verdict(projet({"src/parse.rs": {"max": 9}}, parser="?"), self.dossier).reussi)


class TestCouverture(unittest.TestCase):
    """`mutation.couverture` : un module qui porte du code est au cliquet ; un
    module « à mesurer » n'y est qu'un avertissement (B-0034, P1)."""

    def verifier(self, caps, sources):
        from types import SimpleNamespace

        from socle.checks_tests import couverture_mutation
        from socle.report import Rapport

        p = projet(caps)
        p.adaptateur["capabilities"]["mutation"].update(modules=["src/**/*.rs"], has_code=r"\bfn\b")
        ctx = SimpleNamespace(projet=p, fichiers=list(sources), lire=sources.get)
        r = Rapport()
        couverture_mutation(ctx, r)
        return r

    def test_hors_du_cliquet_casse(self):
        r = self.verifier({}, {"src/parse.rs": "fn f() {}\n"})
        self.assertIn("module hors du cliquet", r.erreurs()[0].message)

    def test_a_mesurer_avertit(self):
        r = self.verifier({"src/parse.rs": {"pending": True}}, {"src/parse.rs": "fn f() {}\n"})
        self.assertTrue(r.reussi)
        self.assertIn("module à mesurer", r.constats[0].message)

    def test_sans_code_rien(self):
        self.assertEqual(self.verifier({}, {"src/vide.rs": "// rien\n"}).constats, [])


class TestAMesurer(unittest.TestCase):
    """B-0034, P1 : un module « à mesurer » n'a pas de plafond ; le verdict
    dit son compte, et `poser` l'écrit dans les garde-fous."""

    GARDE_FOUS = '[mutation.caps]\n"src/score.rs" = { pending = true }\n"src/table.rs" = { pending = true }\n'

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp())
        out = self.dossier / "eval/mutants.out"
        out.mkdir(parents=True)
        (out / "missed.txt").write_text("src/score.rs:10:5: replace + with -\n")
        (out / "caught.txt").write_text("src/table.rs:3:1: replace y\n")
        (self.dossier / ".socle").mkdir()
        (self.dossier / ".socle/guardrails.toml").write_text(self.GARDE_FOUS)

    def tearDown(self):
        shutil.rmtree(self.dossier)

    def projet(self):
        import tomllib

        p = projet(tomllib.loads((self.dossier / ".socle/guardrails.toml").read_text())["mutation"]["caps"])
        p.racine = self.dossier
        return p

    def test_un_module_a_mesurer_ne_casse_pas(self):
        r = mutation.verdict(self.projet(), self.dossier)
        self.assertTrue(r.reussi)
        self.assertTrue(any("src/score.rs : à mesurer — 1 survivant(s)" in c.message for c in r.constats))

    def test_poser_ecrit_le_plafond_mesure(self):
        mutation.verdict(self.projet(), self.dossier, poser=True)
        texte = (self.dossier / ".socle/guardrails.toml").read_text()
        self.assertIn('"src/table.rs" = { max = 0 }', texte)
        self.assertRegex(texte, r'"src/score.rs" = \{ max = 1, reason = "mesuré le [\d-]+ : 1 survivant\(s\)" \}')
        self.assertTrue(mutation.verdict(self.projet(), self.dossier).reussi)

    def test_poser_ecrit_la_raison_dans_la_langue_du_projet(self):
        # B-0059 : la raison suit la langue des messages, et se relit.
        from socle import messages

        with messages.dans("en"):
            mutation.verdict(self.projet(), self.dossier, poser=True)
        texte = (self.dossier / ".socle/guardrails.toml").read_text()
        self.assertRegex(texte, r'"src/score.rs" = \{ max = 1, reason = "measured on [\d-]+: 1 survivor\(s\)" \}')
        self.assertTrue(mutation.verdict(self.projet(), self.dossier).reussi)

    def test_cmd_mutation_verdict_avec_poser(self):
        import argparse
        import io
        from contextlib import redirect_stdout
        from unittest import mock

        from socle import cli

        with mock.patch.object(cli, "_projet", return_value=self.projet()), redirect_stdout(io.StringIO()) as flux:
            code = cli.cmd_mutation_verdict(argparse.Namespace(results=str(self.dossier), poser=True))
        self.assertEqual(code, 0, flux.getvalue())
        self.assertIn("plafond posé", flux.getvalue())
        self.assertIn('"src/table.rs" = { max = 0 }', (self.dossier / ".socle/guardrails.toml").read_text())

    def test_poser_plafonds_ne_touche_que_les_modules_a_mesurer(self):
        gf = self.dossier / ".socle/guardrails.toml"
        gf.write_text(self.GARDE_FOUS + '"src/x.rs" = { max = 4, reason = "équivalents" }\n')
        mutation.poser_plafonds(self.projet(), {"src/score.rs": 0, "src/x.rs": 0})
        self.assertIn('"src/x.rs" = { max = 4, reason = "équivalents" }', gf.read_text())
        self.assertIn('"src/score.rs" = { max = 0 }', gf.read_text())

    def test_poser_les_autres_formes_de_cle(self):
        """Relevé de la passe de recul, F : une clé entre guillemets simples,
        ou une table, était annoncée posée sans être écrite."""
        import tomllib

        gf = self.dossier / ".socle/guardrails.toml"
        gf.write_text("[mutation.caps]\n'src/score.rs' = { pending = true }\n\n"
                      '[mutation.caps."src/table.rs"]\npending = true\nreason = "pas encore balayé"\n')
        self.assertEqual(mutation.poser_plafonds(self.projet(), {"src/score.rs": 1, "src/table.rs": 0}), [])
        caps = tomllib.loads(gf.read_text())["mutation"]["caps"]
        self.assertEqual(caps["src/score.rs"]["max"], 1)
        self.assertEqual(caps["src/table.rs"], {"max": 0})

    def test_un_plafond_non_ecrit_est_dit(self):
        gf = self.dossier / ".socle/guardrails.toml"
        gf.write_text('[mutation]\ncaps = { "src/score.rs" = { pending = true }, "src/table.rs" = { pending = true } }\n')
        self.assertEqual(sorted(mutation.poser_plafonds(self.projet(), {"src/score.rs": 1, "src/table.rs": 0})),
                         ["src/score.rs", "src/table.rs"])
        r = mutation.verdict(self.projet(), self.dossier, poser=True)
        self.assertTrue(any("plafond annoncé mais non écrit" in c.message for c in r.erreurs()))


class TestSansMutant(unittest.TestCase):
    """B-0569 : Stryker omet de son rapport un fichier qu'il a lu sans y créer
    de mutant, et le verdict le disait jamais balayé. Le rapport est celui de
    Stryker 10.3 sur un projet jetable, son en-tête réduit : `settings.ts`
    n'a que des types et un import."""

    RAPPORT = Path(__file__).parent / "donnees/adaptateurs/mutation/stryker-sans-mutant/reports/mutation/mutation.json"
    MODULES = ("src/calc.ts", "src/settings.ts", "src/oublie.ts", "src/partiel.ts", "src/genere/types.ts")

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.racine)
        for m in self.MODULES:
            (self.racine / m).parent.mkdir(parents=True, exist_ok=True)
            (self.racine / m).write_text("// un module\n")
        self.rapport = self.racine / "reports/mutation/mutation.json"
        self.rapport.parent.mkdir(parents=True)
        shutil.copy(self.RAPPORT, self.rapport)

    def verdict(self, caps, parser="stryker", poser=False):
        p = projet(caps, parser)
        p.racine = self.racine
        return mutation.verdict(p, self.racine, poser=poser)

    def lus(self, *motifs, ecartes=(), module="src/settings.ts"):
        self.rapport.write_text(json.dumps({"files": {}, "config": {"mutate": list(motifs),
                                                                    "ignorePatterns": list(ecartes)}}))
        return mutation.lus_par_stryker(self.racine, [module]) == {module}

    def test_le_module_de_l_issue_avertit_et_ne_casse_plus(self):
        r = self.verdict({"src/calc.ts": {"max": 0}, "src/settings.ts": {"max": 0}})
        self.assertTrue(r.reussi, [c.message for c in r.erreurs()])
        self.assertEqual([c.message for c in r.constats],
                         ["src/settings.ts : rien à muter — le balayage l'a lu, et n'y a créé aucun mutant"])

    def test_un_module_que_stryker_n_a_pas_lu_casse_toujours(self):
        # Exclu par un motif, désigné pour deux lignes seulement, écarté par `ignorePatterns`.
        for module in ("src/oublie.ts", "src/partiel.ts", "src/genere/types.ts"):
            with self.subTest(module=module):
                r = self.verdict({"src/calc.ts": {"max": 0}, module: {"max": 0}})
                self.assertEqual([c.message.split(" :")[0] for c in r.erreurs()], [module])
                self.assertIn("aucun résultat", r.erreurs()[0].message)

    def test_un_module_disparu_casse_toujours(self):
        (self.racine / "src/settings.ts").unlink()
        self.assertFalse(self.verdict({"src/settings.ts": {"max": 0}}).reussi)

    def test_un_rapport_absent_ou_sans_ses_motifs_ne_prouve_rien(self):
        caps = {"src/settings.ts": {"max": 0}}
        for texte in ('{"files": {}}', '{"files": {}, "config": {}}', "[]", "coupé"):
            self.rapport.write_text(texte)
            self.assertFalse(self.verdict(caps).reussi, texte)
        self.rapport.unlink()
        self.assertFalse(self.verdict(caps).reussi)

    def test_un_autre_outil_casse_toujours(self):
        self.assertFalse(self.verdict({"src/settings.ts": {"max": 0}}, parser="gremlins").reussi)

    def test_un_fichier_liste_sans_mutant_est_lu(self):
        self.rapport.write_text('{"files": {"/projet/src/settings.ts": {"mutants": []}}}')
        r = self.verdict({"src/settings.ts": {"max": 0}})
        self.assertTrue(r.reussi)
        self.assertIn("rien à muter", r.constats[0].message)

    def test_a_mesurer_il_recoit_un_plafond_nul(self):
        gf = self.racine / ".socle/guardrails.toml"
        gf.parent.mkdir()
        gf.write_text('[mutation.caps]\n"src/settings.ts" = { pending = true }\n')
        self.assertTrue(self.verdict({"src/settings.ts": {"pending": True}}, poser=True).reussi)
        self.assertIn('"src/settings.ts" = { max = 0 }', gf.read_text())

    def test_un_plafond_non_nul_se_resserre(self):
        r = self.verdict({"src/settings.ts": {"max": 3, "reason": "mesuré"}})
        self.assertTrue(r.reussi)
        self.assertIn("resserrer le plafond", r.constats[0].message)

    def test_le_dernier_motif_qui_s_applique_l_emporte(self):
        self.assertTrue(self.lus("src/**/*.ts"))
        self.assertFalse(self.lus("src/**/*.ts", "!src/settings.ts"))
        self.assertTrue(self.lus("src/**/*.ts", "!src/*.ts", "src/settings.ts"))
        self.assertFalse(self.lus("src/settings.ts:1-3"))
        self.assertTrue(self.lus("src/settings.ts", "src/settings.ts:1:0-3:4"))
        self.assertFalse(self.lus("src/settings.ts", "!src/settings.ts:1-3"))

    def test_un_module_que_stryker_ecarte_n_est_pas_lu(self):
        # `ignorePatterns` : par son seul nom, sans égard aux majuscules, points compris.
        module = "src/.Genere/types.ts"
        for ecarte in (".genere", "*GENERE", "/src/.genere/", "src/*", "Types.ts", "**/types.*", "{/a,/src}",
                       "src/!(.genere)"):
            with self.subTest(ecarte=ecarte):
                self.assertFalse(self.lus("src/.Genere/*.ts", ecartes=["dist", ecarte], module=module))
        self.assertTrue(self.lus("src/.Genere/*.ts", ecartes=["dist", "genere", "/types"], module=module))

    def test_un_motif_illisible_laisse_le_rouge(self):
        for motif in ("src/[user-id]/**", "src/[[:upper:]]*/**", "src/part{1..2}/**", "/projet/src/ui/**", "src//ui/**",
                      "src/a/../ui/**"):
            with self.subTest(motif=motif):
                self.assertFalse(self.lus("src/**/*.ts", f"!{motif}"))
                self.assertFalse(self.lus("src/**/*.ts", ecartes=[motif.replace("/projet/src", "src\\")]))
                self.assertFalse(self.lus(motif))
                self.assertTrue(self.lus(f"!{motif}", "src/**/*.ts"))
        self.assertFalse(self.lus("src/**/*.ts", "!src\\set*"))

    def test_un_motif_illisible_ne_casse_pas_les_autres_modules(self):
        d = json.loads(self.RAPPORT.read_text())
        d["config"]["mutate"].append("!src/app/[user-id]/**")
        self.rapport.write_text(json.dumps(d))
        self.assertTrue(self.verdict({"src/calc.ts": {"max": 0}}).reussi)
        self.assertIn("aucun résultat", self.verdict({"src/settings.ts": {"max": 0}}).erreurs()[0].message)

    def test_les_motifs_se_lisent_comme_minimatch(self):
        """Ce que rend minimatch 10.2, la bibliothèque de Stryker, sur ces
        chemins ; les deux premiers motifs sont ceux par défaut de Stryker."""
        chemins = ["src/settings.ts", "src/ui/Board.tsx", "src/calc.test.ts", "src/calc.Test.ts", "src/types.d.ts",
                   "src/__tests__/aide.ts", "src/.cache/x.ts", "lib/b.js", "app/a.ts", "src/README"]
        extensions = ".+(cjs|mjs|js|ts|mts|cts|jsx|tsx|html|vue|svelte)"
        cas = {
            "{src,lib}/**/!(*.+(s|S)pec|*.+(t|T)est)" + extensions: [0, 1, 4, 5, 7],
            "{src,lib}/**/__tests__/**/*" + extensions: [5],
            "./src/**/*.ts": [0, 2, 3, 4, 5],
            "src/*.ts": [0, 2, 3, 4],
            "src/**/*.{ts,tsx}": [0, 1, 2, 3, 4, 5],
            "src/**/*.[jt]s?(x)": [0, 1, 2, 3, 4, 5],
            "src/!(*.d|*.test).ts": [0, 3],
            "**/[!a-z]*": [1, 9],
            "src/**": [0, 1, 2, 3, 4, 5, 9],
            "src/@(ui|types)/*": [1],
            "s?c/*(R|E|A|D|M)": [9],
            "src": [],
        }
        for motif, attendus in cas.items():
            with self.subTest(motif=motif):
                lu = mutation._motif_de_stryker(motif)
                self.assertEqual([k for k, c in enumerate(chemins) if lu.match(c)], attendus)


class TestMutmut(unittest.TestCase):
    """La sortie réelle de `mutmut results --all true` sur le projet jetable
    du jalon 6 (`tests/donnees/mutmut-results.txt`), puis les cas qu'il
    n'avait pas : statuts rares, méthodes, paquets, disposition `src/`."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp())
        shutil.copy(Path(__file__).parent / "donnees/mutmut-results.txt", self.dossier / "mutmut-results.txt")

    def tearDown(self):
        shutil.rmtree(self.dossier)

    def test_sortie_reelle(self):
        c = mutation.lire_mutmut(self.dossier)["romains/conversion.py"]
        self.assertEqual((c["attrapes"], c["survivants"], c["expires"]), (25, 3, 6))
        self.assertTrue(mutation.verdict(projet({"romains/conversion.py": {"max": 3}}, "mutmut"), self.dossier).reussi)
        r = mutation.verdict(projet({"romains/conversion.py": {"max": 2}}, "mutmut"), self.dossier)
        self.assertIn("3 survivant(s) pour un plafond de 2", r.erreurs()[0].message)

    def test_un_mutant_non_prouve_attrape_compte_comme_survivant(self):
        (self.dossier / "autre").mkdir()
        (self.dossier / "autre/mutmut-results.txt").write_text(
            "    calc.x_f__mutmut_1: not checked\n"
            "    calc.x_f__mutmut_2: check was interrupted by user\n"
            "    calc.x_f__mutmut_3: un statut que mutmut n'avait pas\n"
            "    calc.x_f__mutmut_4: caught by type check\n"
            "    calc.x_f__mutmut_5: segfault\n")
        c = mutation.lire_mutmut(self.dossier)["calc.py"]
        self.assertEqual((c["survivants"], c["attrapes"], c["expires"]), (3, 1, 1))

    def test_methodes_paquets_et_disposition_src(self):
        (self.dossier / "mutmut-results.txt").write_text(
            "    romains.xǁConvertisseurǁconvertir__mutmut_1: survived\n"
            "    romains.x_aide__mutmut_1: killed\n")
        res = mutation.lire_mutmut(self.dossier)
        self.assertEqual(res["romains.py"]["survivants"], 1)
        self.assertEqual(res["romains/__init__.py"]["attrapes"], 1)
        self.assertEqual(res["src/romains/__init__.py"]["survivants"], 1)

    def test_un_module_qui_commence_par_x(self):
        """Relevé de la passe de recul, F : `pkg.x_util.x_f` comptait pour
        `pkg`, coupé au premier `.x_`."""
        (self.dossier / "mutmut-results.txt").write_text("    pkg.x_util.x_f__mutmut_1: survived\n")
        res = mutation.lire_mutmut(self.dossier)
        self.assertEqual(res["pkg/x_util.py"]["survivants"], 1)
        self.assertNotIn("pkg.py", res)


class TestCopiesDeTravail(unittest.TestCase):
    """B-0560 : dans turtle_survival, le rapport laissé par un sous-agent dans
    `.claude/worktrees/` s'ajoutait à celui du projet, 2 672 survivants au
    lieu de 1 336."""

    DONNEES = Path(__file__).parent / "donnees"
    RAPPORT_PIT = ("<mutations><mutation status='SURVIVED'><sourceFile>Calc.kt</sourceFile>"
                   "<mutatedClass>essai.Calc</mutatedClass></mutation></mutations>")

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        source = self.racine / "src/main/kotlin/essai/Calc.kt"
        source.parent.mkdir(parents=True)
        source.write_text("package essai\n")
        git(self.racine, "init", "-q", "-b", "main")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-q", "-m", "Départ")

    def rapports(self, outil: str, copie: bool) -> dict[str, str]:
        """Le rapport d'un outil. Celui de la copie diffère quand le lecteur
        ne garde qu'une fois deux rapports identiques."""
        def lu(chemin):
            return (self.DONNEES / chemin).read_text(encoding="utf-8")

        return {
            "cargo-mutants": {"mutants.out/missed.txt": f"src/parse.rs:{11 if copie else 10}:5: replace + with -\n"},
            "mutmut": {"mutmut-results.txt": lu("mutmut-results.txt")},
            "stryker": {"reports/mutation/mutation.json":
                        lu("adaptateurs/mutation/stryker/reports/mutation/mutation.json")},
            "gremlins": {"gremlins.json": lu("adaptateurs/mutation/gremlins/gremlins.json")},
            "pit": {"build/reports/pitest/mutations.xml": self.RAPPORT_PIT},
            "mutant": ({".mutant/results/0192-copie.json":
                        lu("adaptateurs/mutation/mutant/.mutant/results/0190-ancienne.json")} if copie else
                       {".mutant/results/0191-recente.json":
                        lu("adaptateurs/mutation/mutant/.mutant/results/0191-recente.json")}),
            "infection": {"infection.json": lu("adaptateurs/mutation/infection/infection.json")},
        }[outil]

    def poser(self, dossier: Path, outil: str, copie: bool = False):
        for chemin, texte in self.rapports(outil, copie).items():
            (dossier / chemin).parent.mkdir(parents=True, exist_ok=True)
            (dossier / chemin).write_text(texte, encoding="utf-8")

    def test_un_rapport_dans_une_copie_ne_change_aucun_compte(self):
        worktree, clone = self.racine / ".claude/worktrees/agent-x", self.racine / "essais/clone"
        for outil, lecteur in mutation.LECTEURS.items():
            self.poser(self.racine, outil)
        attendus = {outil: lecteur(self.racine) for outil, lecteur in mutation.LECTEURS.items()}
        self.assertEqual(attendus["pit"]["src/main/kotlin/essai/Calc.kt"], {"survivants": 1})
        git(self.racine, "worktree", "add", "-q", "-b", "agent-x", str(worktree))
        git(self.racine, "clone", "-q", str(self.racine), str(clone))
        for outil, lecteur in mutation.LECTEURS.items():
            for copie in (worktree, clone):
                with self.subTest(outil=outil, copie=copie.name):
                    self.poser(copie, outil, copie=True)
                    self.assertTrue(attendus[outil])
                    self.assertEqual(lecteur(self.racine), attendus[outil])

    def test_dans_sa_copie_un_sous_agent_lit_son_propre_rapport(self):
        worktree = self.racine / ".claude/worktrees/agent-x"
        git(self.racine, "worktree", "add", "-q", "-b", "agent-x", str(worktree))
        self.poser(worktree, "stryker")
        self.assertEqual(mutation.lire_stryker(worktree)["src/calc.js"]["survivants"], 2)

    def test_un_sous_module_fait_partie_du_projet(self):
        module = self.racine / "lib"
        module.mkdir()
        # Le sous-module d'un worktree : son `.git` nomme les deux dossiers.
        for cible in ("../.git/modules/lib", "/projet/.git/worktrees/agent-x/modules/lib"):
            (module / ".git").write_text(f"gitdir: {cible}\n")
            self.poser(module, "stryker")
            self.assertEqual(mutation.lire_stryker(self.racine)["src/calc.js"]["survivants"], 2, cible)


if __name__ == "__main__":
    unittest.main()
