import unittest
from pathlib import Path

from socle import config, memory as memoire, requests as demandes, utils as outils
from tests import depots_modeles

CANONIQUE = """<!-- socle: couche=canonique zone=publique -->
# Mémoire canonique

## F-0001 — Le traitement par lots lit 70 452 lignes

> statut : mesuré · preuve : cmd:`cargo run -- lots 7, taille 7` · date : 2026-10-10

Mesuré sur le binaire de base.

## F-0002 — ~~La copie des tampons coûte 20 %~~

> statut : Réfuté
> Réfutation : F-0001

Corps conservé.

```markdown
## F-0099 — un exemple dans un bloc de code
```
"""


class TestAnalyse(unittest.TestCase):
    def test_entete_et_entrees(self):
        f = memoire.analyser("memory/canonical.md", CANONIQUE)
        self.assertEqual((f.couche, f.zone), ("canonique", "publique"))
        self.assertEqual([e.id for e in f.entrees], ["F-0001", "F-0002"])

    def test_metadonnees_et_commande_avec_virgule(self):
        e = memoire.analyser("memory/canonical.md", CANONIQUE).entrees[0]
        self.assertEqual(e.statut, "mesure")
        self.assertEqual(e.refs("preuve"), [("cmd", "cargo run -- lots 7, taille 7")])

    def test_fait_barre_et_meta_sur_deux_lignes(self):
        e = memoire.analyser("memory/canonical.md", CANONIQUE).entrees[1]
        self.assertTrue(e.barre)
        self.assertEqual(e.titre, "La copie des tampons coûte 20 %")
        self.assertEqual(e.statut, "refute")
        self.assertEqual(e.refs("refutation"), [("id", "F-0001")])

    def test_un_diese_final_colle_a_un_mot_reste_dans_le_titre(self):
        # T-0021 : seule une fermeture précédée d'une espace se retire.
        texte = ("<!-- socle: couche=canonique zone=publique -->\n# Mémoire canonique\n\n"
                 "## F-0001 — La CI passe dans un projet C#\n\n> statut : supposé\n\n"
                 "## F-0002 — La CI passe dans un projet F# ##\n\n> statut : supposé\n\n"
                 "## F-0003 — Une fermeture se retire encore ###   \n\n> statut : supposé\n")
        f = memoire.analyser("memory/canonical.md", texte)
        self.assertEqual([e.titre for e in f.entrees],
                         ["La CI passe dans un projet C#", "La CI passe dans un projet F#",
                          "Une fermeture se retire encore"])

    def test_les_branches_gardees_par_les_entrees_ouvertes_du_backlog(self):
        """T-0408 (ADR-0195) : dans les deux langues, à toute forme d'entrée,
        tant qu'elle est ouverte."""
        def fichier(ident: str, meta: str, dossier: str = "memory/backlog") -> tuple[str, memoire.FichierMemoire]:
            chemin = f"{dossier}/{ident}-essai.md"
            return chemin, memoire.analyser(chemin, "<!-- socle: couche=backlog zone=publique -->\n"
                                                    f"# {ident} — Essai\n\n> {meta}\n")
        mem = memoire.Memoire(Path("."), None, dict((
            fichier("B-0001", "statut : ouvert · branche : `proto/a`, origin/proto/b"),
            fichier("T-0001", "status : open · branch : proto/a"),
            fichier("L-0001", "statut : fait · branche : proto/c", "memory/backlog/closed"),
            fichier("T-0002", "statut : ouvert · branche : "),
        )))
        self.assertEqual(memoire.branches_gardees(mem), {"proto/a": ["B-0001", "T-0001"], "proto/b": ["B-0001"]})

    def test_rien_n_est_lu_dans_un_bloc_de_code(self):
        self.assertNotIn("F-0099", [i for i, _ in memoire.mentions(CANONIQUE)])

    def test_archive_imbriquee_dans_le_journal(self):
        texte = ("<!-- socle: couche=journal zone=publique -->\n# Journal\n\n"
                 "## J-2026-10-12-A — Backlog clos\n\n### B-0003 — Lien mort\n\n> statut : fait\n")
        f = memoire.analyser("memory/journal/2026-10.md", texte)
        b = [e for e in f.entrees if e.type == "B"][0]
        self.assertEqual(b.parent, "J-2026-10-12-A")
        self.assertTrue(b.archivee)

    def test_identifiants_valides_seulement(self):
        texte = "F-0001, J-2026-10-10-A, ADR-0003 ; pas F-12 ni J-0001 ni XF-0001."
        self.assertEqual([i for i, _ in memoire.mentions(texte)], ["F-0001", "J-2026-10-10-A", "ADR-0003"])

    def test_un_identifiant_se_decoupe_en_son_type_et_son_numero(self):
        self.assertEqual(memoire.decouper_id("JA-0002"), ("JA", "0002"))
        self.assertEqual(memoire.decouper_id("J-2026-10-10-A"), ("J", "2026-10-10-A"))
        for faux in ("F-12", "J-0001", "F-2026-10-10-A", "XF-0001", "note"):
            with self.subTest(faux):
                self.assertIsNone(memoire.decouper_id(faux))
                self.assertIsNone(memoire.type_d_id(faux))
        self.assertEqual([memoire.type_d_id(i) for i in ("D-0007", "ADR-0001", "C-0003")], ["D", "ADR", "C"])
        self.assertTrue(memoire.id_valide("J", "2026-10-10-A"))
        self.assertFalse(memoire.id_valide("F", "2026-10-10-A"))

    def test_les_chemins_de_la_memoire(self):
        self.assertTrue(memoire.est_memoire("memory/canonical.md"))
        self.assertFalse(memoire.est_memoire("docs/memory/notes.md"))
        reponse = "memory/requests/D-0001-essai.answer.toml"
        self.assertTrue(memoire.est_reponse(reponse))
        self.assertFalse(memoire.est_reponse("memory/requests/D-0001-essai.md"))
        self.assertEqual(memoire.demande_de_reponse(reponse), "memory/requests/D-0001-essai.md")
        self.assertEqual(demandes.chemin_reponse("memory/requests/D-0001-essai.md"), reponse)

    def test_couche_imposee_par_l_emplacement(self):
        self.assertEqual(memoire.couche_attendue("memory/journal/2026-10.md"), "journal")
        self.assertEqual(memoire.couche_attendue("memory/private/canonical.md"), "inconnue")
        self.assertIsNone(memoire.couche_attendue("memory/archives/cadrage.md"))
        self.assertEqual(memoire.couche_attendue("memory/notes.md"), "inconnue")


class TestLectureProuvee(unittest.TestCase):
    def test_l_empreinte_suit_le_texte(self):
        a = memoire.analyser("memory/canonical.md", CANONIQUE).entrees[0]
        b = memoire.analyser("memory/canonical.md", CANONIQUE.replace("binaire de base", "binaire AVX2")).entrees[0]
        self.assertRegex(memoire.empreinte_entree(a), r"^[0-9a-f]{8}$")
        self.assertNotEqual(memoire.empreinte_entree(a), memoire.empreinte_entree(b))
        espaces = memoire.analyser("memory/canonical.md", CANONIQUE.replace("base.", "base.   ")).entrees[0]
        self.assertEqual(memoire.empreinte_entree(a), memoire.empreinte_entree(espaces))
        # La ligne de métadonnées n'y compte pas, mais compte dans celle du
        # texte entier, que portent les citations d'avant D-0086.
        statut = memoire.analyser("memory/canonical.md", CANONIQUE.replace("statut : mesuré", "statut : supposé")
                                  .replace(" · date : 2026-10-10", "")).entrees[0]
        self.assertNotEqual(a.meta, statut.meta)
        self.assertEqual(memoire.empreinte_entree(a), memoire.empreinte_entree(statut))
        self.assertNotEqual(memoire.empreinte_texte_entier(a), memoire.empreinte_texte_entier(statut))

    def test_citations(self):
        texte = "Voir ADR-0003@0a1b2c3d, F-0001 (sans empreinte) et lu : decisions@deadbeef.\n```\nF-0002@11111111\n```"
        self.assertEqual(memoire.citations(texte), [("ADR-0003", "0a1b2c3d", 1)])
        self.assertEqual(memoire.citations_index(texte), [("decisions", "deadbeef", 1)])


class TestReferences(unittest.TestCase):
    def test_types_de_reference(self):
        refs = memoire.references("commit:3f2a9c1, fichier:src/x.rs:12 ; J-2026-10-10-A et url:https://exemple.org")
        self.assertEqual(refs, [("commit", "3f2a9c1"), ("fichier", "src/x.rs:12"),
                                ("url", "https://exemple.org"), ("id", "J-2026-10-10-A")])

    def test_la_ponctuation_finale_n_est_pas_dans_la_reference(self):
        # B-0020 : un SHA suivi d'un point ou d'une parenthèse était refusé.
        refs = memoire.references("(commit:3f2a9c1). Voir fichier:docs/a_(b).md, puis fichier:src/x.rs:12.")
        self.assertEqual(refs, [("commit", "3f2a9c1"), ("fichier", "docs/a_(b).md"), ("fichier", "src/x.rs:12")])
        self.assertEqual(memoire.sans_ponctuation_finale("3f2a9c1)."), "3f2a9c1")

    def test_accent_grave_fermant_n_ouvre_pas_de_reference(self):
        self.assertEqual(memoire.references("les références `commit:` et aux identifiants `x`"), [])

    def test_le_champ_d_un_refus_du_journal_des_hooks_n_est_pas_une_reference(self):
        # B-0388 : le quatrième champ d'un refus de l'étage git-pre-commit,
        # recopié tel quel ou entre accents graves, se lisait comme un commit.
        for texte in ("refus git-pre-commit:hooks.filtre, puis git-pre-commit:memoire.references",
                      "le refus `git-pre-commit:hooks.filtre`", "un_commit:abc1234 et prefile:x/y.md"):
            self.assertEqual(memoire.references(texte), [], texte)

    def test_le_controle_ne_refuse_pas_le_champ_recopie_dans_une_entree(self):
        # B-0388, au niveau du contrôle : une entrée du journal qui classe un
        # refus par son champ passe ; un commit inexistant, cité en début de
        # mot à côté, reste refusé.
        import contextlib
        import io
        import os
        import subprocess
        import tempfile

        from socle import context as contexte, installer as installeur

        racine = Path(tempfile.mkdtemp(prefix="socle-b0388-"))
        env = {**os.environ, "HOME": str(racine), "GIT_CONFIG_NOSYSTEM": "1"}
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=racine, check=True, env=env)
        (racine / "calc.py").write_text("X = 1\n", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(racine, "python", "@essai", source=Path(__file__).resolve().parent.parent / "engine")
        journal = next((racine / "memory" / "journal").glob("*.md"))
        journal.write_text(journal.read_text(encoding="utf-8") + (
            "\n## J-2026-11-29-Z — Les refus de la séance\n\n"
            "Deux refus git-pre-commit:hooks.filtre, un `git-pre-commit:memoire.references`, un "
            "`git-pre-push:docs.copie` ; voir commit:abcdef0.\n"), encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=racine, check=True, env=env)
        rapport = contexte.executer(contexte.Contexte(config.Projet.charger(racine), etage="ci", base=None),
                                    ids=["memoire.references"])
        fautes = [c.message for c in rapport.constats if c.controle == "memoire.references"]
        self.assertFalse([f for f in fautes if "hooks.filtre" in f or "memoire.references" in f
                          or "docs.copie" in f], fautes)
        self.assertTrue([f for f in fautes if "abcdef0" in f], fautes)

    def test_les_etages_de_la_trace_sont_ceux_qu_ecrivent_les_refus(self):
        # Un étage nouveau dans `tracer_refus` rejoint `ETAGES_DE_LA_TRACE`,
        # sans quoi son champ recopié se lirait comme un `depot:chemin`.
        import re

        source = (Path(__file__).resolve().parent.parent / "engine" / "socle" / "hooks.py").read_text(encoding="utf-8")
        etages = set(re.findall(r'tracer_refus\([^,]+, "([^"]+)"', source))
        self.assertTrue(etages)
        self.assertLessEqual(etages, set(config.ETAGES_DE_LA_TRACE))

    def test_une_reference_en_debut_de_mot_reste_lue(self):
        refs = memoire.references("voir commit:3f2a9c1, `commit:4e5f6a7` et (fichier:docs/a.md) ; url:https://x.org")
        self.assertEqual(refs, [("commit", "3f2a9c1"), ("commit", "4e5f6a7"), ("fichier", "docs/a.md"),
                                ("url", "https://x.org")])


class TestMotifs(unittest.TestCase):
    def test_etoile_ne_traverse_pas_les_repertoires(self):
        self.assertTrue(outils.correspond("src/a.rs", "src/*.rs"))
        self.assertFalse(outils.correspond("src/b/a.rs", "src/*.rs"))

    def test_double_etoile(self):
        self.assertTrue(outils.correspond("a.md", "**/*.md"))
        self.assertTrue(outils.correspond("x/y/a.md", "**/*.md"))
        self.assertTrue(outils.correspond("memoire/archives/x/y.md", "memoire/archives/**"))
        self.assertFalse(outils.correspond("memoire/actif.md", "memoire/archives/**"))

    def test_trailers(self):
        msg = "Sujet\n\nCorps.\n\nCo-Authored-By: Claude <x@y>\nSocle-Hooks: SessionStart=1 PreToolUse=3"
        self.assertEqual(outils.trailers(msg)["socle-hooks"], ["SessionStart=1 PreToolUse=3"])
        self.assertEqual(outils.trailers("Sujet seul"), {})


if __name__ == "__main__":
    unittest.main()


class TestFichierJournal(unittest.TestCase):
    """ADR-0022 : un mois dont le fichier atteindrait son budget continue dans
    le suivant, au lieu de bloquer tout commit qui ajoute au journal."""

    def test_le_mois_continue_dans_un_second_fichier(self):
        import tempfile

        dossier = Path(tempfile.mkdtemp(prefix="socle-journal-"))
        self.addCleanup(__import__("shutil").rmtree, dossier, ignore_errors=True)
        self.assertEqual(memoire.fichier_journal(dossier, "2026-10", 100, 20).name, "2026-10.md")
        (dossier / "2026-10.md").write_text("x" * 90)
        self.assertEqual(memoire.fichier_journal(dossier, "2026-10", None, 20).name, "2026-10.md")
        self.assertEqual(memoire.fichier_journal(dossier, "2026-10", 100, 5).name, "2026-10.md")
        self.assertEqual(memoire.fichier_journal(dossier, "2026-10", 100, 20).name, "2026-10-2.md")
        (dossier / "2026-10-2.md").write_text("y")
        # Le mois a continué : on n'écrit plus dans le premier, même s'il a de la place.
        self.assertEqual(memoire.fichier_journal(dossier, "2026-10", 100, 5).name, "2026-10-2.md")

    def test_le_budget_d_un_fichier_vient_des_garde_fous(self):
        from socle import config

        p = config.Projet(racine=Path("."))
        p.garde_fous = {"budgets": {"memory/journal/*.md": {"max_bytes": 100}}}
        self.assertEqual(p.budget_octets("memory/journal/2026-10.md"), 100)
        self.assertIsNone(p.budget_octets("memory/active.md"))


class TestMargeDuJournal(unittest.TestCase):
    """T-0244 : `socle new journal` garde à l'entrée qu'il pose la marge d'une
    entrée remplie, 8 000 octets ; à 2 000, l'entrée se posait dans un
    fichier qui ne la tiendrait pas, et le refus de budget venait après."""

    @classmethod
    def setUpClass(cls):
        import contextlib
        import io
        import shutil
        import tempfile

        from socle import installer as installeur
        from tests.projet_d_essai import git

        cls.dossier = Path(tempfile.mkdtemp(prefix="socle-marge-journal-"))
        cls.addClassCleanup(shutil.rmtree, cls.dossier, ignore_errors=True)
        cls.racine = cls.dossier / "projet"
        cls.racine.mkdir()
        git(cls.racine, "init", "-q", "-b", "main")
        (cls.racine / "calc.py").write_text("x = 1\n")
        depots_modeles.installer(cls.racine)

    def poser(self, reste: int) -> str:
        """Remplit le fichier du mois jusqu'à `reste` octets de son budget,
        pose une entrée par `socle new journal`, et rend le nom du fichier
        qui la reçoit."""
        import contextlib
        import io
        from datetime import date

        from socle import cli

        projet = config.Projet.charger(self.racine)
        mois = date.today().isoformat()[:7]
        dossier = self.racine / projet.chemins.journal
        for f in dossier.glob(f"{mois}*.md"):
            f.unlink()
        budget = projet.budget_octets(f"{projet.chemins.journal}/{mois}.md")
        self.assertIsNotNone(budget)
        entete = f"<!-- socle: couche=journal zone=publique -->\n# Journal — {mois}\n"
        (dossier / f"{mois}.md").write_text(entete + "x" * (budget - reste - len(entete.encode("utf-8"))) + "\n",
                                            encoding="utf-8")
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            code = cli.main(["--root", str(self.racine), "new", "journal", "Une entrée"])
        self.assertEqual(code, 0, sortie.getvalue())
        return Path(sortie.getvalue().strip().splitlines()[-1].split("\t")[-1]).name

    def test_a_moins_de_8000_octets_du_budget_l_entree_ouvre_le_fichier_suivant(self):
        from datetime import date

        mois = date.today().isoformat()[:7]
        # 5 000 octets de reste tenaient le squelette et 2 000 de marge.
        self.assertEqual(self.poser(5000), f"{mois}-2.md")

    def test_au_dela_de_8000_octets_du_budget_l_entree_reste_dans_le_courant(self):
        from datetime import date

        mois = date.today().isoformat()[:7]
        self.assertEqual(self.poser(9500), f"{mois}.md")

