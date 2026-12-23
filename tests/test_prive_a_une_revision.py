"""B-0512 (ADR-0169) : à une révision du dépôt public, la zone privée est
celle du commit que son verrou désigne. Une validation privée y couvre ce que
couvrirait la même en public, ni plus ni moins ; une citation privée s'y juge
contre sa propre base ; l'index compte les entrées privées."""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import (checks_memory as controles_memoire, cli, config, context as contexte, hooks, memory as memoire,
                   private as prive, readings as lectures, requests as demandes, utils as outils)
from socle.report import INDISPONIBLE, Rapport
from tests.test_attendus import TEST, git
from tests.test_consignes import FILTRE_ESSAI
from tests.test_reponse_avant_le_lot import (CONTROLES, DEMANDE, TACHE, TEST_DOUBLE, WORKFLOW,
                                             TestReponseAvantLeLot as ReponseAvantLeLot)

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite


class ReponsePrivee(ReponseAvantLeLot):
    """Les gestes de `ReponseAvantLeLot`, la demande, sa réponse et sa tâche
    dans la zone privée."""

    mode = ""

    def setUp(self):
        super().setUp()
        self.prive = self.racine / "memory/private"
        self.prive.mkdir()
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text() + f'\n[private]\nmode = "{self.mode}"\nreview = "aucune"\nrequests = true\n')
        (self.prive / "canonical.md").write_text("<!-- socle: couche=canonique zone=privee -->\n# Mémoire privée\n")
        self.poser_la_zone()
        git(self.racine, "checkout", "-q", "main")
        self.commit("La mémoire privée")
        git(self.racine, "push", "-q", "--no-verify", "origin", "main")
        git(self.racine, "checkout", "-qB", "travail")

    def poser_la_zone(self):
        raise NotImplementedError

    def demander(self, objet: str, ident: str = "D-0001"):
        (self.prive / "requests").mkdir(exist_ok=True)
        (self.prive / f"requests/{P}{ident}-facteur.md").write_text(
            DEMANDE.format(objet=objet).replace("D-0001", P + ident).replace("zone=publique", "zone=privee"))
        self.commit("La demande")
        self.pousser()

    def repondre(self, ident: str = "D-0001"):
        super().repondre(P + ident)

    def tache(self, statut: str = "ouvert"):
        (self.prive / "backlog").mkdir(exist_ok=True)
        (self.prive / f"backlog/{P}T-0001-changer.md").write_text(
            TACHE.format(statut=statut, cite=f"{P}D-0001").replace("# T-0001", f"# {P}T-0001")
            .replace("zone=publique", "zone=privee"))

    def juger(self, *args, **options):
        """Comme en public ; en CI, dont le journal est public, le constat ne
        nomme pas l'entrée privée."""
        erreurs, avertis = super().juger(*args, **options)
        for m in erreurs + avertis:
            if options.get("etage", "ci") == "ci":
                self.assertNotIn(f"{P}D-0001", m)
        return tuple([m.replace("(entrée privée)", "D-0001").replace(f"{P}D-0001", "D-0001") for m in liste]
                     for liste in (erreurs, avertis))

    # Ce qui ne parle pas d'une demande privée, ou la nomme par son chemin
    # public : jugé en public seulement.
    test_le_point_de_depart_distingue_les_validations_de_la_branche_et_les_fusionnees = None
    test_le_parent_de_l_ajout_suit_un_renommage = None
    test_une_cle_intacte_se_compare_par_sa_valeur_citable = None
    test_dans_un_clone_partiel_une_demande_sans_historique_ne_compte_pas = None


class TestReponsePriveeCompagnon(ReponsePrivee):
    mode = "compagnon"

    def poser_la_zone(self):
        self.origine_privee = self.racine.parent / (self.racine.name + "-prive.git")
        self.addCleanup(shutil.rmtree, self.origine_privee, ignore_errors=True)
        git(self.racine.parent, "init", "-q", "--bare", "-b", "main", str(self.origine_privee))
        (self.racine / ".gitignore").write_text("memory/private/\n")
        git(self.prive, "init", "-q", "-b", "main")
        # L'adresse que l'humain lit ; les push vont au dépôt local.
        git(self.prive, "remote", "add", "origin", "https://github.com/x/prive.git")
        git(self.prive, "config", "remote.origin.pushurl", str(self.origine_privee))

    def commit(self, message) -> str:
        if hasattr(self, "prive") and git(self.prive, "status", "--porcelain").strip():
            git(self.prive, "add", "-A")
            git(self.prive, "commit", "-qm", message)
            git(self.prive, "push", "-q", "-u", "origin", "HEAD")
            prive.ecrire_verrou(self.racine, prive.commit_compagnon(self.racine))
        return super().commit(message)

    def test_une_vieille_validation_privee_n_est_pas_ajoutee_par_la_plage(self):
        """Le trou que rapporte Alarme : lue sans sa base, une validation
        privée déjà fusionnée comptait parmi celles que la plage ajoute."""
        self.demander(TEST_DOUBLE)
        self.repondre()
        self.commit("La réponse de Théo")
        self.pousser()
        self.fusionner("suite")
        base = self.sha("origin/main")
        self.assertEqual([d.id for d in demandes.toutes(self.racine, base)], [f"{P}D-0001"])
        self.assertTrue(demandes.toutes(self.racine, base)[0].validee)
        for tete in (None, "HEAD"):
            self.assertEqual(demandes.validations_ajoutees(self.racine, base, tete), [])
        # Celle que la branche ajoute compte, elle.
        self.demander("Valider que `docs/double.cas.json` attende 6 pour 2.", "D-0002")
        self.repondre("D-0002")
        self.commit("La réponse de Théo à la seconde")
        for tete in (None, "HEAD"):
            self.assertEqual([d.id for d in demandes.validations_ajoutees(self.racine, base, tete)], [f"{P}D-0002"])

    def test_sans_la_zone_privee_de_la_base_aucune_validation_privee_ne_compte(self):
        """Le commit que désigne le verrou de la base manque au clone : rien
        ne dit si la validation est nouvelle ; le refus le dit, sans la
        nommer."""
        self.demander(TEST_DOUBLE)
        base = self.sha("HEAD")
        self.repondre()
        self.changer_le_test(6)
        self.commit("La réponse et son test")
        self.pousser()
        self.assertEqual(self.juger(base)[0], [])
        shutil.rmtree(self.prive)
        git(self.racine, "clone", "-q", "--depth", "1", f"file://{self.origine_privee}", str(self.prive))
        projet = config.Projet.charger(self.racine)
        self.assertIsNone(prive.zone_a(projet, base))
        self.assertEqual([d.id for d in demandes.toutes(self.racine, "HEAD")], [f"{P}D-0001"])
        self.assertEqual(demandes.validations_ajoutees(self.racine, base, "HEAD"), [])
        ctx = contexte.Contexte(projet, etage="ci", base=base, tete="HEAD")
        self.assertFalse(ctx.base_privee_lue)
        self.assertEqual([d.id for d in ctx.validations_non_jugees], [f"{P}D-0001"])
        erreurs, _ = self.juger(base)
        self.assertEqual(len(erreurs), 1, erreurs)
        self.assertIn("une validation privée, dont rien ne dit si elle est nouvelle", erreurs[0])

    def test_le_hook_avant_push_accepte_un_fichier_protege_valide_en_prive(self):
        """Une mise à jour du socle validée en privé ne partait pas : le hook
        juge un commit, et n'y voyait aucune validation privée."""
        p = self.racine / WORKFLOW
        nouveau = p.read_text() + "\n# changé\n"
        self.demander(f"Valider le workflow mis à jour :\n\n- `{WORKFLOW}` — `sha256:{outils.sha256(nouveau)[:16]}`")
        distant = self.sha("HEAD")
        p.write_text(nouveau)
        self.commit("Le workflow, sans la réponse")
        self.assertIn("protege.fichiers", self.pousser_par_le_hook(distant)[1])
        self.repondre()
        self.commit("La réponse de Théo")
        code, sortie = self.pousser_par_le_hook(distant)
        self.assertEqual(code, 0, sortie)

    def pousser_par_le_hook(self, distant: str) -> tuple[int, str]:
        """Le hook avant push sur la branche de travail ; seuls comptent ici
        les contrôles qui lisent une validation."""
        projet, flux = config.Projet.charger(self.racine), io.StringIO()
        contexte.charger_controles()
        gardes = {c: v for c, v in contexte.REGISTRE.items() if c in CONTROLES}
        with unittest.mock.patch.dict(contexte.REGISTRE, gardes, clear=True), \
                unittest.mock.patch("socle.verification.etapes_rapides"), \
                unittest.mock.patch("sys.stdin", io.StringIO(
                    f"refs/heads/travail {self.sha('HEAD')} refs/heads/travail {distant}\n")), \
                contextlib.redirect_stderr(flux):
            return hooks.git_pre_push(projet), flux.getvalue()

    def test_une_reponse_privee_changee_est_refusee(self):
        """Elle est définitive, comme une réponse publique."""
        self.demander(TEST_DOUBLE)
        self.repondre()
        base = self.commit("La réponse de Théo")
        reponse = next(self.prive.glob("requests/*.answer.toml"))
        texte = reponse.read_text()

        def refus(tete):
            ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=base, tete=tete)
            r = Rapport()
            controles_memoire.ajout_seul(ctx, r)
            return [(c.message, c.chemin) for c in r.erreurs()]

        self.assertEqual(refus(None), [])
        reponse.write_text(texte.replace("Théo", "Quelqu'un"))
        attendu = [("réponse humaine modifiée ou supprimée : elle est définitive",
                    str(reponse.relative_to(self.racine)))]
        self.assertEqual(refus(None), attendu)
        self.commit("La réponse changée")
        self.assertEqual(refus("HEAD"), attendu)
        reponse.unlink()
        self.assertEqual(refus(None), attendu)

    def test_le_depot_public_d_avant_un_fichier_prive(self):
        """`parent_de_l_ajout` : un fichier privé arrive avec le premier
        commit public dont le verrou le porte ; un fichier public, comme
        git le dit."""
        avant = self.sha("HEAD")
        self.demander(TEST_DOUBLE)
        self.repondre()
        self.commit("La réponse de Théo")
        projet = config.Projet.charger(self.racine)
        demande = demandes.toutes(self.racine)[0].chemin
        self.assertEqual(prive.parent_de_l_ajout(projet, "HEAD", demande), avant)
        self.assertIsNone(prive.parent_de_l_ajout(projet, "HEAD", "memory/private/requests/absente.md"))
        self.assertIsNone(prive.parent_de_l_ajout(projet, avant, demande))
        self.assertEqual(prive.parent_de_l_ajout(projet, "HEAD", "calc.py"),
                         outils.parent_de_l_ajout(self.racine, "HEAD", "calc.py"))


class TestReponsePriveeChiffree(ReponsePrivee):
    mode = "chiffre"

    def test_sans_la_cle_une_reponse_privee_n_est_pas_dite_modifiee(self):
        """Revue de L-0114 : chiffrée à la base, elle ne se lisait pas à la
        tête, et la CI d'un fork la disait supprimée."""
        self.demander(TEST_DOUBLE)
        self.repondre()
        base = self.commit("La réponse de Théo")
        clone = self.racine.parent / (self.racine.name + "-sans-cle")
        self.addCleanup(shutil.rmtree, clone, ignore_errors=True)
        git(self.racine.parent, "clone", "-q", str(self.racine), str(clone))
        self.assertTrue(list(clone.glob("memory/private/requests/*.answer.toml")))
        (clone / "notes.txt").write_text("une phrase\n")
        r = Rapport()
        controles_memoire.ajout_seul(contexte.Contexte(config.Projet.charger(clone), etage="ci", base=base), r)
        self.assertEqual(r.erreurs(), [])
        self.assertEqual([c.gravite for c in r.constats], [INDISPONIBLE])

    def poser_la_zone(self):
        filtre = Path(tempfile.mkdtemp(prefix="socle-filtre-")) / "filtre.py"
        self.addCleanup(shutil.rmtree, filtre.parent, ignore_errors=True)
        filtre.write_text(FILTRE_ESSAI)
        for sens in ("clean", "smudge"):
            git(self.racine, "config", f"filter.essai.{sens}", f"{sys.executable} {filtre} {sens}")
        (self.racine / ".gitattributes").write_text("memory/private/** filter=essai\n")


ENTETES = {"backlog": "<!-- socle: couche=backlog zone=privee -->\n",
           "journal": "<!-- socle: couche=journal zone=privee -->\n# Journal privé\n"}


class Lectures(unittest.TestCase):
    """Un projet dont toute la mémoire est privée : son backlog et son
    journal."""

    mode = "compagnon"

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-lectures-privees-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "public"
        self.prive = self.racine / "memory/private"
        (self.prive / "backlog").mkdir(parents=True)
        (self.prive / "journal").mkdir()
        (self.racine / ".socle").mkdir()
        (self.racine / ".socle/policy.toml").write_text(f'[private]\nmode = "{self.mode}"\n')
        git(self.racine, "init", "-q", "-b", "main")
        if self.mode == "compagnon":
            (self.racine / ".gitignore").write_text("memory/private/\n")
            git(self.prive, "init", "-q", "-b", "main")
        else:
            (self.dossier / "filtre.py").write_text(FILTRE_ESSAI)
            for sens in ("clean", "smudge"):
                git(self.racine, "config", f"filter.essai.{sens}",
                    f"{sys.executable} {self.dossier / 'filtre.py'} {sens}")
            (self.racine / ".gitattributes").write_text("memory/private/** filter=essai\n")
        self.journal = self.prive / "journal/2026-12.md"
        self.journal.write_text(ENTETES["journal"])
        self.sujet(1, "Un sujet")
        self.main = self.commit("base")
        git(self.racine, "checkout", "-qb", "travail")

    def commit(self, message) -> str:
        if self.mode == "compagnon" and git(self.prive, "status", "--porcelain").strip():
            git(self.prive, "add", "-A")
            git(self.prive, "commit", "-qm", message)
            prive.ecrire_verrou(self.racine, prive.commit_compagnon(self.racine))
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-q", "--allow-empty", "-m", message)
        return git(self.racine, "rev-parse", "HEAD").strip()

    def sujet(self, num: int, titre: str, corps: str = "Pour l'essai.", lu: str = ""):
        (self.prive / f"backlog/{P}B-{num:04d}-sujet.md").write_text(
            f"{ENTETES['backlog']}# {P}B-{num:04d} — {titre}\n\n> statut : ouvert · origine : "
            f"{P}J-2026-12-22-A{lu}\n\n{corps}\n")

    def noter(self, lettre: str, texte: str):
        self.journal.write_text(self.journal.read_text() + f"\n## {P}J-2026-12-22-{lettre} — Une entrée\n\n{texte}\n")

    def citation(self, num: int = 1) -> str:
        e = memoire.Memoire.charger(self.racine).entree(f"{P}B-{num:04d}")
        return f"{e.id}@{memoire.empreinte_entree(e)}"

    def rapport(self, base: str) -> Rapport:
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=base)
        r = Rapport()
        controles_memoire.lectures(ctx, r)
        return r

    def refus(self, base: str) -> list[str]:
        return [c.message for c in self.rapport(base).erreurs()]


class TestCitationsPrivees(Lectures):
    def test_une_citation_deja_a_la_base_n_est_pas_rejugee_quand_l_entree_change(self):
        """Le cas d'Alarme : 273 refus à chaque CI, dans un journal en ajout
        seul que rien ne pouvait corriger."""
        self.noter("A", f"Fait selon {self.citation()}.")
        base = self.commit("jour 1")
        self.sujet(1, "Un sujet", "Pour l'essai, une phrase de plus.")
        self.assertEqual(self.refus(base), [])
        self.commit("jour 2")
        self.assertEqual(self.refus(base), [])

    def test_une_citation_de_la_plage_vaut_pour_la_version_de_son_commit(self):
        """Les deux jours sur la même branche, pas encore fusionnée."""
        cite = self.citation()
        self.noter("A", f"Fait selon {cite}.")
        jour1 = self.commit("jour 1")
        self.sujet(1, "Un sujet", "Pour l'essai, une phrase de plus.")
        self.assertEqual(self.refus(self.main), [])
        self.commit("jour 2")
        self.assertEqual(self.refus(self.main), [])
        mem = memoire.Memoire.charger(self.racine)
        commits = git(self.racine, "rev-list", "--reverse", f"{self.main}..HEAD").split()
        plage = lectures.Plage(self.racine, None, mem, commits)
        chemin = str(self.journal.relative_to(self.racine))
        soi = mem.entree(f"{P}J-2026-12-22-A")
        self.assertEqual(commits[plage.parution(chemin, cite, soi)], jour1)
        self.assertIsNone(plage.parution(chemin, f"{P}B-0001@0badc0de", soi))
        self.assertEqual(plage.parution_privee(chemin, cite, soi), (0, True))
        self.assertTrue(plage.privee_lue)

    def test_une_citation_neuve_et_fausse_est_refusee(self):
        self.noter("A", f"Fait selon {self.citation()}.")
        base = self.commit("jour 1")
        self.sujet(1, "Un sujet", "Pour l'essai, une phrase de plus.")
        self.noter("B", f"Fait selon {P}B-0001@0badc0de.")
        refus = self.refus(base)
        self.assertEqual(len(refus), 1, refus)
        self.assertIn(f"`{P}B-0001@0badc0de` ne correspond pas à la version actuelle", refus[0])

    def test_une_entree_privee_d_avant_la_base_n_est_pas_nouvelle(self):
        """Un besoin privé sans `lu : backlog@…`, ni sa section, déjà
        fusionné, ne se rejuge pas ; un nouveau, si."""
        base = self.commit("rien")
        self.assertEqual(self.refus(base), [])
        self.sujet(2, "Un autre")
        self.assertEqual(len(self.refus(base)), 1)
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=base)
        r = Rapport()
        controles_memoire.formes(ctx, r)
        self.assertEqual([c.message.split(" ")[0] for c in r.erreurs()], [f"`{P}B-0002`"])

    def test_le_hook_de_l_agent_juge_de_meme(self):
        projet = config.Projet.charger(self.racine)
        cite = self.citation()
        self.noter("A", f"Fait selon {cite}.")
        self.commit("jour 1")
        self.sujet(1, "Un sujet", "Pour l'essai, une phrase de plus.")
        rel, avant = str(self.journal.relative_to(self.racine)), self.journal.read_text()
        suite = f"\n## {P}J-2026-12-22-B — Une entrée\n\nFait selon {{}}.\n"
        self.assertEqual(hooks.references_inventees(projet, rel, avant, avant + suite.format(self.citation())), [])
        fautes = hooks.references_inventees(projet, rel, avant, avant + suite.format(f"{P}B-0001@0badc0de"))
        self.assertEqual(len(fautes), 1, fautes)

    def test_un_index_prive_a_son_empreinte_et_change_avec_lui(self):
        """`show --index backlog` donnait l'empreinte du texte vide, toujours
        la même, donc toujours valable."""
        vide = outils.sha256("")[:8]

        def index() -> str:
            flux = io.StringIO()
            with contextlib.redirect_stdout(flux):
                cli.main(["--root", str(self.racine), "show", "--index", "backlog"])
            return flux.getvalue().split("backlog@", 1)[1][:8]

        un = index()
        self.assertNotEqual(un, vide)
        self.sujet(2, "Un autre", "Pour l'essai.\n\n## Satisfait quand\n\n- [ ] il l'est", f" · lu : backlog@{un}")
        self.assertEqual(self.refus(self.main), [])
        self.commit("un second sujet")
        self.assertEqual(self.refus(self.main), [])
        deux = index()
        self.assertNotIn(deux, (un, vide))
        # Une version relue en route, d'un commit de la plage, vaut encore.
        self.sujet(3, "Un troisième", "Pour l'essai.\n\n## Satisfait quand\n\n- [ ] il l'est", f" · lu : backlog@{deux}")
        self.commit("un troisième sujet")
        self.sujet(1, "Un sujet, son titre changé")
        self.assertEqual(self.refus(self.main), [])
        self.sujet(4, "Un quatrième", "Pour l'essai.\n\n## Satisfait quand\n\n- [ ] il l'est", f" · lu : backlog@{vide}")
        refus = self.refus(self.main)
        self.assertEqual(len(refus), 1, refus)
        self.assertIn(f"`backlog@{vide}` ne correspond à aucune version récente", refus[0])


    def test_une_entree_publique_cite_l_index_que_voit_une_session_sans_acces(self):
        """Revue de L-0114 : `socle new` y écrit l'empreinte de l'index public
        seul, que la CI, qui a la clé, refusait sans issue."""
        (self.racine / "memory/backlog").mkdir(parents=True)
        public = self.racine / "memory/backlog/T-0001-public.md"
        texte = ("<!-- socle: couche=backlog zone=publique -->\n# T-0001 — Une tâche publique\n\n> statut : ouvert · "
                 "origine : commit:{main} · besoin : B-0001 · lu : backlog@{lu}\n\n## Fait quand\n\n- [ ] oui\n")
        vide = outils.sha256("")[:8]
        public.write_text(texte.format(main=self.main, lu=vide))
        self.assertEqual(self.refus(self.main), [])
        self.commit("une tâche publique")
        self.assertEqual(self.refus(self.main), [])
        public.write_text(texte.format(main=self.main, lu="0badc0de"))
        self.assertEqual(len(self.refus(self.main)), 1)


class TestCitationsPriveesChiffrees(TestCitationsPrivees):
    mode = "chiffre"


class TestBasePriveeIllisible(Lectures):
    """Le verrou de la base désigne un commit que ce clone n'a pas."""

    def illisible(self) -> str:
        self.noter("A", f"Fait selon {self.citation()}.")
        self.commit("jour 1")
        (self.racine / prive.fichier_verrou(self.racine)).write_text(f'commit = "{"0" * 39}1"\n')
        git(self.racine, "commit", "-qam", "un verrou perdu")
        return git(self.racine, "rev-parse", "HEAD").strip()

    def test_elle_se_dit_indisponible_sans_rien_refuser(self):
        base = self.illisible()
        projet = config.Projet.charger(self.racine)
        self.assertIsNone(prive.zone_a(projet, base))
        self.assertIsNone(prive.memoire_privee_a(projet, base))
        mem, lue = prive.memoire_entiere(projet, base)
        self.assertEqual((list(mem.fichiers), lue), ([], False))
        self.sujet(1, "Un sujet", "Pour l'essai, une phrase de plus.")
        self.noter("B", f"Fait selon {P}B-0001@0badc0de, lu : backlog@0badc0de.")
        r = self.rapport(base)
        self.assertEqual(r.erreurs(), [])
        indisponibles = [c.message for c in r.constats if c.gravite == INDISPONIBLE]
        self.assertEqual(len(indisponibles), 1, indisponibles)
        self.assertIn("3 citation(s) non jugée(s)", indisponibles[0])

    def test_un_verrou_abime_ne_passe_pas_pour_une_zone_neuve(self):
        """Vide, il ferait passer toute validation privée pour ajoutée."""
        projet = config.Projet.charger(self.racine)
        verrou = self.racine / prive.fichier_verrou(self.racine)
        verrou.write_text('commit = ""\n')
        git(self.racine, "commit", "-qam", "un verrou vide")
        self.assertIsNone(prive.zone_a(projet, "HEAD"))
        git(self.racine, "rm", "-qf", str(verrou))
        git(self.racine, "commit", "-qm", "sans verrou")
        self.assertEqual(prive.zone_a(projet, "HEAD"), {})

    def test_la_base_se_lit_avec_sa_zone(self):
        """`memoire_entiere` et `lire_base` : la mémoire d'un commit public,
        privée comprise, comme l'arbre la donne."""
        projet = config.Projet.charger(self.racine)
        self.sujet(1, "Un sujet changé")
        ctx = contexte.Contexte(projet, etage="agent", base=self.main)
        mem, lue = prive.memoire_entiere(projet, self.main)
        self.assertEqual((mem.entree(f"{P}B-0001").titre, lue), ("Un sujet", True))
        self.assertEqual(ctx.memoire_base.entree(f"{P}B-0001").titre, "Un sujet")
        self.assertIn("— Un sujet\n", ctx.lire_base(f"memory/private/backlog/{P}B-0001-sujet.md"))
        self.assertEqual(ctx.lire_base(".gitignore"), "memory/private/\n")


class TestJournalPublic(unittest.TestCase):
    def test_un_identifiant_prive_ne_s_y_ecrit_pas(self):
        self.assertEqual(memoire.sans_identifiant_prive(f"validé par {P}D-0001, comme D-0002 ({P}J-2026-12-22-A)"),
                         "validé par (entrée privée), comme D-0002 ((entrée privée))")


del ReponseAvantLeLot, ReponsePrivee, Lectures  # leurs cas se jouent dans leurs sous-classes


if __name__ == "__main__":
    unittest.main()
