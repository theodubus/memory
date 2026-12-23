"""B-0515 : un projet dont toute la mémoire est privée travaille comme les
autres. Son lot se relit avec ses critères, deux sessions n'y prennent pas le
même numéro, et rien n'y est dû en public."""

import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import (checks_memory as controles_memoire, config, context as contexte, direction, hooks, human as humain,
                   identifiers as identifiants, memory as memoire, private as prive, private_setup as prive_installation,
                   review as revue, utils as outils)
from tests import depots_modeles, test_conversion
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite
LOT = """<!-- socle: couche=backlog zone={zone} -->
# {ident} — Lot — doubler

> statut : en cours · origine : {p}J-2026-12-01-A · après : {p}T-0001 · lu : backlog@e3b0c442 · utilisation-début : inconnue

La tâche du besoin.
"""


class ToutPrive(test_conversion.Projet):
    """Un projet converti, sa branche fusionnée, son dépôt privé poussé ; le
    travail suivant part d'une branche neuve."""

    def setUp(self):
        super().setUp()
        self.autoriser()
        self.convertir()
        self.distant = self.dossier / "prive.git"
        git(self.dossier, "init", "-q", "--bare", "-b", "main", str(self.distant))
        git(self.prive, "remote", "add", "origin", str(self.distant))
        self.fusionner(self.livrer())
        git(self.racine, "checkout", "-q", "-b", "suite")

    def fusionner(self, sha: str):
        """La branche publique fusionnée, la branche principale du dépôt privé
        au commit de son verrou."""
        git(self.racine, "update-ref", "refs/remotes/origin/main", sha)
        git(self.prive, "push", "-q", "origin", f"{prive.lire_verrou(self.racine, sha)}:refs/heads/main")
        self.base = sha

    def ecrire_en_prive(self, chemin: str, texte: str):
        (self.prive / chemin).parent.mkdir(parents=True, exist_ok=True)
        (self.prive / chemin).write_text(texte)

    def changer(self, chemin: str, *paires: tuple[str, str]):
        texte = self.lire(chemin)
        for avant, apres in paires:
            self.assertIn(avant, texte)
            texte = texte.replace(avant, apres)
        (self.racine / chemin).write_text(texte)


class TestRevue(ToutPrive):
    def travailler(self):
        """Le lot privé et sa tâche faite, une décision privée, du code."""
        self.ecrire_en_prive(f"backlog/{P}L-0001-doubler.md", LOT.format(ident=f"{P}L-0001", zone="privee", p=P))
        self.changer(f"memory/private/backlog/{P}T-0001-doubler.md", ("- [ ] Un test", "- [x] Un test"),
                     ("statut : ouvert", "statut : fait · ref : ce commit"), ("Voir [", f"Selon {P}ADR-0001. Voir ["))
        self.ecrire_en_prive(f"decisions/{P}ADR-0002-vite.md", f"<!-- socle: couche=decisions zone=privee -->\n"
                             f"# {P}ADR-0002 — Vite\n\n> statut : acceptée · date : 2026-12-23 · lu : decisions@e3b0c442\n\n"
                             "## Décision\n\nVite.\n")
        (self.racine / "calc.py").write_text("def double(x):\n    return x + x\n")

    def test_un_lot_prive_se_relit_avec_ses_criteres(self):
        self.travailler()
        self.livrer()
        projet = config.Projet.charger(self.racine)
        self.assertEqual(revue.lot_de_la_revue(projet).id, f"{P}L-0001")
        self.assertEqual(revue.lot_de_la_revue(projet, "L-0001").id, f"{P}L-0001")
        code, texte = self.socle("review")
        self.assertEqual(code, 0, texte)
        for attendu in ("**Ce lot est privé**", "+    return x + x",
                        "## Les entrées du backlog que sert le lot : leurs critères sont ta barre\n\n"
                        f"# {P}T-0001 — Doubler", "- [x] Un test",
                        f"## Les entrées que le lot ouvre : ce qu'il renvoie au backlog\n\n- {P}L-0001",
                        f"## Les décisions et les demandes que le lot écrit\n\n# {P}ADR-0002 — Vite",
                        f"## Les décisions et les demandes qu'elles citent\n\n# {P}D-0001", f"\n# {P}ADR-0001 — "):
            self.assertIn(attendu, texte)
        self.assertNotIn("private.lock", texte)
        self.assertNotIn(f"# {P}B-0002", texte)
        lot = f"memory/private/backlog/{P}L-0001-doubler.md"
        self.assertIn("### Passe 1 — ", self.lire(lot))
        # La passe commitée, le verrou avance : c'est toujours la même.
        self.livrer()
        self.assertIn("la passe 1 du lot", self.socle("review")[1])
        self.assertNotIn("### Passe 2", self.lire(lot))

    def test_un_lot_public_ne_donne_rien_de_prive(self):
        self.travailler()
        (self.prive / f"backlog/{P}L-0001-doubler.md").unlink()
        public = self.racine / "memory/backlog/L-0002-doubler.md"
        public.parent.mkdir(exist_ok=True)
        public.write_text(LOT.format(ident="L-0002", zone="publique", p=""))
        self.livrer()
        code, texte = self.socle("review")
        self.assertEqual(code, 0, texte)
        self.assertIn("+    return x + x", texte)
        self.assertIn("- L-0002 — Lot — doubler", texte)
        for absent in (f"{P}T-0001", f"{P}ADR-0002", "memory/private", "Ce lot est privé"):
            self.assertNotIn(absent, texte)

    def test_le_lot_qui_convertit_la_memoire_n_ouvre_pas_ce_qu_elle_avait(self):
        projet = config.Projet.charger(self.racine)
        avant = git(self.racine, "rev-parse", f"{self.base}^").strip()
        servis, ouverts = revue.sujets_du_lot(projet, avant, avec_prive=True)
        self.assertEqual((servis, ouverts), ([], []))
        self.assertEqual([e.id for e in revue.decisions_ecrites(projet, avant, avec_prive=True)], [f"{P}D-0003"])

    def test_la_memoire_privee_du_debut_du_lot_ne_se_lit_pas(self):
        """Elle paraîtrait toute ouverte par le lot : rien ne se relit."""
        self.travailler()
        self.livrer()
        neuf = self.dossier / "neuf"
        git(self.dossier, "init", "-q", "-b", "main", str(neuf))
        projet = config.Projet.charger(self.racine)
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        (neuf / ".git").rename(self.prive / ".git")
        with self.assertRaisesRegex(revue.ReferenceRefusee, "ne se lit pas ici"):
            revue.sujets_du_lot(projet, self.base, avec_prive=True)

    def test_la_revue_de_cap_part_d_une_revue_consignee_en_prive(self):
        self.ecrire_en_prive(f"backlog/{P}L-0001-doubler.md", LOT.format(ident=f"{P}L-0001", zone="privee", p=P))
        journal = self.prive / "journal/2026-12.md"
        journal.write_text(journal.read_text() + f"\n## {P}J-2026-12-24-A — La revue de cap\n\n"
                           f"> revue-de-cap : {P}L-0001\n\nRien à suggérer.\n")
        revue_ = self.livrer()
        (self.racine / "notes.txt").write_text("un commit de plus\n")
        self.commit("Autre chose")
        self.changer(f"memory/private/backlog/{P}B-0001-un-besoin.md", ("statut : ouvert", "statut : ouvert · réserve : plus tard"))
        self.livrer()
        self.changer(f"memory/private/backlog/{P}B-0001-un-besoin.md", (" · réserve : plus tard", ""))
        self.ecrire_en_prive(f"backlog/{P}B-0009-tripler.md", test_conversion.BESOIN.format(
            n=9, titre="Tripler", statut="ouvert", ref="", x=" ").replace("# B-", f"# {P}B-").replace("publique", "privee"))
        self.livrer()
        e = memoire.Memoire.charger(self.racine).entree(f"{P}J-2026-12-24-A")
        self.assertEqual(direction.commit_de_l_entree(self.racine, e), revue_)
        self.assertEqual(direction.passes_en_reserve(config.Projet.charger(self.racine), revue_), {f"{P}B-0001"})
        code, texte = self.socle("direction")
        self.assertEqual(code, 0, texte)
        for attendu in (f"tenue à {P}L-0001 ; le commit qui l'a écrite : {revue_[:10]}", "- entrées ouvertes : 1 (besoins 1)",
                        f"- lots repoussés, ouverts alors et toujours ouverts : 1 — {P}L-0001", "- `memory/private/canonical.md`",
                        "`memory/private/directives.md`, les consignes de l'humain en vigueur (1)", "memory/private/journal/"):
            self.assertIn(attendu, texte)

    def test_le_commit_public_d_un_commit_prive(self):
        premier = prive.lire_verrou(self.racine, self.base)
        self.assertEqual(prive.commit_public(self.racine, premier), self.base)
        self.ecrire_en_prive("notes.md", "Une note.\n")
        pas_encore = self.commit("Une note", self.prive)
        self.assertIsNone(prive.commit_public(self.racine, pas_encore))


class TestNumeros(ToutPrive):
    """Deux sessions parties du même commit, chacune sa branche publique et la
    branche privée du même nom."""

    def besoin(self, n: int, titre: str, corps: str = "Le double de `calc.py`.") -> str:
        chemin = f"backlog/{P}B-{n:04d}-{test_conversion.decrire(titre)}.md"
        self.ecrire_en_prive(chemin, test_conversion.BESOIN.format(n=n, titre=titre, statut="ouvert", ref="", x=" ")
                             .replace("# B-", f"# {P}B-").replace("publique", "privee")
                             .replace("origine : ", f"origine : {P}").replace("Le double de `calc.py`.", corps))
        return f"memory/private/{chemin}"

    def session(self, branche: str, depart: str):
        """Les deux dépôts sur la branche de ce nom, partie de ce commit public."""
        git(self.racine, "checkout", "-q", "-B", branche, depart)
        git(self.prive, "checkout", "-q", "-B", branche, prive.lire_verrou(self.racine))

    def une_autre_session_fusionne(self):
        """Elle prend le numéro 3 pour un autre besoin, et sa branche se fusionne."""
        depart = self.base
        self.session("autre", depart)
        self.besoin(3, "Quadrupler")
        self.fusionner(self.livrer())
        self.base = depart
        self.session("suite", depart)

    def juges(self, *args) -> list[str]:
        """Les constats du contrôle des numéros, aux trois étages."""
        return [c for options in ({}, {"etage": "git"}, {"etage": "ci", "tete": "HEAD"})
                for c in self.constats(**options) if c.startswith("memoire.collisions")]

    def test_un_numero_qu_une_branche_du_depot_prive_a_pris(self):
        self.session("autre", self.base)
        self.besoin(3, "Quadrupler")
        git(self.prive, "push", "-q", "origin", f"{self.commit('Quadrupler', self.prive)}:refs/heads/autre")
        self.session("suite", self.base)
        self.assertEqual(identifiants.pris_ailleurs(self.racine, "B"), {f"{P}B-000{n}" for n in (1, 2, 3)})
        code, sortie = self.socle("new", "need", "Tripler")
        self.assertEqual(code, 0, sortie)
        self.assertIn(f"{P}B-0004\tmemory/private/backlog/{P}B-0004-tripler.md", sortie)

    def test_le_meme_numero_prive_pris_de_deux_cotes(self):
        self.une_autre_session_fusionne()
        self.besoin(4, "Quintupler", f"Après {P}B-0003, et {P}B-0001.")
        self.livrer()
        self.assertEqual(self.juges(), [])
        self.besoin(3, "Tripler")
        self.livrer()
        constats = self.juges()
        self.assertEqual(len(constats), 3, constats)
        for c in constats[:2]:
            self.assertIn(f"`{P}B-0003` est pris aussi sur la branche par défaut", c)
            self.assertIn("pour « Quadrupler »", c)
        self.assertNotIn("Quadrupler", constats[2])  # le journal de la CI est public
        code, sortie = self.socle("renumber", f"{P}B-0003")
        self.assertEqual(code, 0, sortie)
        self.assertIn(f"{P}B-0003 → {P}B-0005", sortie)
        self.assertIn(f"# {P}B-0005 — Tripler", self.lire(f"memory/private/backlog/{P}B-0005-tripler.md"))
        self.assertIn(f"Après {P}B-0005, et {P}B-0001.", self.lire(f"memory/private/backlog/{P}B-0004-quintupler.md"))
        self.assertFalse((self.prive / f"backlog/{P}B-0003-tripler.md").exists())
        self.livrer()
        # Hors de l'index, que ces entrées d'essai citent d'avance.
        self.assertEqual([c for c in self.constats() if "`backlog@" not in c], [])
        self.assertEqual(self.juges(), [])

    def test_la_branche_par_defaut_recue_les_deux_memoires_se_fusionnent(self):
        """La procédure du skill `socle-private-memory`, et ce qui refuse d'en
        sauter le milieu."""
        self.une_autre_session_fusionne()
        self.besoin(4, "Quintupler")
        self.livrer()
        self.base = git(self.racine, "rev-parse", "origin/main").strip()
        with self.assertRaises(subprocess.CalledProcessError):
            git(self.racine, "merge", "-q", "origin/main")
        self.assertEqual(git(self.racine, "diff", "--name-only", "--diff-filter=U").split(), [".socle/private.lock"])
        # Le verrou de la branche gardé seul : l'autre session y perdrait son besoin.
        self.assertEqual(self.socle("private", "lock")[0], 0)
        self.commit("La fusion, un seul verrou gardé")
        self.assertIn(f"entrée `{P}B-0003` disparue du backlog", " ".join(self.constats()))
        git(self.prive, "fetch", "-q", "origin")
        git(self.prive, "merge", "-q", "--no-edit", prive.lire_verrou(self.racine, "origin/main"))
        self.assertEqual(self.socle("private", "lock")[0], 0)
        self.commit("Les deux mémoires")
        self.assertEqual([c for c in self.constats(etage="ci", tete="HEAD") if "backlog@" not in c
                          and not c.startswith("memoire.lectures")], [])
        self.assertEqual({f"{P}B-0003", f"{P}B-0004"} - set(memoire.Memoire.charger(self.racine).definitions()), set())

    def test_un_numero_d_avant_la_branche_ou_une_demande_repondue_ne_se_renumerote_pas(self):
        for ident, dit in ((f"{P}B-0001", "existait avant la branche"), (f"{P}D-0003", "a reçu sa réponse")):
            if ident.endswith("3"):
                self.repondre(f"{P}D-0004", "Vite", "Vite ?", "Oui", dossier="memory/private/requests")
                ident = f"{P}D-0004"
            with self.subTest(ident):
                code, sortie = self.socle("renumber", ident)
                self.assertNotEqual(code, 0)
                self.assertIn(dit, sortie)

    def test_sans_la_memoire_privee_d_un_cote_rien_n_est_dit_pris(self):
        self.une_autre_session_fusionne()
        self.besoin(3, "Tripler")
        self.livrer()
        projet = config.Projet.charger(self.racine)
        ici = memoire.Memoire.charger(self.racine)
        bases = identifiants.bases_a_comparer(self.racine, self.base)
        trouvees, comparee = identifiants.collisions_du_projet(projet, None, ici, bases)
        self.assertEqual(([i for i, _, _ in trouvees], comparee), ([f"{P}B-0003"], True))
        vraie = prive.memoire_privee_a
        ailleurs = git(self.racine, "rev-parse", "origin/main").strip()
        with unittest.mock.patch.object(prive, "memoire_privee_a",
                                        lambda p, rev: None if rev == ailleurs else vraie(p, rev)):
            self.assertEqual(identifiants.collisions_du_projet(projet, None, ici, bases), ([], False))
            self.assertEqual(self.juges(), [])


class TestRienEnPublic(ToutPrive):
    def tous(self, **options) -> list[str]:
        """Les erreurs de tous les contrôles, et non de ceux de la mémoire."""
        ctx = contexte.Contexte(config.Projet.charger(self.racine), **{"etage": "agent", "base": self.base, **options})
        return [f"{c.controle} {c.chemin} {c.message}" for c in contexte.executer(ctx).erreurs()]

    def coder(self):
        with (self.racine / "calc.py").open("a") as f:
            f.write("\nFACTEUR = 2\n")

    def noter(self):
        journal = self.prive / "journal/2026-12.md"
        journal.write_text(journal.read_text() + f"\n## {P}J-2026-12-24-A — Le facteur a un nom\n\nFait.\n")

    def test_un_tour_de_travail_passe(self):
        # Les deux fichiers qui disent où est la mémoire ne sont pas dus.
        for nom in ("active.md", "canonical.md"):
            (self.racine / "memory" / nom).unlink()
        self.fusionner(self.commit("Rien de la mémoire en public"))
        self.assertEqual([c for c in outils.fichiers_courants(self.racine) if memoire.est_memoire(c)
                          and not c.endswith("/.gitkeep")], [])
        self.coder()
        self.assertIn("aucun de `memory/`", " ".join(self.tous()))
        self.assertIn("la fin de tour le refusera", self.socle("state", "--short")[1])
        self.noter()
        # Pas encore commitée, la mémoire a déjà changé.
        self.assertEqual([c for c in self.tous() if not c.startswith("prive.verrou")], [])
        self.assertNotIn("la fin de tour le refusera", self.socle("state", "--short")[1])
        tete = self.livrer()
        for options in ({}, {"etage": "git"}, {"etage": "ci", "tete": tete}):
            with self.subTest(options):
                self.assertEqual(self.tous(**options), [])

    def test_la_memoire_privee_a_t_elle_change(self):
        projet = config.Projet.charger(self.racine)
        self.assertTrue(prive.tout_prive(projet))
        self.assertIs(prive.privee_changee(projet, self.base), False)
        self.noter()
        self.assertIs(prive.privee_changee(projet, self.base), True)
        self.commit("Une note", self.prive)
        self.assertIs(prive.privee_changee(projet, self.base), True)
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        self.assertIsNone(prive.privee_changee(projet, self.base))

    def test_sans_le_depot_prive_la_fin_de_tour_le_dit_et_ne_refuse_pas(self):
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        shutil.rmtree(self.prive)
        self.coder()
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.base)
        r = contexte.executer(ctx, ["memoire.retard", "memoire.format"])
        self.assertEqual(r.erreurs(), [])
        self.assertIn("rien ne dit si elle a changé avec le code", " ".join(c.message for c in r.constats))

    def test_les_deux_fichiers_requis_le_sont_en_prive(self):
        (self.prive / "active.md").unlink()
        self.livrer()
        for options in ({}, {"etage": "git"}):
            with self.subTest(options):
                self.assertIn("memoire.format memory/private/active.md:None fichier de mémoire requis absent",
                              self.constats(**options))

    def test_le_chantier_actif_prive_perime_se_dit(self):
        projet = config.Projet.charger(self.racine)
        self.assertTrue((self.racine / "memory/active.md").is_file())
        self.assertEqual(prive.chantier_actif(projet), (self.prive, "active.md"))
        self.assertIsNotNone(controles_memoire.derniere_date(self.prive, "active.md"))
        self.assertIsNone(controles_memoire.derniere_date(self.prive, "absent.md"))
        self.assertEqual(humain.prochaines_etapes(projet), "Rien pour l'instant.")
        with unittest.mock.patch.object(controles_memoire.time, "time", lambda: 4e9):
            ctx = contexte.Contexte(projet, etage="agent", base=self.base)
            dit = [(c.message, c.chemin) for c in contexte.executer(ctx, ["memoire.peremption"]).constats]
        self.assertEqual(len(dit), 1, dit)
        self.assertIn("chantier actif inchangé depuis", dit[0][0])
        self.assertEqual(dit[0][1], "memory/private/active.md")
        (self.prive / "active.md").unlink()
        self.assertIsNone(prive.chantier_actif(projet))
        with unittest.mock.patch.object(prive, "tout_prive", lambda projet: False):
            self.assertEqual(prive.chantier_actif(projet), (self.racine, "memory/active.md"))

    def test_une_mise_a_jour_du_socle_ne_repose_rien_en_public(self):
        code, sortie = self.socle("install", "--target", str(self.racine))
        self.assertEqual(code, 0, sortie)
        self.assertEqual(git(self.racine, "status", "--porcelain", "--", "memory"), "")


class TestMiseEnPlace(unittest.TestCase):
    """L'agent met en place la mémoire privée, sauf la clé (D-0360)."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-mise-en-place-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        self.racine.mkdir()
        depots_modeles.initialiser(self.racine)
        (self.racine / "calc.py").write_text("x = 1\n")
        self.nu = self.dossier / "memoire.git"
        git(self.dossier, "init", "-q", "--bare", "-b", "main", str(self.nu))
        self.prive = self.racine / "memory/private"
        self.enterContext(unittest.mock.patch.dict(os.environ, {
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}))

    socle = test_conversion.Projet.socle

    def installer(self, *args) -> str:
        code, sortie = self.socle("install", "--target", str(self.racine), "--adapter", "python", "--owner", "@essai", *args)
        self.assertIn(code, (0, 1), sortie)
        return sortie

    def mettre_en_place(self) -> str:
        code, sortie = self.socle("private", "setup", "--repo", str(self.nu))
        self.assertEqual(code, 0, sortie)
        return sortie

    def test_un_projet_neuf_tout_prive(self):
        self.installer("--private", "compagnon", "--private-layers", "all")
        self.assertTrue(prive.tout_prive(config.Projet.charger(self.racine)))
        self.assertFalse((self.racine / "memory").exists())
        commande = f"python3 .socle/socle private setup --repo {self.nu}"
        self.assertIsNone(hooks.refus_bash(config.Projet.charger(self.racine), commande))
        sortie = self.mettre_en_place()
        for attendu in ("dépôt privé poussé", 'ssh-keygen -t ed25519 -N "" -C "socle CI projet" -f socle-ci',
                        "(le contenu de socle-ci.pub)", "SOCLE_PRIVE_CLE   = le contenu de socle-ci",
                        "rm socle-ci socle-ci.pub", f"SOCLE_PRIVE_DEPOT = {self.nu}"):
            self.assertIn(attendu, sortie)
        self.assertNotIn("private convert", sortie)
        self.assertEqual(list(self.dossier.rglob("*socle-ci*")) + list(self.racine.rglob("prive-deploiement*")), [])
        self.assertEqual(git(self.nu, "ls-tree", "--name-only", "main").split(), ["README.md", "active.md", "canonical.md"])
        self.assertTrue((self.prive / "active.md").read_text().startswith("<!-- socle: couche=actif zone=privee -->\n# "))
        sha = git(self.nu, "rev-parse", "main").strip()
        self.assertEqual(prive.lire_verrou(self.racine), sha)
        # Le premier travail : une entrée, privée d'elle-même, et tout passe.
        code, dit = self.socle("new", "journal", "Le premier jour")
        self.assertEqual(code, 0, dit)
        self.assertIn(f"{P}J-", dit)
        journal = next((self.prive / "journal").glob("*.md"))
        journal.write_text(journal.read_text().replace("<ce qui s'est passé, avec ses références>", "Posé."))
        git(self.prive, "add", "-A")
        git(self.prive, "commit", "-qm", "Le premier jour")
        self.assertEqual(self.socle("private", "lock")[0], 0)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "Le socle", "--no-verify")
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", tete="HEAD")
        self.assertEqual([(c.controle, c.message) for c in contexte.executer(ctx).erreurs()], [])
        # Relancée, elle ne refait rien.
        self.assertIn("dépôt privé déjà cloné", self.mettre_en_place())
        self.assertEqual(git(self.prive, "rev-list", "--count", "HEAD").strip(), "2")

    def test_un_projet_installe_qui_a_deja_une_memoire(self):
        self.installer()
        self.assertTrue((self.racine / "memory/active.md").is_file())
        sortie = self.installer("--private", "compagnon", "--private-layers", "all")
        self.assertIn("mémoire privée ajoutée à la politique (compagnon) : un changement protégé, à approuver", sortie)
        sortie = self.mettre_en_place()
        self.assertIn("python3 .socle/socle private convert", sortie)
        self.assertEqual(git(self.nu, "ls-tree", "--name-only", "main").split(), ["README.md"])

    def test_quelques_couches_nommees(self):
        self.installer("--private", "compagnon", "--private-layers", "journal,décisions")
        self.assertEqual(prive.couches_privees(config.Projet.charger(self.racine)), {"journal", "decisions"})
        self.mettre_en_place()
        self.assertEqual(git(self.nu, "ls-tree", "--name-only", "main").split(), ["README.md"])

    def test_les_couches_se_lisent(self):
        self.assertEqual(prive.lire_couches("all"), list(prive.COUCHES_PRIVABLES))
        self.assertEqual(prive.lire_couches("journal, backlog"), ["backlog", "journal"])
        for choix in ("secrets", "journal,secrets", ","):
            with self.subTest(choix), self.assertRaisesRegex(ValueError, "attendu `all`"):
                prive.lire_couches(choix)

    def test_un_choix_impossible_n_ecrit_rien(self):
        for args, dit in ((("--private", "compagnon", "--private-layers", "secrets"), "attendu `all`"),
                          (("--private-layers", "all"), "sans `--private`")):
            with self.subTest(args):
                code, sortie = self.socle("install", "--target", str(self.racine), *args)
                self.assertEqual(code, 2)
                self.assertIn(dit, sortie)
                self.assertFalse((self.racine / ".socle").exists())

    def test_ce_qu_elle_refuse(self):
        self.installer()
        self.assertEqual(self.socle("private", "setup")[0], 1)
        code, sortie = self.socle("private", "setup", "--repo", str(self.nu))
        self.assertEqual(code, 1)
        self.assertIn("ne choisit pas le mode compagnon", sortie)
        self.installer("--private", "compagnon")
        self.mettre_en_place()
        # Un conteneur neuf : le dépôt privé se retrouve, il ne se refait pas.
        verrou = prive.lire_verrou(self.racine)
        shutil.rmtree(self.prive)
        code, sortie = prive_installation.installer_sans_la_cle(config.Projet.charger(self.racine), str(self.nu))
        self.assertEqual(code, 1)
        self.assertIn("private recover", sortie[0])
        self.assertEqual(prive.lire_verrou(self.racine), verrou)
        self.assertEqual(prive_installation.mettre_en_place(config.Projet.charger(self.racine), str(self.nu))[0], 0)


if __name__ == "__main__":
    unittest.main()
