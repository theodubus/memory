"""T-0430 (B-0557, ADR-0205) : l'ensemble de règles de la branche par défaut
est un fichier que l'installeur pose et que l'humain importe sur GitHub, au
lieu d'une liste de cases et d'un nom de CI à recopier."""

import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from contextlib import redirect_stdout
from pathlib import Path

from socle import config, installer as installeur, state as etat
from tests import test_humain

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
CI = {"fr": "Socle — verify, contrôles, auto-test", "en": "Socle — verify, checks, self-test"}
DEPOT = "https://github.com/o/r"


class Base(unittest.TestCase):
    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-regles-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)

    def projet(self, langue: str = "fr", nom: str = "projet", **fichiers: str) -> Path:
        racine = self.dossier / nom
        racine.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=racine, check=True)
        for chemin, texte in {"calc.py": "x = 1\n", **fichiers}.items():
            (racine / chemin).write_text(texte, encoding="utf-8")
        self.installer(racine, langue_memoire=langue)
        return racine

    def installer(self, racine: Path, **options) -> str:
        flux = io.StringIO()
        with redirect_stdout(flux):
            installeur.installer(racine, "python", "@essai", source=MOTEUR, **options)
        return flux.getvalue()

    def regles(self, racine: Path) -> dict:
        return json.loads((racine / config.REGLES_DE_LA_BRANCHE).read_text(encoding="utf-8"))

    def exigees(self, racine: Path) -> list[str]:
        return [c["context"] for r in self.regles(racine)["rules"] if r["type"] == "required_status_checks"
                for c in r["parameters"]["required_status_checks"]]


class TestLeFichier(Base):
    def test_il_exige_la_ci_sous_le_nom_qu_elle_porte_dans_le_projet(self):
        """En français, en anglais, et sous un nom qu'une mise à jour garde :
        exiger un nom qu'aucun travail ne porte bloquerait toute fusion."""
        for langue in ("fr", "en"):
            with self.subTest(langue):
                racine = self.projet(langue, nom=langue)
                self.assertEqual(self.exigees(racine), [CI[langue]])
        ci = racine / installeur.CI_DU_SOCLE
        ci.write_text(ci.read_text(encoding="utf-8").replace(f"    name: {CI['en']}\n", "    name: Garde du projet\n"),
                      encoding="utf-8")
        self.installer(racine)
        self.assertEqual(self.exigees(racine), ["Garde du projet"])

    def test_il_vise_la_branche_par_defaut_sans_la_nommer_et_personne_ne_passe_outre(self):
        regles = json.loads(installeur.regles_de_la_branche("Une CI"))
        self.assertEqual(regles["conditions"], {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}})
        self.assertEqual((regles["target"], regles["enforcement"], regles["bypass_actors"]), ("branch", "active", []))
        self.assertEqual([r["type"] for r in regles["rules"]],
                         ["deletion", "non_fast_forward", "required_status_checks"])
        # Un statut du même nom, posé par une autre application, ne suffit pas.
        self.assertEqual(regles["rules"][2]["parameters"]["required_status_checks"],
                         [{"context": "Une CI", "integration_id": installeur.GITHUB_ACTIONS}])

    def test_un_gitignore_du_projet_ne_le_garde_pas_hors_des_commits(self):
        racine = self.projet(**{".gitignore": "*.json\n"})
        ignore = subprocess.run(["git", "check-ignore", "-q", "--no-index", config.REGLES_DE_LA_BRANCHE], cwd=racine)
        self.assertEqual(ignore.returncode, 1)


class TestLEtat(Base):
    def setUp(self):
        super().setUp()
        self.racine = self.projet()
        subprocess.run(["git", "-c", "user.name=x", "-c", "user.email=x@x", "commit", "-q", "--no-verify", "--allow-empty",
                        "-m", "un"], cwd=self.racine, check=True)
        self.projet_lu = config.Projet.charger(self.racine)
        self.projet_lu.politique = {"human": {"repo_url": DEPOT}}
        outils_gh = self.dossier / "bin"
        outils_gh.mkdir()
        (outils_gh / "gh").write_text(test_humain.FAUX_GH)
        (outils_gh / "gh").chmod(0o755)
        self.enterContext(unittest.mock.patch.dict(os.environ, {
            "PATH": f"{outils_gh}{os.pathsep}{os.environ['PATH']}", "FAUX_REGLES": "[]", "FAUX_PROTECTION": "{}",
            "FAUX_BRANCHE": json.dumps({"protected": False})}))

    def test_il_lit_les_regles_du_fichier_comme_une_branche_entierement_protegee(self):
        """Ce que GitHub rend d'un ensemble de règles importé, ce sont ses
        règles : l'état n'y trouve plus rien à demander."""
        self.assertEqual(etat.protection(self.projet_lu)[0],
                         {"nom": "main", "ci": False, "revue": False, "push_force": False, "suppression": False})
        os.environ["FAUX_REGLES"] = json.dumps(self.regles(self.racine)["rules"])
        self.assertEqual(etat.protection(self.projet_lu)[0],
                         {"nom": "main", "ci": True, "revue": False, "push_force": True, "suppression": True})

    def test_tant_que_la_ci_n_est_pas_exigee_il_donne_le_fichier_a_importer(self):
        adresse = f"{DEPOT}/blob/HEAD/{config.REGLES_DE_LA_BRANCHE}"
        self.assertEqual(etat.page_des_regles(self.projet_lu), adresse)
        texte = etat.calculer(self.projet_lu, contenus=False)
        self.assertIn(f"avant toute fusion ; télécharger `{config.REGLES_DE_LA_BRANCHE}` ({adresse}), puis l'importer par "
                      "« New ruleset », « Import a ruleset »", texte)
        # L'import refuse aussi le push forcé et la suppression : les cocher à
        # la main ne se demande pas en plus.
        self.assertNotIn("cocher « Block force pushes »", texte)
        # Un projet qui n'a pas encore reçu le fichier n'en entend pas parler.
        (self.racine / config.REGLES_DE_LA_BRANCHE).unlink()
        self.assertIsNone(etat.page_des_regles(self.projet_lu))
        texte = etat.calculer(self.projet_lu, contenus=False)
        self.assertIn("avant toute fusion", texte)
        self.assertNotIn("Import a ruleset", texte)
        self.assertIn("cocher « Block force pushes » et « Restrict deletions »", texte)

    def test_la_ci_deja_exigee_les_deux_refus_qui_manquent_se_demandent_encore(self):
        """La branche a déjà son ensemble de règles : c'est lui qui se
        complète, un second importé ferait double emploi."""
        os.environ["FAUX_REGLES"] = json.dumps([r for r in self.regles(self.racine)["rules"]
                                                if r["type"] == "required_status_checks"])
        texte = etat.calculer(self.projet_lu, contenus=False)
        self.assertNotIn("Import a ruleset", texte)
        self.assertIn("cocher « Block force pushes » et « Restrict deletions »", texte)

    def test_hors_de_github_il_n_a_pas_de_page(self):
        self.projet_lu.politique = {"human": {"repo_url": "https://gitlab.com/o/r"}}
        self.assertIsNone(etat.page_des_regles(self.projet_lu))


class TestLesDeuxGestes(Base):
    # Ce que l'humain recopiait ou cochait à la main, que le fichier porte.
    A_LA_MAIN = ("Block force pushes", "Restrict deletions")

    def test_la_derniere_etape_de_l_installeur_ne_demande_que_l_import_et_la_case(self):
        racine = self.projet()
        politique = racine / config.FORMAT_ACTUEL.politique
        politique.write_text(politique.read_text(encoding="utf-8").replace("[human]\n", f'[human]\nrepo_url = "{DEPOT}"\n', 1),
                             encoding="utf-8")
        etape = next(e for e in installeur.et_maintenant(racine, False, []) if "protéger la branche par défaut" in e)
        for dit in (f"`{config.REGLES_DE_LA_BRANCHE}`", f"{DEPOT}/blob/HEAD/{config.REGLES_DE_LA_BRANCHE}",
                    f"{DEPOT}/settings/rules", f"({DEPOT}/settings)", "« Import a ruleset »",
                    "« Automatically delete head branches »"):
            self.assertIn(dit, etape)
        for case in self.A_LA_MAIN:
            self.assertNotIn(case, etape)

    def test_le_guide_ne_demande_que_ces_deux_gestes_et_dit_que_la_fusion_automatique_ne_sert_pas(self):
        for nom, debut, ne_sert_pas in (("HELP.md", "4. Protéger la branche par défaut", "« Allow auto-merge » ne sert pas"),
                                        ("HELP.en.md", "4. Protect the default branch", "“Allow auto-merge” is of no use")):
            with self.subTest(nom):
                texte = (MOTEUR / "socle" / nom).read_text(encoding="utf-8")
                etape = texte[texte.index(debut):]
                etape = etape[:etape.index("\n5. ")]
                self.assertEqual(etape.count("\n   - "), 2)
                plat = " ".join(etape.split())
                for dit in (config.REGLES_DE_LA_BRANCHE, "Import a ruleset", "Automatically delete head branches",
                            ne_sert_pas):
                    self.assertIn(dit, plat)
                for ci in CI.values():
                    self.assertNotIn(ci, plat)

    def test_la_commande_de_la_reference_pose_le_fichier_et_la_case(self):
        for nom in ("REFERENCE.md", "REFERENCE.en.md"):
            with self.subTest(nom):
                texte = (MOTEUR / "socle" / nom).read_text(encoding="utf-8")
                self.assertIn('gh api -X POST "repos/{owner}/{repo}/rulesets" --input '
                              f'{config.REGLES_DE_LA_BRANCHE} && gh api -X PATCH "repos/{{owner}}/{{repo}}" '
                              "-F delete_branch_on_merge=true\n", texte)


if __name__ == "__main__":
    unittest.main()
