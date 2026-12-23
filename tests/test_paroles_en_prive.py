"""ADR-0176 : dans un projet dont toute la mémoire est privée, ce que dit
l'humain ne s'écrit pas en public, et une entrée nouvelle qui s'y écrirait
est refusée."""

import argparse
import contextlib
import io
import re
import shutil
import unittest
import unittest.mock

from socle import cli, config, context as contexte, memory as memoire, private as prive, requests as demandes, utils as outils
from socle.report import Rapport
from tests import test_tout_prive
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite


class TestParolesEnPrive(test_tout_prive.ToutPrive):
    """Rien de ce que dit l'humain ne s'écrit en public sans que ce soit
    demandé, et ce qui s'y écrirait quand même est refusé (ADR-0176)."""

    MOTS = ("--relayed", "--by", "Théo", "--quote", "Oui, mais pas chez Orion")

    def publics(self) -> str:
        """Tout ce que le dépôt public porterait."""
        return "\n".join((self.racine / c).read_text() for c in outils.fichiers_courants(self.racine)
                         if memoire.est_memoire(c) and (self.racine / c).is_file())

    def places(self, **options) -> list[tuple[str, str]]:
        """(niveau, identifiant) des constats de `prive.couches`."""
        ctx = contexte.Contexte(config.Projet.charger(self.racine), **{"etage": "agent", "base": self.base, **options})
        r = Rapport()
        prive.controle_couches(ctx, r)
        return [(c.gravite, re.search(r"`((?:ADR|JA|[A-Z])-[\w-]+)`", c.message)[1]) for c in r.constats]

    def test_une_decision_s_ecrit_dans_la_zone_privee(self):
        for args in (("On démarche Orion ?", "valider"), ("Ne plus démarcher Orion", "--unprompted")):
            with self.subTest(args):
                code, sortie = self.socle("decision", *args, *self.MOTS)
                self.assertEqual(code, 0, sortie)
                self.assertIn(f"memory/private/requests/{P}D-000", sortie)
        self.assertNotIn("Orion", self.publics())
        d = {x.id: x for x in demandes.toutes(self.racine)}[f"{P}D-0004"]
        self.assertTrue(d.validee)
        self.assertEqual(demandes.verifier_reponse(d), [])
        self.assertTrue(d.texte.startswith("<!-- socle: couche=demandes zone=privee -->\n"))
        self.livrer()
        self.assertEqual([c for c in self.constats() if "`backlog@" not in c], [])
        # Le dépôt privé absent, rien ne s'écrit à l'aveugle, ni en public.
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        code, sortie = self.socle("decision", "On démarche Orion ?", "valider", *self.MOTS)
        self.assertEqual(code, 2)
        self.assertIn("mémoire privée indisponible", sortie)
        self.assertNotIn("Orion", self.publics())

    def test_un_gabarit_de_demande_passe_en_prive(self):
        self.assertEqual(demandes.rendre_privee("<!-- socle: couche=demandes zone=publique -->\n# D\n\n[x](../../x.md)\n", "fr"),
                         "<!-- socle: couche=demandes zone=privee -->\n# D\n\n[x](../../../x.md)\n")

    def test_la_zone_demandee_l_emporte_sur_la_couche(self):
        projet = config.Projet.charger(self.racine)
        self.assertEqual(prive.zone_d_ecriture(projet, "D"), (True, None))
        self.assertEqual(prive.zone_d_ecriture(projet, "D", public=True), (False, None))
        with unittest.mock.patch.object(prive, "couches_privees", lambda projet: {"journal"}):
            self.assertEqual(prive.zone_d_ecriture(projet, "D"), (False, None))
            self.assertEqual(prive.zone_d_ecriture(projet, "J"), (True, None))
            self.assertEqual(prive.zone_d_ecriture(projet, "D", prive=True), (True, None))

    def test_l_approbation_de_l_humain_aussi(self):
        politique = self.racine / ".socle/policy.toml"
        politique.write_text(politique.read_text() + "\n# Orion\n")
        with contextlib.redirect_stdout(io.StringIO()) as sortie, \
                unittest.mock.patch("socle.hooks.sous_un_agent", return_value=False):
            code = cli.cmd_approve(argparse.Namespace(root=str(self.racine), files=[".socle/policy.toml"], keys=None,
                                                      text="Pour le client Orion."))
        self.assertEqual(code, 0, sortie.getvalue())
        self.assertNotIn("Orion", self.publics())
        approbation = self.lire(f"memory/private/requests/{P}D-0004-approbation-humaine.md")
        self.assertIn("zone=privee", approbation)
        self.assertIn("](../../../", approbation)
        self.livrer()
        self.assertEqual(self.tous_les_refus(), [])

    def tous_les_refus(self) -> list[str]:
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.base)
        return [c.message for c in contexte.executer(ctx, ["protege.fichiers", "memoire.references", "memoire.format",
                                                           "demandes.contrat", "demandes.reponses"]).erreurs()]

    def test_l_initialisation_aussi(self):
        (self.racine / "README.md").write_text("# Le projet\n")
        cadrage = self.dossier / "cadrage.md"
        cadrage.write_text("# Orion\n\nLe client.\n")
        code, sortie = self.socle("init", "--repo", "--brief", str(cadrage))
        self.assertEqual(code, 0, sortie)
        self.assertIn("git -C memory/private add -A", sortie)
        self.assertNotIn("README", self.publics())
        self.assertNotIn("Orion", self.publics())
        self.assertIn(f"## {P}F-0002 — ", self.lire("memory/private/canonical.md"))
        questions = self.lire(f"memory/private/requests/{P}D-0004-questions-de-depart.md")
        self.assertIn("zone=privee", questions)
        self.assertIn("](../archives/cadrage.md)", questions)
        self.livrer()
        self.assertEqual(self.tous_les_refus(), [])
        self.assertEqual(self.places(), [])
        shutil.rmtree(self.prive)
        code, sortie = self.socle("init")
        self.assertEqual(code, 2)
        self.assertIn("la mettre en place d'abord", sortie)

    def test_une_entree_nouvelle_en_public_est_refusee(self):
        self.assertEqual(self.places(), [])
        for type_, titre in (("need", "Tripler"), ("journal", "Un jour"), ("directive", "Une consigne"),
                             ("fact", "Un fait"), ("adr", "Tripler"), ("request", "Tripler")):
            code, sortie = self.socle("new", type_, titre, "--public")
            self.assertEqual(code, 0, sortie)
        self.assertEqual(self.socle("decision", "On démarche Orion ?", "valider", "--public", *self.MOTS)[0], 0)
        jour = sorted(memoire.Memoire.charger(self.racine).entrees("J"), key=lambda e: e.prive)[0].id
        attendu = {("erreur", i) for i in ("B-0001", jour, "C-0001", "F-0001", "ADR-0001", "D-0001", "D-0002")}
        self.assertEqual(set(self.places()), attendu)
        self.assertEqual(set(self.places(etage="git")), attendu)
        # Quelques couches privées seulement : `--public` y est un choix.
        politique = self.racine / ".socle/policy.toml"
        politique.write_text(politique.read_text().replace('"canonique", ', ""))
        self.assertEqual(self.places(), [])

    def test_un_depot_sans_commit_ne_publie_pas_la_memoire_qu_il_reprend(self):
        projet = config.Projet.charger(self.racine)
        self.assertEqual(self.socle("new", "journal", "Repris d'ailleurs", "--public")[0], 0)
        with unittest.mock.patch.object(outils, "a_des_commits", lambda racine: False):
            for etage, attendu in (("agent", []), ("git", ["1 entrée(s) en public dans un dépôt sans commit"])):
                ctx = contexte.Contexte(projet, etage=etage, base=None)
                dits = [c.message[:47] for c in contexte.executer(ctx, ["prive.couches"]).erreurs()]
                self.assertEqual(dits, attendu)

    def test_la_demande_de_la_conversion_s_ecrit_en_public(self):
        self.repondre("D-0001", "Convertir", "L'agent lance `socle private convert` ?", "Oui")
        self.assertEqual(self.places(), [])

    def test_une_branche_deja_poussee_en_repart(self):
        """D-0356 : ce que le contrôle refuse, déjà poussé et pas encore
        fusionné. Ce qui se bascule se bascule ; le reste est dit."""
        self.assertEqual(self.socle("new", "need", "Tripler pour Orion", "--public")[0], 0)
        self.assertEqual(self.socle("decision", "On démarche Orion ?", "valider", "--public", *self.MOTS)[0], 0)
        self.assertEqual(set(self.places()), {("erreur", "B-0001"), ("erreur", "D-0001")})
        poussee = self.commit("En public")
        git(self.racine, "update-ref", "refs/remotes/origin/suite", poussee)
        self.assertEqual(set(self.places()), {("erreur", "B-0001"), ("avertissement", "D-0001")})
        code, sortie = self.socle("private", "move", "B-0001")
        self.assertEqual(code, 0, sortie)
        tete = self.livrer()
        for options in ({}, {"etage": "git"}, {"base": poussee}, {"etage": "ci", "tete": tete}):
            with self.subTest(options):
                self.assertNotIn("erreur", dict(self.places(**options)))
                ctx = contexte.Contexte(config.Projet.charger(self.racine),
                                        **{"etage": "agent", "base": self.base, **options})
                self.assertEqual(contexte.executer(ctx, ["memoire.ajout-seul"]).erreurs(), [])

    def test_une_memoire_pas_encore_convertie_vit_en_public(self):
        """Ses entrées d'avant changent et s'archivent ; seules les nouvelles
        sont privées."""
        git(self.racine, "checkout", "-q", "--detach", git(self.racine, "rev-parse", f"{self.base}^").strip())
        git(self.prive, "checkout", "-q", "--detach", prive.lire_verrou(self.racine))
        self.assertTrue((self.racine / "memory/journal/2026-12.md").is_file())
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.changer("memory/backlog/B-0001-un-besoin.md", ("statut : ouvert", "statut : en cours"))
        fait = self.lire("memory/canonical.md")
        debut = fait.index("## F-0001")
        (self.racine / "memory/canonical.md").write_text(fait[:debut])
        journal = self.racine / "memory/journal/2026-12.md"
        journal.write_text(journal.read_text() + "\n## J-2026-12-24-A — Un fait archivé\n\n#" + fait[debut:])
        self.assertIn("F-0001", memoire.Memoire.charger(self.racine).definitions())
        self.assertEqual(self.places(), [])
        journal.write_text(journal.read_text() + "\n## J-2026-12-24-B — Une note\n\nFait.\n")
        self.assertEqual(self.places(), [("erreur", "J-2026-12-24-B")])


if __name__ == "__main__":
    unittest.main()
