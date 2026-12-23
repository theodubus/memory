"""Les termes privés d'un dépôt privé dont une part du code peut devenir
publique, et ce qu'apprend un projet qui garde un des deux modes de mémoire
privée retirés du socle (ADR-0178)."""

import argparse
import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

from socle import cli, config, context as contexte, hooks, installer as installeur, private as prive, utils as outils
from socle.report import Rapport
from socle.requests import ecrire_reponse, toutes as demandes_toutes
from tests import depots_modeles
from tests.projet_d_essai import MOTEUR, Projet, git

LISTE = ".socle/private-terms.txt"
DEMANDE_RETRAIT = """<!-- socle: couche=demandes zone=publique -->
# D-0001 — Retirer un terme de la liste privée

> date : 2026-10-10

## Décision demandée

Valider la liste `.socle/private-terms.txt` dans la version `{cite}`.

## Réponses possibles

- `valider` — le terme sort de la liste.
- `contexte-insuffisant` — la demande revient à l'agent.
"""


def verifier(racine: Path, fonction, base=None, tete=None) -> Rapport:
    ctx = contexte.Contexte(config.Projet.charger(racine), etage="agent", base=base, tete=tete)
    r = Rapport()
    fonction(ctx, r)
    return r


class Base(unittest.TestCase):
    """Un dépôt privé, sa mémoire réduite, et sa liste de deux termes."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-termes-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        (self.racine / ".socle").mkdir()
        (self.racine / "memory").mkdir()
        (self.racine / "memory/canonical.md").write_text("<!-- socle: couche=canonique zone=publique -->\n# Faits\n")
        git(self.racine, "init", "-q", "-b", "main")
        self.assertTrue(prive.ajouter_terme(self.racine, "Mistral"))
        self.assertFalse(prive.ajouter_terme(self.racine, "Mistral"))
        self.assertTrue(prive.ajouter_terme(self.racine, "re:zephyr-\\d+"))
        self.base = self.commit("termes")

    def commit(self, message="essai") -> str:
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message)
        return git(self.racine, "rev-parse", "HEAD").strip()

    def fuites(self) -> list[tuple[str, str]]:
        return [(c.chemin, c.message) for c in verifier(self.racine, prive.controle_fuites, self.base).erreurs()]


class TestTermes(Base):
    """La liste des termes privés (D-0007) : l'agent ajoute, seul l'humain
    retire ; un terme trouvé n'est jamais réécrit."""

    def test_liste_et_recherche(self):
        self.assertEqual(config.FORMAT_ACTUEL.termes, LISTE)
        self.assertTrue((self.racine / LISTE).read_text().startswith("# socle: termes privés"))
        liste = prive.termes(self.racine)
        self.assertEqual(liste, ["Mistral", "re:zephyr-\\d+"])
        self.assertEqual(prive.termes(self.racine, self.base), liste)
        self.assertEqual(prive.fuites("Le projet MISTRAL avance, zephyr-12 aussi.", liste),
                         ["terme privé n°1 de la liste", "terme privé n°2 de la liste"])
        self.assertEqual(prive.fuites("Un mistralien n'est pas un terme.", liste), [])
        self.assertEqual(prive.fuites("x", ["re:("]), ["terme privé n°1 : expression régulière invalide"])

    def test_un_terme_sous_ses_variantes(self):
        """B-0044, L3 : un terme n'était trouvé que mot pour mot."""
        liste = ["Acme Corp"]
        for texte in ("acme_corp", "AcmeCorp", "ACME-CORP", "la société Acme\n# Corp", "MyAcmeCorpClient",
                      "acme.corp2", "Àcmé Corp"):
            with self.subTest(texte):
                self.assertEqual(prive.fuites(texte, liste), ["terme privé n°1 de la liste"])
        for texte in ("acmecorporation", "macme corp", "acme", "ACMECORPS"):
            with self.subTest(texte):
                self.assertEqual(prive.fuites(texte, liste), [])

    def test_une_fuite_dans_un_fichier_qui_peut_partir(self):
        (self.racine / "notes.md").write_text("Le projet Mistral.\n")
        self.commit("Note sur Mistral")
        fuites = self.fuites()
        self.assertEqual([c for c, _ in fuites], ["notes.md"])
        self.assertIn("terme privé n°1 de la liste", fuites[0][1])
        self.assertNotIn("Mistral", fuites[0][1])

    def test_le_nom_d_un_fichier_nouveau(self):
        """B-0044, L3 : un nom de fichier publiait le terme sans qu'aucun
        contrôle le lise."""
        (self.racine / "docs").mkdir()
        (self.racine / "docs/plan-mistral.md").write_text("Un plan.\n")
        self.commit()
        self.assertEqual([(c, "nom du fichier" in m) for c, m in self.fuites()], [("docs/plan-mistral.md", True)])

    def test_ce_qui_ne_part_jamais_cite_les_termes(self):
        """La mémoire, les instructions de l'agent et `.socle/` restent dans le
        dépôt privé, quoi qu'il publie de son code. Les adaptateurs suivent le
        code : la copie publique en a besoin (revue de L-0118)."""
        for chemin in ("memory/canonical.md", "AGENTS.md", "CLAUDE.md", ".claude/skills/x/SKILL.md", LISTE):
            with self.subTest(chemin):
                self.assertFalse(prive.peut_partir(chemin))
        for chemin in ("calc.py", "docs/AGENTS.md", ".github/workflows/ci.yml", "memoires/x.md",
                       ".socle/adapter.toml", ".socle/adapters/kotlin.toml"):
            with self.subTest(chemin):
                self.assertTrue(prive.peut_partir(chemin))
        for chemin in ("memory/canonical.md", "AGENTS.md"):
            p = self.racine / chemin
            p.write_text((p.read_text() if p.is_file() else "") + "\nLe client est Mistral.\n")
        self.commit()
        self.assertEqual(self.fuites(), [])

    def test_les_archives_et_le_moteur_ne_sont_pas_la_documentation_du_projet(self):
        projet = config.Projet.charger(self.racine)
        self.assertEqual(projet.exclusions_docs(), ["memory/archives/**", projet.dossier_moteur.rstrip("/") + "/**"])

    def test_sans_liste_rien_n_est_cherche(self):
        (self.racine / LISTE).unlink()
        self.base = self.commit("sans liste")
        (self.racine / "notes.md").write_text("Le projet Mistral.\n")
        self.commit()
        self.assertEqual(prive.termes(self.racine), [])
        self.assertEqual(self.fuites(), [])
        self.assertEqual(verifier(self.racine, prive.controle_termes, self.base).constats, [])

    def test_retirer_un_terme_exige_l_humain(self):
        texte = (self.racine / LISTE).read_text().replace("Mistral\n", "")
        (self.racine / LISTE).write_text(texte)
        cite = "sha256:" + outils.sha256(texte)[:16]
        erreurs = verifier(self.racine, prive.controle_termes, self.base).erreurs()
        self.assertIn(cite, erreurs[0].message)
        self.assertNotIn("Mistral", erreurs[0].message)
        demande = self.racine / "memory/requests/D-0001-retrait.md"
        demande.parent.mkdir(parents=True)
        demande.write_text(DEMANDE_RETRAIT.format(cite=cite))
        d = [x for x in demandes_toutes(self.racine) if x.id == "D-0001"][0]
        ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-10-10", canal="conversation", citation="ok")
        r = verifier(self.racine, prive.controle_termes, self.base)
        self.assertEqual(r.erreurs(), [])
        self.assertIn("validé par D-0001", r.constats[0].message)

    def test_la_liste_supprimee_retire_tous_ses_termes(self):
        (self.racine / LISTE).unlink()
        erreurs = verifier(self.racine, prive.controle_termes, self.base).erreurs()
        self.assertEqual([e.message.split(" terme(s)")[0] for e in erreurs], ["2"])

    def test_le_hook_refuse_l_ecriture_d_un_terme(self):
        projet = config.Projet.charger(self.racine)

        def decide(chemin: str, contenu: str) -> str:
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux):
                hooks.pre_tool_use(projet, {"session_id": "t", "tool_name": "Write", "tool_input": {
                    "file_path": str(self.racine / chemin), "content": contenu}})
            return flux.getvalue()

        refus = decide("notes.md", "Le projet Mistral.\n")
        self.assertIn("fuite dans un fichier qui peut devenir public : terme privé n°1 de la liste", refus)
        self.assertNotIn("Mistral", refus)
        self.assertIn("fuite dans un fichier", decide("docs/mistral.md", "x\n"))
        self.assertNotIn("fuite", decide("notes.md", "Un projet.\n"))
        self.assertNotIn("fuite", decide("memory/notes.md", "Le projet Mistral.\n"))
        # Une fuite plus ancienne ne bloque pas chaque écriture suivante.
        (self.racine / "notes.md").write_text("Le projet Mistral.\n")
        self.assertNotIn("fuite", decide("notes.md", "Le projet Mistral.\nUne ligne de plus.\n"))

    def test_la_commande_ajoute_un_terme(self):
        with contextlib.redirect_stdout(io.StringIO()) as flux:
            self.assertEqual(cli.main(["--root", str(self.racine), "private", "term", "Acme", "Corp"]), 0)
            self.assertEqual(cli.cmd_prive(argparse.Namespace(root=str(self.racine), terme=["Acme Corp"])), 0)
        self.assertEqual(flux.getvalue(), f"terme ajouté à `{LISTE}`\nterme déjà dans `{LISTE}`\n")
        self.assertEqual(prive.termes(self.racine)[-1], "Acme Corp")
        for retiree in ("status", "lock", "extract", "recover", "install", "move"):
            with self.subTest(retiree), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                cli.main(["--root", str(self.racine), "private", retiree, "x"])


class TestModeRetire(Projet):
    """Un projet qui garde une mémoire privée d'une version d'avant l'apprend,
    et rien n'y est touché."""

    def constats(self) -> list[tuple[str, str]]:
        return [(c.chemin, c.message) for c in verifier(self.racine, prive.controle_mode_retire).erreurs()]

    def nommer(self, mode: str = "compagnon"):
        politique = self.racine / ".socle/policy.toml"
        politique.write_text(politique.read_text() + f'\n[private]\nmode = "{mode}"\n')

    def test_un_projet_sans_memoire_privee_n_en_entend_pas_parler(self):
        self.assertIsNone(prive.modes_retires(self.projet))
        self.assertEqual(self.constats(), [])
        self.assertNotIn("privée", self.socle("state")[1])

    def test_la_politique_le_verrou_et_la_zone_se_reconnaissent(self):
        zone, verrou = self.racine / "memory/private", self.racine / ".socle/private.lock"
        zone.mkdir()
        self.assertEqual([c for c, _ in self.constats()], ["memory/private"])
        verrou.write_text('commit = "0"\n')
        self.assertEqual([c for c, _ in self.constats()], [".socle/private.lock"])
        self.nommer("chiffre")
        (chemin, message), = self.constats()
        self.assertEqual(chemin, ".socle/policy.toml")
        self.assertEqual(message, prive.dire_les_modes_retires(".socle/policy.toml"))
        for mot in ("retirée du socle", "rien n'est effacé", "0.3.2", "`memory/private/`", "`.socle/private.lock`"):
            self.assertIn(mot, message)

    def test_l_installeur_refuse_la_mise_a_jour_sans_rien_poser(self):
        self.nommer()
        git(self.racine, "commit", "-qam", "une mémoire privée", "--no-verify")
        flux = io.StringIO()
        with contextlib.redirect_stdout(flux), contextlib.redirect_stderr(flux):
            self.assertEqual(installeur.installer(self.racine, "auto", source=MOTEUR), 2)
        self.assertIn("refus : `.socle/policy.toml` : la mémoire privée", flux.getvalue())
        self.assertEqual(git(self.racine, "status", "--porcelain"), "")

    def test_la_mise_a_jour_retire_le_skill_que_le_socle_n_a_plus(self):
        skill = self.racine / ".claude/skills/socle-private-memory/SKILL.md"
        outils.ecrire(skill, "---\nname: socle-private-memory\n---\n")
        self.assertIn("skill retiré, que le socle n'a plus : .claude/skills/socle-private-memory/SKILL.md",
                      installeur.poser_skills(self.racine))
        self.assertFalse(skill.parent.exists())
        self.assertEqual(len(installeur.poser_skills(self.racine)), 1)
        # Ce que le projet y a ajouté reste.
        outils.ecrire(skill, "x\n")
        outils.ecrire(skill.parent / "notes.md", "à nous\n")
        installeur.poser_skills(self.racine)
        self.assertEqual([p.name for p in skill.parent.iterdir()], ["notes.md"])

    def test_une_installation_neuve_ne_propose_rien_de_prive(self):
        racine = Path(tempfile.mkdtemp(prefix="socle-neuf-"))
        self.addCleanup(shutil.rmtree, racine, ignore_errors=True)
        git(racine, "init", "-q", "-b", "main")
        (racine / "calc.py").write_text("x = 1\n")
        depots_modeles.installer(racine)
        self.assertIsNone(prive.modes_retires(config.Projet.charger(racine)))
        for chemin in (".socle/policy.toml", "AGENTS.md", ".github/workflows/socle.yml"):
            texte = (racine / chemin).read_text(encoding="utf-8")
            for mot in ("compagnon", "SOCLE_PRIVE", "socle private", "mémoire privée", "[private]"):
                self.assertNotIn(mot, texte, chemin)


if __name__ == "__main__":
    unittest.main()
