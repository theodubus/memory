"""`tests.regression` sur un test écrit dans le module qu'il teste, comme
Rust les écrit (B-0051) : refusé à tort à R6, tâche 4, parce que seul un
test d'un fichier de tests se posait sur le commit parent. Le langage est
simulé en Python, pour ne pas dépendre de cargo : le code et ses tests dans
le même fichier, les tests dans une classe qui tient lieu de module."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import time
import unittest
import unittest.mock
from pathlib import Path

from socle import config, context as contexte, checks_tests as controles_tests, hooks, installer as installeur
from socle.report import Rapport
from tests import depots_modeles

CALC = """def double(x):
    return 2 * x


class Tests:
    def test_double(self):
        assert double(2) == 4
"""
# Le correctif : le code, une aide du module de tests et le test qui s'en sert.
CORRIGE = """def double(x):
    return 2 * int(x)


class Tests:
    def entree(self):
        return "3"

    def test_double(self):
        assert double(2) == 4

    def test_double_une_chaine(self):
        assert double(self.entree()) == 6
"""
MODULE = {
    "paths": ["*.py"], "function": r"^\s*def\s+(\w+)\s*\(", "marker_name": "^test", "block": "indent",
    "test_module": r"^class Tests\b",
}
COMMANDE = "python3 -c \"import calc; t = calc.Tests(); [getattr(t, n)() for n in '{names}'.split()]\""

# Un `Corrige:` dans un paragraphe à part, avant les lignes d'attribution :
# git ne le lit pas comme un trailer (B-0348).
MESSAGE_CORRIGE_EGARE = ("Double accepte une chaîne\n\nLe calcul convertit son entrée.\n\nCorrige: T-0001\n\n"
                         "Co-Authored-By: t <t@t>\nClaude-Session: https://example.org/s")


def git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_"))}
    env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)})
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestTestDuModule(unittest.TestCase):
    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-regression-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text(CALC)
        depots_modeles.installer(self.racine)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def corriger(self, texte, message="fix: double accepte une chaîne"):
        (self.racine / "calc.py").write_text(texte)
        git(self.racine, "commit", "-qam", message, "--no-verify")

    def contexte(self, module_command=True):
        projet = config.Projet.charger(self.racine)
        projet.adaptateur["tests"] = MODULE
        if module_command:
            projet.adaptateur["capabilities"]["regression"]["module_command"] = COMMANDE
        return contexte.Contexte(projet, etage="ci", base=self.base, tete="HEAD")

    def erreurs(self, ctx) -> list[str]:
        r = Rapport()
        controles_tests.regression(ctx, r)
        return [c.message for c in r.erreurs("tests.regression")]

    def test_un_test_du_module_prouve_le_correctif(self):
        self.corriger(CORRIGE)
        self.assertEqual(self.erreurs(self.contexte()), [])

    def test_sur_le_parent_seules_les_lignes_de_test_s_appliquent(self):
        self.corriger(CORRIGE)
        fichiers, noms = controles_tests.tests_du_module(self.contexte(), "HEAD~1", "HEAD", ["calc.py"])
        self.assertEqual(noms, ["test_double_une_chaine"])
        self.assertIn("return 2 * x\n", fichiers["calc.py"], "le code du parent reste")
        self.assertIn('return "3"', fichiers["calc.py"], "l'aide du module de tests suit le test")

    def test_un_test_du_module_qui_passe_deja_sur_le_parent_est_refuse(self):
        self.corriger(CORRIGE.replace("double(self.entree()) == 6", "double(3) == 6"))
        erreurs = self.erreurs(self.contexte())
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("passe déjà sur le parent", erreurs[0])

    def test_une_demande_validee_qui_nomme_le_commit_l_admet(self):
        """D-0047 : un correctif dont le test passe sur le parent dans la CI,
        parce que sa preuve dépend de l'environnement, bloquait la PR à jamais ;
        l'humain l'admet par une demande validée qui nomme son commit."""
        from socle import requests as demandes

        self.corriger(CORRIGE.replace("double(self.entree()) == 6", "double(3) == 6"))
        sha = git(self.racine, "rev-parse", "HEAD").strip()
        chemin = self.racine / "memory/requests/D-0001-admettre.md"
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(f"<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Admettre le correctif {sha[:8]}\n\n"
                          "> date : 2026-10-29\n\nSon test ne prouve rien dans la CI.\n\n## Réponses possibles\n\n"
                          "- `valider` — l'admettre.\n- `contexte-insuffisant` — réécrire la demande.\n")
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        demandes.ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-10-29", canal="conversation",
                                citation="valider")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "D-0001 validée", "--no-verify")
        ctx = self.contexte()
        r = Rapport()
        controles_tests.regression(ctx, r)
        self.assertEqual(r.erreurs("tests.regression"), [])
        self.assertTrue(any("admis par D-0001" in c.message for c in r.constats))
        # Six caractères du commit ne le nomment pas.
        from types import SimpleNamespace

        courte = SimpleNamespace(validations=[SimpleNamespace(id="D-0002", texte=f"le correctif {sha[:6]}")])
        self.assertIsNone(controles_tests._admis_par(courte, sha))

    def test_sans_commande_de_module_le_correctif_reste_sans_test(self):
        self.corriger(CORRIGE)
        erreurs = self.erreurs(self.contexte(module_command=False))
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("sans test de régression", erreurs[0])

    def test_un_correctif_sans_aucun_test_reste_refuse(self):
        self.corriger(CALC.replace("2 * x", "2 * int(x)"))
        erreurs = self.erreurs(self.contexte())
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("ni test changé dans un module de code", erreurs[0])

    def test_un_corrige_hors_du_dernier_paragraphe_fait_un_correctif(self):
        """B-0348 : une ligne `Corrige:` écrite dans un paragraphe à part,
        avant les lignes d'attribution, que git ne lit pas comme un trailer,
        faisait sauter en silence la vérification du test de régression ; le
        commit est un correctif, refusé sans test qui échoue sur son parent
        (ADR-0109)."""
        self.corriger(CALC.replace("2 * x", "2 * int(x)"), MESSAGE_CORRIGE_EGARE)
        erreurs = self.erreurs(self.contexte())
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("correctif sans test de régression", erreurs[0])
        self.assertIn("Double accepte une chaîne", erreurs[0])

    def test_un_corrige_hors_du_dernier_paragraphe_avec_son_test_passe(self):
        self.corriger(CORRIGE, MESSAGE_CORRIGE_EGARE)
        self.assertEqual(self.erreurs(self.contexte()), [])
        # Le test est bien rejoué : un test qui passe déjà sur le parent ne
        # prouve rien, et le commit reste refusé.
        git(self.racine, "reset", "-q", "--hard", self.base)
        self.corriger(CORRIGE.replace("double(self.entree()) == 6", "double(3) == 6"), MESSAGE_CORRIGE_EGARE)
        erreurs = self.erreurs(self.contexte())
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("passe déjà sur le parent", erreurs[0])

    def test_est_correctif_lit_corrige_et_fixes_ou_qu_ils_soient(self):
        projet = config.Projet.charger(self.racine)
        attribution = "\n\nCo-Authored-By: t <t@t>"
        for message in ("fix: double accepte une chaîne", "Double\n\nCorrige: T-0001",
                        "Double\n\nFixes: T-0001", MESSAGE_CORRIGE_EGARE,
                        "Double\n\nUn corps.\n\nFixes: T-0001" + attribution,
                        "Double\nCorrige: T-0001"):
            self.assertTrue(controles_tests.est_correctif(projet, message), message)
        for message in ("Double accepte une chaîne", "Double\n\nRefs: T-0001\n\nCorrige T-0001 sans deux-points.",
                        "Double\n\nUn corps qui dit corrige: sans commencer la ligne." + attribution,
                        "Double\n\nRefs: T-0001" + attribution):
            self.assertFalse(controles_tests.est_correctif(projet, message), message)


# Le cas de chess (B-0490) : un champ marqué `#[cfg(test)]`, avant l'`impl`
# que le correctif change, et le module de tests en fin de fichier.
RECHERCHE = """pub struct Recherche {
    pub coups: u32,
    #[cfg(test)]
    base: usize,
}

impl Recherche {
    pub fn note(&self) -> i32 {
        1
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn avec_des_coups() {
        assert_eq!(Recherche { coups: 3, base: 0 }.note(), 1);
    }
}
"""
RECHERCHE_CORRIGEE = RECHERCHE.replace("pub struct", """fn pat(coups: u32) -> bool {
    coups == 0
}

pub struct""", 1).replace("        1\n", """        if pat(self.coups) {
            return 0;
        }
        1
""").replace(""", 1);
    }
""", """, 1);
    }

    #[test]
    fn le_pat_est_nul() {
        assert_eq!(Recherche { coups: 0, base: 0 }.note(), 0);
    }
""")
# Tient lieu de cargo : une fonction appelée sans être définie ne compile
# pas ; sinon, le test du pat passe si le code le traite.
CARGO = """import sys
t = open("src/lib.rs").read()
if "if pat(" in t and "fn pat(" not in t:
    sys.exit("error[E0425]: cannot find function `pat` in this scope")
sys.exit(0 if "if pat(" in t else "assertion failed")
"""


class TestAttributDeTestSurUnChamp(unittest.TestCase):
    """B-0490 : le `#[cfg(test)]` d'un champ faisait passer l'`impl` suivant
    pour du test ; greffé sur le parent, son appel ajouté n'y trouvait pas
    sa fonction, et un correctif juste était refusé."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-regression-rust-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "src").mkdir()
        (self.racine / "src/lib.rs").write_text(RECHERCHE)
        (self.racine / "cargo.py").write_text(CARGO)
        depots_modeles.installer(self.racine, "rust")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()

    def corriger(self, texte):
        (self.racine / "src/lib.rs").write_text(texte)
        git(self.racine, "commit", "-qam", "fix: le pat est nul", "--no-verify")
        projet = config.Projet.charger(self.racine)
        projet.adaptateur["capabilities"]["regression"]["module_command"] = "python3 cargo.py {names}"
        return contexte.Contexte(projet, etage="ci", base=self.base, tete="HEAD")

    def erreurs(self, ctx) -> list[str]:
        r = Rapport()
        controles_tests.regression(ctx, r)
        return [c.message for c in r.erreurs("tests.regression")]

    def test_le_code_qui_suit_un_champ_marque_n_est_pas_greffe(self):
        ctx = self.corriger(RECHERCHE_CORRIGEE)
        fichiers, noms = controles_tests.tests_du_module(ctx, "HEAD~1", "HEAD", ["src/lib.rs"])
        self.assertEqual(noms, ["le_pat_est_nul"])
        self.assertNotIn("pat(self.coups)", fichiers["src/lib.rs"], "le code du parent reste")
        self.assertIn("fn le_pat_est_nul()", fichiers["src/lib.rs"], "le test suit")
        self.assertEqual(self.erreurs(ctx), [])

    def test_un_test_qui_passe_deja_sur_le_parent_reste_refuse(self):
        (self.racine / "cargo.py").write_text("")  # tout y passe, le parent aussi
        git(self.racine, "commit", "-qam", "outil", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        erreurs = self.erreurs(self.corriger(RECHERCHE_CORRIGEE))
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("passe déjà sur le parent", erreurs[0])


class TestCorrectifHorsDeToutAdaptateur(unittest.TestCase):
    """D-0088 : un correctif qui ne touche aucun fichier qu'un adaptateur
    juge (du Dart, sous un adaptateur Python) ne se prouve par aucun test ;
    il reste refusé, en le disant, et une demande validée qui nomme son
    commit l'admet."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-hors-adaptateur-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text(CALC)
        (self.racine / "app").mkdir()
        (self.racine / "app/main.dart").write_text("int doubler(int x) => 2 * x;\n")
        depots_modeles.installer(self.racine)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        (self.racine / "app/main.dart").write_text("int doubler(int x) => x * 2;\n")
        git(self.racine, "commit", "-qam", "fix: doubler en Dart", "--no-verify")
        self.sha = git(self.racine, "rev-parse", "HEAD").strip()

    def juger(self) -> Rapport:
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", base=self.base, tete="HEAD")
        r = Rapport()
        controles_tests.regression(ctx, r)
        return r

    def test_il_est_refuse_en_nommant_ses_fichiers_et_les_issues(self):
        erreurs = [c.message for c in self.juger().erreurs("tests.regression")]
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("correctif qui ne touche aucun fichier qu'un adaptateur juge (app/main.dart)", erreurs[0])
        self.assertIn("ou une demande que l'humain valide, qui nomme ce commit et l'admet sans test", erreurs[0])
        self.assertNotIn("sans test de régression", erreurs[0])

    def test_une_demande_validee_qui_nomme_le_commit_l_admet_sans_test(self):
        from socle import requests as demandes

        chemin = self.racine / "memory/requests/D-0001-admettre.md"
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(f"<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Admettre le correctif "
                          f"{self.sha[:8]}\n\n> date : 2026-11-09\n\nAucun adaptateur ne juge le Dart.\n\n"
                          "## Réponses possibles\n\n- `valider` — l'admettre.\n- `contexte-insuffisant` — réécrire "
                          "la demande.\n")
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        demandes.ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-11-09", canal="conversation",
                                citation="valider")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "D-0001 validée", "--no-verify")
        r = self.juger()
        self.assertEqual(r.erreurs("tests.regression"), [])
        self.assertTrue(any("correctif hors de tout adaptateur, admis sans test par D-0001" in c.message
                            for c in r.constats))

    def test_hors_de_tout_adaptateur(self):
        projet = config.Projet.charger(self.racine)
        self.assertEqual(controles_tests.hors_de_tout_adaptateur(projet, ["app/main.dart", "README.md"]),
                         ["app/main.dart", "README.md"])
        self.assertEqual(controles_tests.hors_de_tout_adaptateur(projet, ["app/main.dart", "calc.py"]), [])
        # Le dossier du socle n'est à aucun adaptateur : un correctif qui n'y
        # touche que lui s'admet aussi par une demande.
        self.assertEqual(controles_tests.hors_de_tout_adaptateur(projet, [".socle/policy.toml"]),
                         [".socle/policy.toml"])
        self.assertEqual(controles_tests.hors_de_tout_adaptateur(projet, []), [])
        # Ce qu'il corrige d'abord, la mémoire et la documentation qui
        # l'accompagnent ensuite.
        self.assertEqual(controles_tests.hors_de_tout_adaptateur(
            projet, ["README.md", "memory/active.md", "src/main.dart"]),
            ["src/main.dart", "README.md", "memory/active.md"])

    def test_des_fichiers_declares_tiers_ne_sont_pas_juges(self):
        """La deuxième issue du refus : ses fichiers déclarés tiers, le
        correctif n'est plus jugé, au lieu d'exiger un test Python."""
        gf = self.racine / ".socle/guardrails.toml"
        texte = gf.read_text()
        i = texte.index("[thirdparty]\n")
        gf.write_text(texte[:i] + texte[i:].replace("paths = []", 'paths = ["app/**"]', 1))
        self.assertEqual(config.Projet.charger(self.racine).chemins_tiers(), ["app/**"])
        r = self.juger()
        self.assertEqual(r.erreurs("tests.regression"), [])
        self.assertTrue(any("correctif qui ne touche que des fichiers tiers : non jugé" in c.message
                            for c in r.constats))

    def test_un_correctif_qui_ne_touche_que_la_memoire_n_est_pas_juge(self):
        """B-0359 : dans chess, « Correction : … » d'une entrée de la mémoire
        était refusé comme un correctif hors de tout adaptateur."""
        entree = self.racine / "memory/journal/2026-11-26.md"
        entree.parent.mkdir(parents=True, exist_ok=True)
        entree.write_text("## J-2026-11-26-A — Une entrée\n\nUn mot faux.\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "Une entrée du journal", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        entree.write_text("## J-2026-11-26-A — Une entrée\n\nLe mot juste.\n")
        git(self.racine, "commit", "-qam", "Correction : le mot de J-2026-11-26-A", "--no-verify")
        r = self.juger()
        self.assertEqual(r.erreurs("tests.regression"), [])
        self.assertTrue(any("correctif qui ne touche que la mémoire : non jugé" in c.message
                            for c in r.constats), [c.message for c in r.constats])

    def _corriger_la_doc(self, chemins: list[str], message: str = "Correction : le mot juste") -> Rapport:
        """Un correctif des seuls `chemins`, posés d'abord dans une base."""
        for c in chemins:
            (self.racine / c).parent.mkdir(parents=True, exist_ok=True)
            (self.racine / c).write_text("Un mot faux.\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "Une base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        for c in chemins:
            (self.racine / c).write_text("Le mot juste.\n")
        git(self.racine, "commit", "-qam", message, "--no-verify")
        return self.juger()

    def test_un_correctif_qui_ne_touche_que_la_documentation_n_est_pas_juge(self):
        """B-0373 : dans chess, « Correction : … » d'un fichier de
        documentation était refusé comme un correctif hors de tout
        adaptateur ; avec la mémoire qui l'accompagne, de même."""
        for chemins in (["docs/guide.md"], ["README.md", "memory/journal/2026-11-27.md"]):
            with self.subTest(chemins=chemins):
                r = self._corriger_la_doc(chemins)
                self.assertEqual(r.erreurs("tests.regression"), [])
                self.assertTrue(any("correctif qui ne touche que la documentation et la mémoire : non jugé"
                                    in c.message for c in r.constats), [c.message for c in r.constats])

    def test_un_correctif_de_la_documentation_et_d_un_autre_fichier_reste_refuse(self):
        """B-0373 : la documentation n'excuse pas un fichier qu'aucun
        adaptateur ne juge, ni un fichier du dossier du socle."""
        for chemins in (["docs/guide.md", "app/main.dart"], [".socle/notes.md"]):
            with self.subTest(chemins=chemins):
                r = self._corriger_la_doc(chemins)
                erreurs = [c.message for c in r.erreurs("tests.regression")]
                self.assertEqual(len(erreurs), 1, erreurs)
                self.assertIn("correctif qui ne touche aucun fichier qu'un adaptateur juge", erreurs[0])
                self.assertFalse(any("ne touche que la documentation" in c.message for c in r.constats))

    def test_est_documentation(self):
        self.assertTrue(controles_tests.est_documentation("README.md"))
        self.assertTrue(controles_tests.est_documentation("docs/guide.md"))
        self.assertFalse(controles_tests.est_documentation(".socle/notes.md"))
        self.assertFalse(controles_tests.est_documentation("app/main.dart"))

    def test_un_correctif_vide_n_est_pas_un_correctif_de_la_memoire(self):
        """Revue de L-0046 : sans fichier, « tous dans la mémoire » était vrai."""
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        git(self.racine, "commit", "-q", "--allow-empty", "-m", "fix: rien", "--no-verify")
        r = self.juger()
        self.assertFalse(any("ne touche que la mémoire" in c.message for c in r.constats))
        self.assertTrue(r.erreurs("tests.regression"))

    def test_un_permalien_vers_le_commit_ne_l_admet_pas(self):
        """Un permalien porte le SHA complet du dernier commit poussé : une
        demande sans rapport qui en donne un ne nomme pas ce correctif."""
        from socle import requests as demandes

        chemin = self.racine / "memory/requests/D-0001-autre.md"
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text("<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Une autre question\n\n"
                          f"> date : 2026-11-09\n\nVoir [le test](https://github.com/o/r/blob/{self.sha}/t.py#L2)."
                          "\n\n## Réponses possibles\n\n- `valider` — oui.\n- `contexte-insuffisant` — réécrire.\n")
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        demandes.ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-11-09", canal="conversation",
                                citation="valider")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "D-0001 validée", "--no-verify")
        erreurs = [c.message for c in self.juger().erreurs("tests.regression")]
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("aucun fichier qu'un adaptateur juge", erreurs[0])

    def test_le_hook_se_tait_quand_le_principal_ne_rejoue_rien(self):
        from socle import hooks

        (self.racine / "app/main.dart").write_text("int doubler(int x) => x + x;\n")
        git(self.racine, "add", "app/main.dart")
        projet = config.Projet.charger(self.racine)
        projet.adaptateur["capabilities"]["regression"].pop("command", None)
        self.assertIsNone(hooks.correctif_sans_test(projet, "fix: doubler encore", amendement=False))

    def test_le_hook_le_dit_des_le_commit(self):
        from socle import hooks

        (self.racine / "app/main.dart").write_text("int doubler(int x) => x + x;\n")
        git(self.racine, "add", "app/main.dart")
        message = hooks.correctif_sans_test(config.Projet.charger(self.racine), "fix: doubler encore",
                                            amendement=False)
        self.assertIn("ce correctif ne touche aucun fichier qu'un adaptateur juge (app/main.dart)", message)

    def test_le_hook_se_tait_sur_la_documentation_et_la_memoire_que_la_ci_ne_juge_pas(self):
        """Revue de L-0052 : le hook annonçait « la CI le refusera » pour un
        correctif de la seule documentation (B-0373) ou de la seule mémoire
        (B-0359), que la CI ne fait plus qu'avertir ; avec un autre fichier,
        il le dit encore."""
        from socle import hooks

        for chemins in (["docs/guide.md"], ["memory/journal/2026-11-27.md"], ["README.md", "memory/active.md"]):
            with self.subTest(chemins=chemins):
                try:
                    for c in chemins:
                        (self.racine / c).parent.mkdir(parents=True, exist_ok=True)
                        (self.racine / c).write_text(f"Le mot juste, {c}.\n")
                        git(self.racine, "add", c)
                    self.assertIsNone(hooks.correctif_sans_test(config.Projet.charger(self.racine),
                                                                "Correction : le mot juste", amendement=False))
                finally:
                    git(self.racine, "reset", "-q", "--hard")
        (self.racine / "docs").mkdir(exist_ok=True)
        (self.racine / "docs/guide.md").write_text("Le mot juste.\n")
        (self.racine / "app/main.dart").write_text("int doubler(int x) => x + x;\n")
        git(self.racine, "add", "docs/guide.md", "app/main.dart")
        message = hooks.correctif_sans_test(config.Projet.charger(self.racine), "Correction : le mot juste",
                                            amendement=False)
        self.assertIn("ce correctif ne touche aucun fichier qu'un adaptateur juge (app/main.dart, docs/guide.md)",
                      message)


class TestChargement(unittest.TestCase):
    """Relevé de la passe de recul, D : un test de régression qui échoue sur
    le parent parce qu'il ne s'y charge pas (un import manquant) ne prouve
    rien du défaut ; il faisait foi."""

    def setUp(self):
        TestTestDuModule.setUp(self)
        (self.racine / "tests").mkdir()

    def erreurs(self) -> list[str]:
        import tomllib

        projet = config.Projet.charger(self.racine)
        maintenu = tomllib.loads((installeur.ADAPTATEURS / "python.toml").read_text(encoding="utf-8"))
        projet.adaptateur["capabilities"]["regression"] = maintenu["capabilities"]["regression"]
        r = Rapport()
        controles_tests.regression(contexte.Contexte(projet, etage="ci", base=self.base, tete="HEAD"), r)
        return [c.message for c in r.erreurs("tests.regression")]

    def corriger(self, test):
        (self.racine / "calc.py").write_text(CALC.replace("2 * x", "2 * int(x)") + "\n\ndef triple(x):\n    return 3 * x\n")
        (self.racine / "tests/test_calc.py").write_text(test)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "fix: double accepte une chaîne", "--no-verify")

    def test_un_test_qui_ne_se_charge_pas_sur_le_parent_ne_prouve_rien(self):
        self.corriger("import unittest\n\nfrom calc import double, triple\n\n\nclass T(unittest.TestCase):\n"
                      "    def test_chaine(self):\n        self.assertEqual(double(\"3\"), 6)\n")
        erreurs = self.erreurs()
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("ne se charge pas sur le parent", erreurs[0])

    def test_un_test_qui_echoue_sur_le_defaut_fait_foi(self):
        self.corriger("import unittest\n\nfrom calc import double\n\n\nclass T(unittest.TestCase):\n"
                      "    def test_chaine(self):\n        self.assertEqual(double(\"3\"), 6)\n")
        self.assertEqual(self.erreurs(), [])


IMPORT = "import unittest\n\nfrom calc import {noms}\n\n\nclass T(unittest.TestCase):\n"
# Le test d'un correctif de `double`, selon ce qu'il vaut sur le parent.
PROUVE = IMPORT.format(noms="double") + "    def test_chaine(self):\n        self.assertEqual(double('3'), 6)\n"
NE_SE_CHARGE_PAS = PROUVE.replace("import double", "import double, triple")
PASSE_DEJA = PROUVE.replace("double('3')", "double(3)")
ECHOUE_TOUJOURS = PROUVE.replace("'3'), 6", "'3'), 7")
NE_FINIT_JAMAIS = PROUVE.replace("        self.assertEqual", "        while True: pass\n        self.assertEqual")
# Le test d'une boucle sans fin : il ne finit que sur le correctif.
NE_FINIT_PAS_SUR_LE_PARENT = PROUVE.replace("        self.assertEqual",
                                            "        while double('3') != 6: pass\n        self.assertEqual")


class TestIssueDUnCorrectif(unittest.TestCase):
    """B-0521 : un correctif refusé une fois poussé n'avait plus d'issue. Un
    push forcé est refusé, un commit de plus ne répare rien, et une demande
    validée ne l'admettait que pour deux fautes. JustCook y a perdu une pull
    request de quarante-cinq commits."""

    def setUp(self):
        import tomllib

        TestTestDuModule.setUp(self)
        (self.racine / "tests").mkdir(exist_ok=True)
        # L'adaptateur maintenu, sa commande de tests sans pytest.
        self.maintenu = tomllib.loads((installeur.ADAPTATEURS / "python.toml").read_text(encoding="utf-8"))
        self.maintenu["capabilities"]["regression"]["timeout"] = 3

    def corriger(self, test: str | None, message: str = "fix: double accepte une chaîne") -> str:
        """Un correctif de `double`, qui ajoute aussi `triple`, et son test."""
        (self.racine / "calc.py").write_text(
            CALC.replace("2 * x", "2 * int(x)") + "\n\ndef triple(x):\n    return 3 * x\n")
        if test is not None:
            (self.racine / "tests").mkdir(exist_ok=True)
            (self.racine / "tests/test_calc.py").write_text(test)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message, "--no-verify", "--allow-empty")
        return git(self.racine, "rev-parse", "HEAD").strip()

    def pousser(self):
        """La branche poussée : la référence distante que ce clone connaît."""
        git(self.racine, "update-ref", "refs/remotes/origin/main", "HEAD")

    def valider(self, sha: str):
        from socle import requests as demandes

        chemin = self.racine / "memory/requests/D-0001-admettre.md"
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(f"<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Admettre le correctif {sha[:10]}\n\n"
                          "> date : 2026-12-23\n\nLa correction est prouvée ailleurs.\n\n## Réponses possibles\n\n"
                          "- `valider` — l'admettre.\n- `contexte-insuffisant` — réécrire la demande.\n")
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        demandes.ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-12-23", canal="conversation",
                                citation="valider")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "D-0001 validée", "--no-verify")

    def juger(self) -> Rapport:
        projet = config.Projet.charger(self.racine)
        projet.adaptateur["capabilities"]["regression"] = self.maintenu["capabilities"]["regression"]
        r = Rapport()
        controles_tests.regression(contexte.Contexte(projet, etage="ci", base=self.base, tete="HEAD"), r)
        return r

    FAUTES = ((NE_SE_CHARGE_PAS, "ne se charge pas sur le parent"), (PASSE_DEJA, "passe déjà sur le parent"),
              (None, "sans test de régression"), (ECHOUE_TOUJOURS, "échoue sur le correctif lui-même"),
              (NE_FINIT_JAMAIS, "ne finit pas sur le correctif, dans le délai de l'adaptateur (3 s)"))

    def test_pas_encore_pousse_le_refus_dit_de_le_refaire(self):
        for test, faute in self.FAUTES:
            with self.subTest(faute=faute):
                git(self.racine, "reset", "-q", "--hard", self.base)
                sha = self.corriger(test)
                self.assertFalse(controles_tests.est_pousse(self.racine, sha))
                (erreur,) = self.juger().erreurs()
                self.assertIn(faute, erreur.message)
                self.assertIn("pas encore poussé : le refaire avant l'envoi", erreur.message)
                self.assertIn(f"git reset --soft {sha[:10]}~1", erreur.message)
                self.assertNotIn("push forcé", erreur.message)

    def test_deja_pousse_le_refus_dit_la_demande(self):
        for test, faute in self.FAUTES:
            with self.subTest(faute=faute):
                git(self.racine, "reset", "-q", "--hard", self.base)
                sha = self.corriger(test)
                self.pousser()
                self.assertTrue(controles_tests.est_pousse(self.racine, sha))
                (erreur,) = self.juger().erreurs()
                self.assertIn(faute, erreur.message)
                self.assertIn(f"déjà poussé : un commit de plus n'y change rien", erreur.message)
                self.assertIn(f"une demande que l'humain valide, qui nomme le commit {sha[:10]}", erreur.message)
                self.assertNotIn("--amend", erreur.message)

    def test_une_demande_validee_l_admet_quelle_que_soit_la_faute(self):
        for test, faute in self.FAUTES:
            with self.subTest(faute=faute):
                git(self.racine, "reset", "-q", "--hard", self.base)
                sha = self.corriger(test)
                self.pousser()
                self.valider(sha)
                r = self.juger()
                self.assertEqual(r.erreurs(), [])
                (dit,) = r.constats
                self.assertIn(faute, dit.message)
                self.assertIn("admis par D-0001, une demande validée qui nomme ce commit", dit.message)

    def test_un_test_qui_ne_finit_que_sur_le_correctif_le_prouve(self):
        """Celui d'une boucle sans fin : le délai faisait planter le contrôle,
        et aucune demande n'y pouvait rien."""
        self.corriger(NE_FINIT_PAS_SUR_LE_PARENT)
        self.assertEqual(self.juger().constats, [])

    def test_un_parent_impossible_a_preparer_s_admet_aussi(self):
        sha = self.corriger(PROUVE)
        with unittest.mock.patch.object(controles_tests, "_executer_superpose", return_value=None):
            self.assertIn("impossible de préparer le commit parent", self.juger().erreurs()[0].message)
            self.valider(sha)
            self.assertEqual(self.juger().erreurs(), [])

    def test_une_demande_qui_nomme_un_autre_commit_ne_l_admet_pas(self):
        self.corriger(NE_SE_CHARGE_PAS)
        self.valider(self.base)
        self.assertEqual(len(self.juger().erreurs()), 1)


class TestCorrectifsQuiPartent(TestIssueDUnCorrectif):
    """Le hook avant push juge chaque correctif avant qu'il ne parte, une
    fois : la faute se dit quand le commit se refait encore."""

    FAUTES = ()  # Les refus eux-mêmes sont éprouvés au-dessus.

    def setUp(self):
        import tomllib

        super().setUp()
        p = self.racine / ".socle/adapter.toml"
        p.write_text((installeur.ADAPTATEURS / "python.toml").read_text(encoding="utf-8"))
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "adaptateur", "--no-verify", "--allow-empty")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.pousser()

    def partir(self, *branches: str) -> Rapport:
        """Ce que le hook avant push dit des correctifs qui partent."""
        projet, sortie = config.Projet.charger(self.racine), io.StringIO()
        lignes = [f"refs/heads/main {'1' * 40} refs/heads/{b} {'0' * 40}" for b in branches]
        with contextlib.redirect_stderr(sortie):
            r = hooks.correctifs_qui_partent(projet, lignes, self.base, git(self.racine, "rev-parse", "HEAD").strip())
        self.dit = sortie.getvalue()
        return r

    def test_un_test_qui_ne_se_charge_pas_est_refuse_avant_l_envoi_une_fois(self):
        self.corriger(NE_SE_CHARGE_PAS)
        r = self.partir()
        self.assertEqual(r.controles_en_echec(), ["tests.regression"])
        self.assertIn("ne se charge pas sur le parent", r.erreurs()[0].message)
        self.assertIn("pas encore poussé", r.erreurs()[0].message)
        self.assertIn("socle check --only tests.regression", r.erreurs()[1].message)
        self.assertIn("1 correctif(s) partent", self.dit)
        # Repoussé tel quel, il part sans se rejouer : la CI tranche.
        self.assertEqual((self.partir().constats, self.dit), ([], ""))
        # Refait, c'est un autre commit, qui se juge.
        git(self.racine, "reset", "-q", "--soft", "HEAD~1")
        self.corriger(PASSE_DEJA)
        self.assertIn("passe déjà sur le parent", self.partir().erreurs()[0].message)

    def test_un_correctif_juste_part_et_ne_se_rejuge_pas(self):
        self.corriger(PROUVE)
        self.assertEqual(self.partir().constats, [])
        self.assertIn("1 correctif(s) partent", self.dit)
        self.assertEqual((self.partir().constats, self.dit), ([], ""))

    def test_seul_ce_qui_part_se_juge(self):
        self.corriger(NE_SE_CHARGE_PAS)
        self.pousser()
        self.corriger(None, "Un commit ordinaire")
        self.assertEqual((self.partir().constats, self.dit), ([], ""))

    def test_les_correctifs_d_une_plage_sans_les_fusions(self):
        projet = config.Projet.charger(self.racine)
        commits = [{"sha": s, "parents": p, "message": m} for s, p, m in (
            ("a", ["0"], "fix: un"), ("b", ["0"], "Une suite"), ("c", ["0", "1"], "fix: une fusion"),
            ("d", ["0"], "Une suite\n\nCorrige: T-0001"))]
        self.assertEqual([c["sha"] for c in controles_tests.correctifs_de(projet, commits)], ["a", "d"])

    def test_une_branche_jetable_ne_se_juge_pas(self):
        self.corriger(NE_SE_CHARGE_PAS)
        self.assertEqual((self.partir("proto/essai").constats, self.dit), ([], ""))
        self.assertEqual(len(self.partir("proto/essai", "travail").erreurs()), 2)

    def test_l_outil_absent_ne_retient_rien(self):
        p = self.racine / ".socle/adapter.toml"
        p.write_text(p.read_text().replace("python3 -m unittest {test_args}", "outil-absent {test_args}"))
        git(self.racine, "commit", "-qam", "un outil que cette machine n'a pas", "--no-verify")
        self.corriger(PROUVE)
        r = self.partir()
        self.assertEqual(r.erreurs(), [])
        self.assertIn("l'outil de test manque ici", r.constats[0].message)

    def test_trop_long_le_hook_dit_la_commande(self):
        self.corriger(PROUVE.replace("self.assertEqual", "__import__('time').sleep(60)\n        self.assertEqual"))
        with unittest.mock.patch.object(hooks, "DELAI_DES_CORRECTIFS", 1):
            debut = time.monotonic()
            r = self.partir()
        self.assertLess(time.monotonic() - debut, 20)
        self.assertIn("trop long ici", r.erreurs()[0].message)
        self.assertIn("sans limite de temps", r.erreurs()[1].message)
        self.assertEqual(self.partir().constats, [])

    def test_une_commande_coupee_l_est_avec_ce_qu_elle_a_lance(self):
        temoin = self.racine / "vivant"
        with self.assertRaises(subprocess.TimeoutExpired):
            controles_tests._lancer_en_groupe(f"(sleep 2; touch {temoin}) & wait", self.racine, 0.5)
        time.sleep(2.5)
        self.assertFalse(temoin.exists())
        self.assertEqual(controles_tests._lancer_en_groupe("echo oui; exit 3", self.racine, 10), (3, "oui\n"))

    def test_le_hook_avant_push_refuse_puis_laisse_partir(self):
        """Par le hook entier, après ses autres contrôles."""
        self.corriger(NE_SE_CHARGE_PAS)
        codes, sortie = [], io.StringIO()
        for _ in range(2):
            with contextlib.redirect_stderr(sortie), unittest.mock.patch("sys.stdin", io.StringIO("")), \
                    unittest.mock.patch("socle.verification.etapes_rapides"), \
                    unittest.mock.patch.object(contexte, "selectionner", side_effect=self.seulement(contexte.selectionner)):
                codes.append(hooks.git_pre_push(config.Projet.charger(self.racine)))
        self.assertEqual(codes, [1, 0], sortie.getvalue())
        self.assertIn("ECHEC — 1 contrôle(s) : tests.regression", sortie.getvalue())

    def test_le_hook_dit_un_correctif_parti_sans_etre_juge(self):
        """L'avertissement d'un push accepté se lisait dans le rapport, pas
        dans sa sortie : l'agent croyait le correctif prouvé."""
        p = self.racine / ".socle/adapter.toml"
        p.write_text(p.read_text().replace("python3 -m unittest {test_args}", "outil-absent {test_args}"))
        git(self.racine, "commit", "-qam", "un outil que cette machine n'a pas", "--no-verify")
        self.corriger(PASSE_DEJA)
        sortie = io.StringIO()
        with contextlib.redirect_stderr(sortie), unittest.mock.patch("sys.stdin", io.StringIO("")), \
                unittest.mock.patch("socle.verification.etapes_rapides"), \
                unittest.mock.patch.object(contexte, "selectionner", side_effect=self.seulement(contexte.selectionner)):
            self.assertEqual(hooks.git_pre_push(config.Projet.charger(self.racine)), 0)
        self.assertIn("socle — avertissement (tests.regression) : ", sortie.getvalue())
        self.assertIn("l'outil de test manque ici", sortie.getvalue())

    @staticmethod
    def seulement(vraie):
        """Les autres contrôles se taisent : le projet d'essai n'a pas de
        mémoire à jour, et ce n'est pas ce qui se juge ici."""
        return lambda etage, ids=None, rapide=False: vraie(etage, ids, rapide) if ids else []


if __name__ == "__main__":
    unittest.main()
