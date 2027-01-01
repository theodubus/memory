import json
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import config, links as liens

DEPOT = "https://github.com/essai/calc"


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestAdresses(unittest.TestCase):
    def test_adresse_du_depot_selon_la_forme_du_distant(self):
        self.assertEqual(liens.depuis_distant("https://github.com/theodubus/memory"), "https://github.com/theodubus/memory")
        self.assertEqual(liens.depuis_distant("https://jeton@github.com/o/r.git"), "https://github.com/o/r")
        self.assertEqual(liens.depuis_distant("git@github.com:o/r.git"), "https://github.com/o/r")
        self.assertEqual(liens.depuis_distant("ssh://git@github.com:22/o/r.git"), "https://github.com/o/r")

    def test_un_relais_local_ne_dit_pas_ou_l_humain_lit(self):
        self.assertIsNone(liens.depuis_distant("http://proxy@127.0.0.1:4242/git/o/r"))
        self.assertIsNone(liens.depuis_distant("/tmp/origine"))
        self.assertIsNone(liens.depuis_distant(""))

    def test_ancre_d_un_titre_comme_github(self):
        self.assertEqual(liens.ancre("B-0014 — Exiger un test, et pour du code qu'on découvre"),
                         "b-0014--exiger-un-test-et-pour-du-code-quon-découvre")
        self.assertEqual(liens.ancre("J-2026-10-10-P — Backlog clos : B-0007, B-0015"),
                         "j-2026-10-10-p--backlog-clos--b-0007-b-0015")
        self.assertEqual(liens.ancre("`socle` « x » — a.b"), "socle--x---ab")

    def test_une_seule_ancre_pour_les_liens_et_leur_controle(self):
        # B-0017 : deux copies divergeaient. L'une gardait les soulignés du
        # gras, que GitHub ne rend pas ; l'autre perdait l'accent décomposé.
        from socle import checks_memory as controles_memoire

        self.assertEqual(liens.ancre("B-0017 — __Deux__ **fonctions**"), "b-0017--deux-fonctions")
        self.assertEqual(liens.ancre("Cafe\u0301 noir"), "cafe\u0301-noir")
        self.assertFalse(hasattr(controles_memoire, "slug"), "la copie du contrôle est retirée")
        # Les ancres d'un fichier, comme le contrôle des liens les voit : un
        # titre répété prend le suffixe de GitHub, un titre en code n'en est pas un.
        self.assertEqual(controles_memoire.ancres("## B-0017 — __Deux__\n\n## B-0017 — __Deux__\n"
                                                  "```\n## pas un titre\n```\n"),
                         {"b-0017--deux", "b-0017--deux-1"})

    def test_ce_qui_ressemble_a_un_chemin(self):
        self.assertEqual(liens.ressemble_a_un_chemin("moteur/socle/liens.py"), "moteur/socle/liens.py")
        self.assertEqual(liens.ressemble_a_un_chemin("tests/test_humain.py:65"), "tests/test_humain.py")
        self.assertEqual(liens.ressemble_a_un_chemin("memoire/"), "memoire/")
        self.assertEqual(liens.ressemble_a_un_chemin("AGENTS.md"), "AGENTS.md")
        for pas_un_chemin in ("origin/main", "outils.git", "socle url D-0005", "outil:CLAUDE.md",
                              "**/*.md", "ADR-0007@ac16270e", "/home/user/x.md", "python3.11"):
            self.assertIsNone(liens.ressemble_a_un_chemin(pas_un_chemin), pas_un_chemin)


class TestLiensDuDepot(unittest.TestCase):
    """Un dépôt et son origine, fabriqués : ce qui est poussé a un lien,
    ce qui ne l'est pas n'en a pas."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-liens-"))
        source = self.dossier / "source"
        (source / "docs").mkdir(parents=True)
        git(source, "init", "-q", "-b", "main")
        (source / "docs/a.md").write_text("# A\n")
        (source / ".socle").mkdir()
        (source / ".socle/policy.toml").write_text(f'[human]\nrepo_url = "{DEPOT}"\n')
        git(source, "add", "-A")
        git(source, "commit", "-qm", "un")
        self.clone = self.dossier / "clone"
        git(self.dossier, "clone", "-q", str(source), str(self.clone))
        git(self.clone, "switch", "-q", "-c", "claude/essai")
        (self.clone / "docs/b.md").write_text("# B\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "deux")
        self.projet = config.Projet.charger(self.clone)
        self.main = git(self.clone, "rev-parse", "origin/main").strip()

    def tearDown(self):
        shutil.rmtree(self.dossier, ignore_errors=True)

    def test_permalien_au_commit_pousse(self):
        url, avertissement = liens.lien(self.projet, "docs/a.md")
        self.assertEqual(url, f"{DEPOT}/blob/{self.main}/docs/a.md")
        self.assertEqual(avertissement, "")

    def test_la_page_de_modification_d_un_fichier_de_la_branche_par_defaut(self):
        """B-0476 (ADR-0150) : `socle url --edit` donne la page où l'humain
        écrit le fichier ; un fichier que la branche par défaut distante n'a
        pas n'en reçoit aucune."""
        self.assertEqual(liens.page_de_modification(self.projet, ".socle/policy.toml"),
                         (f"{DEPOT}/edit/main/.socle/policy.toml", ""))
        url, pourquoi = liens.page_de_modification(self.projet, "docs/b.md")
        self.assertIsNone(url)
        self.assertIn("absent de la branche par défaut distante", pourquoi)

    def test_pour_toi_donne_la_branche_et_le_fichier_avec_leur_lien(self):
        """B-0472, B-0476 (ADR-0150) : Théo cherchait la page des branches et
        le fichier à régler que le récap lui nommait sans lien."""
        def message(pour_toi):
            return f"Voir `docs/a.md`.\n\nPour toi : {pour_toi}\nEnsuite : relire `docs/b.md`."

        nus = message("régler `.socle/policy.toml:2`, puis supprimer la branche distante `claude/vieille`.")
        constats = liens.sans_lien_pour_toi(self.projet, nus, DEPOT)
        self.assertEqual(len(constats), 2, constats)
        self.assertIn(f"`claude/vieille`) : donner {DEPOT}/branches", constats[0])
        self.assertIn("`.socle/policy.toml` nommé dans « Pour toi » sans son lien", constats[1])
        self.assertIn("socle url --edit .socle/policy.toml", constats[1])
        # Le contrôle des liens de la fin de tour les porte.
        self.assertTrue(set(constats) <= set(liens.problemes(self.projet, nus)[0]))
        lies = message(f"régler `.socle/policy.toml` ({DEPOT}/edit/main/.socle/policy.toml), puis supprimer la "
                       f"branche distante `claude/vieille` ({DEPOT}/branches).")
        self.assertEqual(liens.sans_lien_pour_toi(self.projet, lies, DEPOT), [])
        # Un permalien vaut aussi ; hors de « Pour toi », rien n'est exigé.
        self.assertEqual(liens.sans_lien_pour_toi(
            self.projet, message(f"lire `docs/a.md` ({DEPOT}/blob/{self.main}/docs/a.md)."), DEPOT), [])
        self.assertEqual(liens.sans_lien_pour_toi(self.projet, message("rien."), DEPOT), [])

    def test_permalien_a_la_branche_distante_du_meme_nom(self):
        """B-0134 : une branche repartie de `origin/main` le suit ; ses
        fichiers se poussent sous son nom, et le permalien les y trouve."""
        git(self.clone, "checkout", "-q", "-B", "travail", "origin/main")
        self.assertEqual(git(self.clone, "rev-parse", "--abbrev-ref", "@{upstream}").strip(), "origin/main")
        (self.clone / "docs/c.md").write_text("# C\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "trois")
        git(self.clone, "push", "-q", "origin", "travail")
        pousse = git(self.clone, "rev-parse", "origin/travail").strip()
        url, avertissement = liens.lien(config.Projet.charger(self.clone), "docs/c.md")
        self.assertEqual(url, f"{DEPOT}/blob/{pousse}/docs/c.md")
        self.assertEqual(avertissement, "")
        self.assertEqual(liens.commit_pousse(self.clone), pousse)

    def test_une_branche_distante_perimee_du_meme_nom_cede_a_la_plus_recente(self):
        """Repartie de `origin/main` après une fusion, la branche garde sa
        branche distante du même nom, à l'ancien travail, jusqu'au push
        suivant : le permalien vise `origin/main`, plus récent."""
        git(self.clone, "push", "-q", "origin", "claude/essai")
        source = self.dossier / "source"
        (source / "docs/d.md").write_text("# D\n")
        git(source, "add", "-A")
        git(source, "commit", "-qm", "fusion")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "checkout", "-q", "-B", "claude/essai", "origin/main")
        main = git(self.clone, "rev-parse", "origin/main").strip()
        url, avertissement = liens.lien(config.Projet.charger(self.clone), "docs/d.md")
        self.assertEqual(url, f"{DEPOT}/blob/{main}/docs/d.md")
        self.assertEqual(liens.commit_pousse(self.clone), main)

    def test_la_branche_du_meme_nom_se_cherche_sur_son_distant(self):
        """Une branche qui suit un autre distant qu'`origin` se cherche sur
        lui ; une qui suit une branche locale (`.`), sur `origin`."""
        source = self.dossier / "source"
        git(self.clone, "remote", "add", "amont", str(source))
        git(self.clone, "fetch", "-q", "amont")
        git(self.clone, "checkout", "-q", "-B", "ailleurs", "amont/main")
        self.assertEqual(git(self.clone, "config", "--get", "branch.ailleurs.remote").strip(), "amont")
        (self.clone / "docs/e.md").write_text("# E\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "quatre")
        git(self.clone, "push", "-q", "amont", "ailleurs")
        self.assertEqual(liens.commit_pousse(self.clone), git(self.clone, "rev-parse", "amont/ailleurs").strip())
        git(self.clone, "push", "-q", "origin", "ailleurs:locale")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "checkout", "-q", "-b", "locale", "--track", "ailleurs")
        self.assertEqual(git(self.clone, "config", "--get", "branch.locale.remote").strip(), ".")
        # La branche locale suivie avance sans elle : le commit poussé est
        # celui de `origin/locale`.
        git(self.clone, "checkout", "-q", "ailleurs")
        git(self.clone, "commit", "-q", "--allow-empty", "-m", "cinq")
        git(self.clone, "checkout", "-q", "locale")
        self.assertEqual(liens.commit_pousse(self.clone), git(self.clone, "rev-parse", "origin/locale").strip())

    def test_la_ci_d_une_pull_request_lie_une_demande_posee_sur_sa_branche(self):
        """T-0085 : la CI d'une pull request tourne sur une HEAD détachée,
        le commit de fusion que GitHub prépare ; une demande posée sur la
        branche se lie à la tête de la pull request, pas à `origin/main`."""
        dossier = config.FORMAT_ACTUEL.demandes
        demande = f"{dossier}/D-0001-une-question.md"
        (self.clone / dossier).mkdir(parents=True)
        (self.clone / demande).write_text("# D-0001 — Une question\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "la demande")
        git(self.clone, "push", "-q", "origin", "claude/essai")
        tete = git(self.clone, "rev-parse", "HEAD").strip()
        # La branche par défaut a avancé : la tête de la pull request n'en
        # descend plus.
        source = self.dossier / "source"
        (source / "docs/d.md").write_text("# D\n")
        git(source, "add", "-A")
        git(source, "commit", "-qm", "sur main")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "checkout", "-q", "--detach", "origin/main")
        git(self.clone, "merge", "-q", "--no-ff", "-m", "Merge claude/essai into main", tete)
        ci = {"GITHUB_HEAD_REF": "claude/essai", "GITHUB_WORKSPACE": str(self.clone)}
        with unittest.mock.patch.dict(os.environ, ci):
            url, avertissement = liens.lien(config.Projet.charger(self.clone), demande)
        self.assertEqual(url, f"{DEPOT}/blob/{tete}/{demande}")
        self.assertEqual(avertissement, "")
        # Un autre dépôt que celui que la CI a extrait (un dépôt de test, le
        # dépôt compagnon) garde la règle de sa branche : la revue de la CI
        # de la PR 73, où un dépôt sans commit faisait planter le lien.
        ailleurs = {"GITHUB_HEAD_REF": "claude/essai", "GITHUB_WORKSPACE": str(self.dossier / "source")}
        with unittest.mock.patch.dict(os.environ, ailleurs):
            self.assertEqual(liens.commit_pousse(self.clone), git(self.clone, "rev-parse", "origin/main").strip())
            vide = self.dossier / "vide"
            vide.mkdir()
            git(vide, "init", "-q")
            self.assertIsNone(liens.commit_pousse(vide))
        with unittest.mock.patch.dict(os.environ, {**ci, "GITHUB_WORKSPACE": str(vide)}):
            self.assertIsNone(liens.commit_pousse(vide))

    def test_pas_de_lien_vers_ce_qui_n_est_pas_pousse(self):
        url, avertissement = liens.lien(self.projet, "docs/b.md")
        self.assertIsNone(url)
        self.assertIn("pousser d'abord", avertissement)

    def test_une_version_locale_non_poussee_est_signalee(self):
        (self.clone / "docs/a.md").write_text("# A modifié\n")
        url, avertissement = liens.lien(self.projet, "docs/a.md")
        self.assertEqual(url, f"{DEPOT}/blob/{self.main}/docs/a.md")
        self.assertIn("pas poussée", avertissement)

    def test_l_ancien_numero_d_une_entree_renumerotee_mene_a_elle(self):
        """T-0051 : `socle url B-0005`, ancien numéro d'un lot renuméroté
        (ADR-0083), répondait « aucune entrée » ; il donne le lien de
        l'entrée qui le porte, et le dit."""
        import contextlib
        import io

        from socle import cli

        lot = "memory/backlog/L-0001-un-lot.md"
        (self.clone / "memory/backlog").mkdir(parents=True)
        (self.clone / lot).write_text("<!-- socle: couche=backlog zone=publique -->\n# L-0001 — Un lot\n\n"
                                      "> statut : ouvert · ancien : B-0005\n\nPour l'essai.\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "le lot")
        git(self.clone, "push", "-q", "origin", "claude/essai")
        pousse = git(self.clone, "rev-parse", "origin/claude/essai").strip()
        url, avertissement = liens.lien(self.projet, "B-0005")
        self.assertEqual(url, f"{DEPOT}/blob/{pousse}/{lot}")
        self.assertEqual(avertissement, "B-0005 est l'ancien numéro de L-0001")
        self.assertEqual(liens.lien(self.projet, "L-0001"), (url, ""))
        self.assertIsNone(liens.lien(self.projet, "B-0006")[0])
        with contextlib.redirect_stdout(io.StringIO()) as sortie, \
                contextlib.redirect_stderr(io.StringIO()) as erreurs:
            code = cli.main(["--root", str(self.clone), "url", "B-0005"])
        self.assertEqual((code, sortie.getvalue()), (0, f"[B-0005]({url})\n"))
        self.assertIn("ancien numéro de L-0001", erreurs.getvalue())

    def test_liens_morts_d_un_message(self):
        message = (
            "Voir [la doc](docs/a.md), `docs/absent.md` et "
            f"{DEPOT}/blob/{self.main}/docs/b.md.\n"
            "```\ncat docs/exemple-dans-un-bloc.md `docs/rien.md`\n```\n"
        )
        morts, sans_lien = liens.problemes(self.projet, message)
        self.assertEqual(len(morts), 3, morts)
        self.assertIn("lien relatif « docs/a.md »", morts[0])
        self.assertIn("`docs/absent.md`", morts[1])
        self.assertIn("docs/b.md n'existe pas", morts[2])
        self.assertEqual(sans_lien, [])

    def test_le_nom_nu_d_un_seul_fichier_suivi_se_corrige_par_son_chemin_complet(self):
        """B-0371 : chez chess, le premier poste des refus ; le refus disait
        « aucun chemin de ce nom » sans chercher le fichier que le nom désigne."""
        (self.clone / "docs/sous").mkdir()
        (self.clone / "docs/sous/b.md").write_text("# B bis\n")
        git(self.clone, "add", "-A")
        for cite, complet in (("a.md", "docs/a.md"), ("policy.toml", ".socle/policy.toml"),
                              ("sous/b.md", "docs/sous/b.md"), ("a.md:3", "docs/a.md:3")):
            with self.subTest(cite=cite):
                morts, _ = liens.problemes(self.projet, f"Voir `{cite}`.")
                self.assertEqual(len(morts), 1, morts)
                self.assertIn(f"`{cite}` : aucun chemin de ce nom dans le dépôt", morts[0])
                self.assertIn(f"le seul fichier suivi de ce nom est `{complet}` : écrire ce chemin complet", morts[0])
        # Plusieurs fichiers suivis, ou aucun : sans accents graves.
        for cite in ("b.md", "absent.md", "docs/absent.md", "manque/"):
            with self.subTest(cite=cite):
                morts, _ = liens.problemes(self.projet, f"Voir `{cite}`.")
                self.assertEqual(len(morts), 1, morts)
                self.assertIn("il ne désigne pas un seul fichier suivi : l'écrire sans accents graves", morts[0])
        # Un fichier suivi supprimé du disque ne se propose pas.
        (self.clone / "docs/sous/b.md").unlink()
        self.assertIn("le seul fichier suivi de ce nom est `docs/b.md`",
                      liens.problemes(self.projet, "Voir `b.md`.")[0][0])

    def test_un_chemin_present_sur_le_disque_seulement_d_un_message(self):
        """B-0166 : un chemin donné à l'humain vaut s'il est suivi par git, ou
        livré par le prochain `git add` ; un dossier qu'une règle locale de
        git ignore (`.git/info/exclude`) n'est que dans le conteneur."""
        (self.clone / "docs/local.md").write_text("# Local\n")
        self.assertEqual(liens.problemes(self.projet, "Voir `docs/local.md`."), ([], []))
        (self.clone / "docs/essais").mkdir()
        (self.clone / "docs/essais/x.md").write_text("x\n")
        (self.clone / ".git/info").mkdir(exist_ok=True)
        (self.clone / ".git/info/exclude").write_text("docs/essais/\n")
        morts, _ = liens.problemes(self.projet, "Voir `docs/essais/`.")
        self.assertEqual(len(morts), 1, morts)
        self.assertIn("ignoré par git", morts[0])

    def test_un_depot_imbrique_ou_un_fichier_supprime_d_un_message(self):
        """Revue de B-0166, constats 4 à 6 : un dépôt git imbriqué non suivi
        n'est pas livré par `git add`, et le message le dit ; un fichier suivi
        mais supprimé du disque est refusé."""
        imbrique = self.clone / "docs/copie"
        imbrique.mkdir()
        git(imbrique, "init", "-q")
        (imbrique / "a.md").write_text("a\n")
        for cite in ("docs/copie/a.md", "docs/copie/"):
            morts, _ = liens.problemes(self.projet, f"Voir `{cite}`.")
            self.assertEqual(len(morts), 1, morts)
            self.assertIn("dépôt git imbriqué `docs/copie/`", morts[0])
        (self.clone / "docs/a.md").unlink()
        morts, _ = liens.problemes(self.projet, "Voir `docs/a.md`.")
        self.assertEqual(len(morts), 1, morts)

    def test_liens_vivants_d_un_message(self):
        git(self.clone, "push", "-q", "origin", "claude/essai")
        message = (
            f"Voir {DEPOT}/blob/{self.main}/docs/a.md, {DEPOT}/blob/claude/essai/docs/b.md, "
            f"{DEPOT}/tree/main/docs, {DEPOT}/pull/3, `docs/a.md` et `origin/main`."
        )
        self.assertEqual(liens.problemes(self.projet, message), ([], []))


    def test_une_pull_request_se_cite_par_son_lien(self):
        """B-0110 : l'agent du pilote donnait « la pull request 2 » à fusionner,
        sans lien."""
        for message in ("Fusionne la pull request 2.", "La PR #2 reste à fusionner.", "Voir la PR 2 et la PR 14."):
            with self.subTest(message=message):
                morts, _ = liens.problemes(self.projet, message)
                self.assertTrue(any("pull request 2 citée sans son lien" in m for m in morts), morts)
        message = f"La PR #3 est ouverte : {DEPOT}/pull/3."
        self.assertEqual(liens.problemes(self.projet, message), ([], []))
        self.assertTrue(liens.problemes(self.projet, f"La PR #3 : {DEPOT}/pull/31.")[0])

    def test_un_chemin_barre_d_un_message_ne_se_juge_pas(self):
        """B-0087 : un chemin barré dit ce qui n'est plus."""
        from socle import memory as memoire

        self.assertEqual(memoire.sans_barre("a ~~`docs/x.md`~~ b <s>`docs/y.md`</s> c <DEL>z</DEL>"), "a   b   c  ")
        message = "L'ancien guide, ~~`docs/absent.md`~~, puis <s>[l'autre](docs/parti.md)</s>."
        self.assertEqual(liens.problemes(self.projet, message), ([], []))


class TestDemandeLue(unittest.TestCase):
    """B-0022 : une réponse ne se relaie qu'à une demande que l'humain a pu
    lire, poussée telle qu'elle est."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-relais-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        origine = self.dossier / "origine.git"
        git(self.dossier, "init", "-q", "--bare", str(origine))
        self.racine = self.dossier / "projet"
        (self.racine / ".socle").mkdir(parents=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / ".socle/policy.toml").write_text(f'[human]\nrepo_url = "{DEPOT}"\n')
        self.demande = self.racine / "memory/requests/D-0001-essai.md"
        self.demande.parent.mkdir(parents=True)
        self.demande.write_text("<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Essai ?\n")
        git(self.racine, "remote", "add", "origin", str(origine))
        self.projet = config.Projet.charger(self.racine)

    def illisible(self):
        from socle import cli, requests as demandes

        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        return cli.demande_illisible(self.projet, d)

    def pousser(self):
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "demande")
        git(self.racine, "push", "-q", "-u", "origin", "main")

    def test_une_demande_jamais_poussee_n_a_pas_pu_etre_lue(self):
        self.assertIn("pousser", self.illisible())

    def test_une_demande_poussee_telle_quelle_a_pu_etre_lue(self):
        self.pousser()
        self.assertIsNone(self.illisible())

    def test_cmd_answer_refuse_de_relayer_une_reponse_a_une_demande_non_lue(self):
        import argparse
        import contextlib
        import io

        from socle import cli

        (self.racine / "citation.txt").write_text("oui")
        args = argparse.Namespace(root=str(self.racine), request="D-0001", answer="valider", text="", by="Théo",
                                  relayed=True, quote=None, quote_file=str(self.racine / "citation.txt"))
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreurs):
            self.assertEqual(cli.cmd_answer(args), 2)
        self.assertIn("n'a pas pu être lue par l'humain", erreurs.getvalue())
        self.assertEqual(list(self.demande.parent.glob("*.answer.toml")), [])

    def test_une_demande_changee_depuis_le_push_n_est_pas_celle_qu_il_a_lue(self):
        self.pousser()
        self.demande.write_text(self.demande.read_text() + "\nUn ajout après coup.\n")
        self.assertIn("diffère", self.illisible())


class TestBranchesASupprimerCitees(unittest.TestCase):
    """B-0311 (D-0178) : le récap donnait à Théo une branche à supprimer que
    GitHub n'avait plus, reprise d'une entrée du journal sans la vérifier ;
    la fin de tour la vérifie sur l'origine."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-branches-citees-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        source = self.dossier / "source"
        source.mkdir()
        git(source, "init", "-q", "-b", "main")
        (source / "f").write_text("un")
        git(source, "add", "f")
        git(source, "commit", "-qm", "un")
        git(source, "branch", "morceau")
        self.clone = self.dossier / "clone"
        git(self.dossier, "clone", "-q", str(source), str(self.clone))
        self.projet = config.Projet(racine=self.clone)

    @staticmethod
    def message(pour_toi):
        return f"Lot clos.\n\nPour toi : {pour_toi}\nEnsuite : rien."

    def test_les_branches_que_pour_toi_donne_a_supprimer(self):
        m = ("Lot clos ; la branche `ancienne` est fusionnée, à supprimer.\n\n"
             "Pour toi :\n- supprimer la branche distante `origin/fantome`, déjà contenue dans `main` ;\n"
             "- supprimer la branche locale `locale-x` ;\n"
             "- supprimer le fichier `notes.txt` ;\n"
             "- delete the branch `effacee` and `a b` ;\n"
             "```text\nsupprimer la branche `dans-un-bloc`\n```\n"
             "Ensuite : supprimer la branche `apres`.")
        self.assertEqual(liens.branches_a_supprimer_citees(self.projet, m), ["fantome", "main", "effacee"])
        self.assertEqual(liens.branches_a_supprimer_citees(self.projet, "Supprimer la branche `x`.\n\nEnsuite : rien."),
                         [])

    def test_une_commande_du_socle_citee_n_est_pas_une_branche(self):
        """B-0360 : la fin de tour de chess cherchait la branche
        `prune-branches` à l'origine."""
        m = self.message("supprimer la branche `x` (`prune-branches` le fait).")
        self.assertEqual(liens.branches_a_supprimer_citees(self.projet, m), ["x"])
        self.assertIn("prune-branches", liens.commandes_du_socle())

    def test_un_nom_que_porte_le_code_n_est_pas_une_branche(self):
        """B-0529, revenu chez Alarme (issue 253) : un récap qui demandait
        l'accord pour supprimer un test était refusé, ce test pris pour une
        branche que l'origine n'a plus."""
        (self.clone / "tests").mkdir()
        (self.clone / "tests/essai.py").write_text("def test_exemple():\n    assert aide() == 148\n")
        (self.clone / "notes.md").write_text("La branche fantome est fusionnée.\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "un test")
        git(self.clone, "push", "-q", "origin", "HEAD:refs/heads/suite")
        git(self.clone, "update-ref", "refs/remotes/origin/main", "HEAD")
        retire = ("Valider la demande : supprimer le test `{}`. Il est déjà retiré de ma branche, mais la fusion demande "
                  "ton accord.")
        # Encore là, puis retiré de la branche : la branche par défaut le garde.
        for geste in (None, ("rm", "-q", "tests/essai.py")):
            if geste:
                git(self.clone, *geste)
                git(self.clone, "commit", "-qm", "retiré")
            for nom in ("test_exemple", "aide", "148", "tests/essai.py"):
                with self.subTest(nom=nom, geste=geste):
                    self.assertEqual(liens.branches_a_supprimer_citees(self.projet, self.message(retire.format(nom))), [])
        # Dans l'autre ordre des mots : un verbe entre « branche » et le nom ne fait pas de lui une branche.
        for phrase in ("ma branche supprime `test_exemple`, et la fusion attend ton accord.",
                       "accepter que la branche supprime `tests/essai.py`.", "supprimer de la branche le test `test_exemple`.",
                       "accept that my branch deletes `test_exemple`.", "the deletion: the branch removes `aide`."):
            with self.subTest(phrase=phrase):
                self.assertEqual(liens.branches_a_supprimer_citees(self.projet, self.message(phrase)), [])
        # Un nom que le code ne porte pas, ou que seule une page cite, reste jugé, où que soit le mot « branche ».
        for phrase, attendues in (("supprimer `fantome`, la branche du lot d'avant.", ["fantome"]),
                                  ("supprimer `exemple`, une branche fusionnée.", ["exemple"]),
                                  ("supprimer la branche distante `aide`.", ["aide"]),
                                  ("supprimer les branches fusionnées `aide`.", ["aide"]),
                                  ("ma branche supprime `fantome`.", ["fantome"]),
                                  ("supprimer la branche `aide` et le test `test_exemple`.", ["aide"])):
            with self.subTest(phrase=phrase):
                self.assertEqual(liens.branches_a_supprimer_citees(self.projet, self.message(phrase)), attendues)

    def test_un_test_pas_encore_commite_non_plus(self):
        (self.clone / "neuf.py").write_text("def test_neuf():\n    pass\n")
        m = self.message("accepter `test_neuf`, qui remplace celui que ma branche supprime.")
        self.assertEqual(liens.branches_a_supprimer_citees(self.projet, m), [])

    def test_celles_que_l_origine_n_a_plus(self):
        m = self.message("supprimer les branches distantes `morceau` et `fantome`.")
        self.assertEqual(liens.branches_absentes(self.projet, m), (["fantome"], []))
        # Sans réponse de l'origine, aucune n'est dite absente : elles sont
        # dites non vérifiées.
        git(self.clone, "remote", "set-url", "origin", str(self.dossier / "absente"))
        self.assertEqual(liens.branches_absentes(self.projet, m), ([], ["morceau", "fantome"]))

    def test_sans_branche_a_supprimer_l_origine_n_est_pas_interrogee(self):
        with unittest.mock.patch("socle.human.branches_de_l_origine") as origine:
            self.assertEqual(liens.branches_absentes(self.projet, self.message("rien.")), ([], []))
        self.assertEqual(origine.call_count, 0)

    def test_la_fin_de_tour_le_refuse_une_fois(self):
        import contextlib
        import io
        import json

        from socle import hooks

        transcript = self.dossier / "t.jsonl"

        def fin(texte, rappel=False):
            transcript.write_text(json.dumps({"type": "assistant", "message": {"content": texte}}))
            sortie = io.StringIO()
            with contextlib.redirect_stdout(sortie):
                hooks.exiger_recap(self.projet, {"session_id": "b", "transcript_path": str(transcript),
                                                 "stop_hook_active": rappel})
            return sortie.getvalue()

        absente = self.message("supprimer la branche distante `fantome`.")
        refus = json.loads(fin(absente))
        self.assertEqual(refus["decision"], "block")
        self.assertIn("à supprimer `fantome`, que l'origine n'a plus", refus["reason"])
        # Au second essai, la fin de tour conclut, et l'humain le lit.
        self.assertIn("1 branche(s) à supprimer que l'origine n'a plus", json.loads(fin(absente, True))["systemMessage"])
        self.assertEqual(fin(self.message("supprimer la branche distante `morceau`.")), "")
        git(self.clone, "remote", "set-url", "origin", str(self.dossier / "absente"))
        self.assertIn("non vérifiée(s), l'origine ne répondant pas : `fantome`",
                      json.loads(fin(absente))["systemMessage"])


class TestRecapLuAvantLaCorrectionDesLiens(unittest.TestCase):
    """B-0371 : chez chess, l'humain demandait « Pourquoi tu répètes 2 fois le
    récap de fin ? ». La fin de tour jugeait le récap sur le seul dernier
    message, que le message qui corrige les liens devait redonner entier."""

    RECAP = "\n\nPour toi : rien.\nEnsuite : rien."

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-recap-lu-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "depot"
        (self.racine / "docs").mkdir(parents=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "docs/a.md").write_text("# A\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "un")
        self.projet = config.Projet(racine=self.racine)
        self.transcript = self.dossier / "t.jsonl"
        self.transcript.write_text("")

    def ecrire(self, *objets):
        with self.transcript.open("a") as f:
            for o in objets:
                f.write(json.dumps(o, ensure_ascii=False) + "\n")

    @staticmethod
    def agent(texte):
        return {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": texte}]}}

    @staticmethod
    def refus(raison):
        return {"type": "attachment", "attachment": {"type": "hook_blocking_error", "hookName": "Stop",
                                                     "hookEvent": "Stop", "blockingError": {"blockingError": raison}}}

    # Le contexte d'une session où changer de session paie (ADR-0140) : les
    # liens seuls ne relancent plus le tour (B-0464, ADR-0144), et le message
    # refusé l'est aussi pour ce rappel, que le message qui corrige n'a pas
    # davantage à redire.
    LOURD = (50_000, 300_000)

    def fin(self, relance, session="s", contexte=None):
        """Une fin de tour comme `stop` la mène : sa trace d'abord, puis le
        jugement du dernier message."""
        import contextlib
        import io

        from socle import hooks

        hooks.tracer(self.racine, "Stop", session)
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            hooks.exiger_recap(self.projet, {"session_id": session, "transcript_path": str(self.transcript),
                                             "stop_hook_active": relance}, contexte=contexte)
        return json.loads(sortie.getvalue()) if sortie.getvalue().strip() else {}

    def refuse_puis_corrige(self, refuse, corrige, refus_dans_le_transcript=True):
        self.ecrire({"type": "user", "message": {"role": "user", "content": "fais le travail"}}, self.agent(refuse))
        premier = self.fin(False, contexte=self.LOURD)
        self.assertEqual(premier.get("decision"), "block", premier)
        self.ecrire(*([self.refus(premier["reason"])] if refus_dans_le_transcript else []),
                    {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash"}]}},
                    {"type": "user", "message": {"content": [{"type": "tool_result", "content": "ok"}]}},
                    self.agent(corrige))
        return premier, self.fin(True)

    def test_le_message_qui_ne_corrige_que_les_liens_n_a_pas_a_redire_le_recap(self):
        premier, second = self.refuse_puis_corrige("La doc est dans `a.md`." + self.RECAP,
                                                   "La doc est dans `docs/a.md`.")
        self.assertIn("le seul fichier suivi de ce nom est `docs/a.md`", premier["reason"])
        self.assertIn("Ton récap, l'humain l'a lu : le message qui ne corrige que ces liens n'a pas à le redire",
                      premier["reason"])
        self.assertEqual(second, {})
        from socle import human as humain

        self.assertEqual(humain.message_refuse(self.transcript), "La doc est dans `a.md`." + self.RECAP)
        self.assertEqual(humain.dernier_message(self.transcript), "La doc est dans `docs/a.md`.")

    def test_il_reste_refuse_quand_le_message_refuse_n_avait_pas_le_recap(self):
        premier, second = self.refuse_puis_corrige("La doc est dans `a.md`.", "La doc est dans `docs/a.md`.")
        self.assertNotIn("Ton récap, l'humain l'a lu", premier["reason"])
        self.assertIn("fin d'intervention sans Pour toi : ni Ensuite :, malgré un rappel", second["systemMessage"])

    def test_il_reste_refuse_sans_le_refus_dans_le_transcript(self):
        _, second = self.refuse_puis_corrige("La doc est dans `a.md`." + self.RECAP, "La doc est dans `docs/a.md`.",
                                             refus_dans_le_transcript=False)
        self.assertIn("sans Pour toi : ni Ensuite :", second["systemMessage"])

    def test_il_reste_refuse_hors_de_la_relance_ou_d_une_autre_session(self):
        from socle import hooks

        self.refuse_puis_corrige("La doc est dans `a.md`." + self.RECAP, "La doc est dans `docs/a.md`.")
        entree = {"session_id": "s", "transcript_path": str(self.transcript), "stop_hook_active": True}
        self.assertTrue(hooks.recap_deja_lu(self.projet, entree))
        # Hors de la relance du hook, le message n'est pas celui qui corrige.
        self.assertFalse(hooks.recap_deja_lu(self.projet, {**entree, "stop_hook_active": False}))
        self.assertFalse(hooks.recap_deja_lu(self.projet, {**entree, "session_id": "autre"}))
        # Une fin de tour de plus : la précédente n'a rien refusé.
        hooks.tracer(self.racine, "Stop", "s")
        self.assertFalse(hooks.recap_deja_lu(self.projet, entree))

    def test_un_refus_qui_n_est_pas_celui_des_seuls_liens(self):
        from socle import hooks

        self.ecrire(self.agent("Fait." + self.RECAP), self.refus("Les contrôles échouent"), self.agent("Corrigé."))
        entree = {"session_id": "c", "transcript_path": str(self.transcript), "stop_hook_active": True}
        for quoi, lu in (("liens", True), ("lien-de-demande", True), ("liens,lien-de-demande", True),
                         ("liens,branches", False), ("recap,liens", False), ("docs.correspondance", False)):
            with self.subTest(quoi=quoi):
                hooks.tracer(self.racine, "Stop", "c")
                hooks.tracer_refus(self.racine, "Stop", quoi, "c")
                hooks.tracer(self.racine, "Stop", "c")
                self.assertEqual(hooks.recap_deja_lu(self.projet, entree), lu)



class TestLiensGardesPourLeTourSuivant(unittest.TestCase):
    """B-0464 (D-0304) : chez chess, trois des cinq blocages d'une soirée
    portaient sur des liens de pure forme, chacun un tour entier relu. Les
    liens seuls ne relancent plus le tour : la fin de tour les dit à
    l'humain, les garde pour la session, et le hook avant outil les rend à
    l'agent au premier appel d'outil qui suit, une fois."""

    RECAP = "\n\nPour toi : rien.\nEnsuite : rien."

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-liens-gardes-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "depot"
        (self.racine / "docs").mkdir(parents=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "docs/a.md").write_text("# A\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "un")
        self.projet = config.Projet(racine=self.racine)
        self.transcript = self.dossier / "t.jsonl"

    def fin(self, texte, session="s", relance=False):
        """La fin de tour sur un dernier message `texte` : ce qu'elle
        imprime, lu en JSON."""
        import contextlib
        import io

        from socle import hooks

        self.transcript.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in (
            {"type": "user", "message": {"role": "user", "content": "fais le travail"}},
            {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": texte}]}},
        )) + "\n")
        hooks.tracer(self.racine, "Stop", session)
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            hooks.exiger_recap(self.projet, {"session_id": session, "transcript_path": str(self.transcript),
                                             "stop_hook_active": relance})
        return json.loads(sortie.getvalue()) if sortie.getvalue().strip() else {}

    def outil(self, session="s", **plus):
        """Un appel `Bash` ordinaire, vu du hook avant outil : le contexte
        qu'il rend à l'agent, ou `None`."""
        import contextlib
        import io

        from socle import hooks

        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            hooks.pre_tool_use(self.projet, {"session_id": session, "tool_name": "Bash",
                                             "tool_input": {"command": "true"}, **plus})
        if not sortie.getvalue().strip():
            return None
        rendu = json.loads(sortie.getvalue())["hookSpecificOutput"]
        self.assertNotIn("permissionDecision", rendu)
        return rendu.get("additionalContext")

    def test_un_lien_mort_finit_le_tour_puis_l_agent_le_recoit_au_tour_suivant(self):
        sortie = self.fin("La doc est dans `a.md`." + self.RECAP)
        self.assertNotIn("decision", sortie)
        self.assertIn("1 lien(s) du dernier message que l'humain ne pourra pas suivre", sortie["systemMessage"])
        self.assertIn("le seul fichier suivi de ce nom est `docs/a.md`", sortie["systemMessage"])
        rendu = self.outil()
        self.assertIn("Ton message de la fin du tour précédent contenait des liens que l'humain ne pourra pas suivre",
                      rendu)
        self.assertIn("le seul fichier suivi de ce nom est `docs/a.md`", rendu)
        self.assertIn("redonne ces liens corrigés dans ta prochaine réponse", rendu)
        # Rendus une fois.
        self.assertIsNone(self.outil())

    def test_une_demande_citee_sans_son_lien_se_rend_de_meme(self):
        from socle import hooks

        with unittest.mock.patch.object(liens, "problemes", return_value=([], ["D-0007"])):
            sortie = self.fin("J'ai posé D-0007." + self.RECAP)
        self.assertNotIn("decision", sortie)
        self.assertIn("- D-0007 : en attente, citée sans son lien", sortie["systemMessage"])
        rendu = self.outil()
        self.assertIn("citait D-0007, en attente de l'humain, sans son lien", rendu)
        self.assertIn("`socle url D-0007`", rendu)
        self.assertEqual(rendu, hooks.texte_des_liens_gardes([], ["D-0007"]))
        self.assertIn("D-0007", hooks.liens_pour_l_humain([], ["D-0007"]))

    def test_ni_un_sous_agent_ni_une_autre_session_ne_les_prennent(self):
        self.fin("La doc est dans `a.md`." + self.RECAP)
        # Un sous-agent porte la session de l'agent qui l'a lancé, et
        # `agent_id` (F-0029).
        self.assertIsNone(self.outil(agent_id="a1b2", agent_type="general-purpose"))
        self.assertIsNone(self.outil(session="autre"))
        self.assertIn("`docs/a.md`", self.outil())

    def test_la_fin_de_tour_suivante_remplace_ou_retire_les_constats(self):
        self.fin("La doc est dans `a.md`." + self.RECAP)
        self.fin("Tout est dans `docs/a.md`." + self.RECAP)
        self.assertIsNone(self.outil())
        self.fin("La doc est dans `a.md`." + self.RECAP)
        self.fin("Voir [la doc](docs/a.md)." + self.RECAP)
        rendu = self.outil()
        self.assertIn("docs/a.md", rendu)
        self.assertNotIn("le seul fichier suivi de ce nom", rendu)

    def test_un_autre_refus_relance_le_tour_avec_les_liens_et_rien_ne_se_garde(self):
        sortie = self.fin("La doc est dans `a.md`.")
        self.assertEqual(sortie["decision"], "block")
        self.assertIn("Ton dernier message contient des liens que l'humain ne pourra pas suivre", sortie["reason"])
        self.assertIn("pas Pour toi :", sortie["reason"])
        self.assertIsNone(self.outil())

    def test_a_la_relance_les_liens_qui_restent_se_gardent_et_se_disent(self):
        self.assertEqual(self.fin("La doc est dans `a.md`.")["decision"], "block")
        sortie = self.fin("La doc est dans `a.md`.", relance=True)
        self.assertNotIn("decision", sortie)
        self.assertIn("fin d'intervention sans Pour toi : ni Ensuite :, malgré un rappel", sortie["systemMessage"])
        self.assertIn("1 lien(s) du dernier message que l'humain ne pourra pas suivre", sortie["systemMessage"])
        self.assertIn("`docs/a.md`", self.outil())

    def test_une_session_qui_ne_nomme_pas_un_fichier_ne_garde_rien(self):
        from socle import hooks

        for session in ("", "../evade", "a/b", ".cache"):
            with self.subTest(session=session):
                hooks.garder_les_liens(self.racine, session, "constat")
                self.assertIsNone(hooks.liens_a_rendre(self.racine, {"session_id": session}))
        self.assertFalse((self.dossier / "evade").exists())
        self.assertFalse((self.racine / hooks.LIENS_GARDES).exists())

    def test_l_auto_test_ne_compte_pas_comme_une_prise_un_comportement_qui_manque(self):
        """La revue de L-0087 : l'étage de l'auto-test recopiait dans son
        diagnostic la sortie des hooks, qui porte les mots que les défauts
        de liens attendent ; l'ancien blocage rétabli restait attrapé."""
        from socle import selftest

        class Atelier:
            def __init__(self, sorties):
                self.sorties = list(sorties)

            def socle(self, c, *args, entree=None):
                return subprocess.CompletedProcess(args, 0, self.sorties.pop(0), "")

        mots = "Ton message de la fin du tour précédent contenait des liens que l'humain ne pourra pas suivre"
        cas = next(c for c in selftest._cas() if c.id == "lien-relatif")
        for quoi, sorties in (
                ("tour relancé", [json.dumps({"decision": "block", "reason": "Ton dernier message contient des liens "
                                              "que l'humain ne pourra pas suivre : il lit…"})]),
                ("constats non dits", [json.dumps({"systemMessage": "des liens que l'humain ne pourra pas suivre"})]),
                ("décision ajoutée", [json.dumps({"systemMessage": "1 lien(s) du dernier message"}),
                                      json.dumps({"hookSpecificOutput": {"permissionDecision": "allow",
                                                                         "additionalContext": mots}})])):
            with self.subTest(quoi=quoi):
                sortie = selftest._etage_stop_puis_outil(Atelier(sorties), self.dossier / "c", "Voir [a](docs/a.md).")
                self.assertFalse(selftest._attrape_par(cas, sortie), sortie)
        rendu = selftest._etage_stop_puis_outil(Atelier([json.dumps({"systemMessage": "1 lien(s) du dernier message"}),
                                                         json.dumps({"hookSpecificOutput": {"additionalContext": mots}})]),
                                                self.dossier / "c", "Voir [a](docs/a.md).")
        self.assertTrue(selftest._attrape_par(cas, rendu))

    def test_le_texte_rendu_est_borne(self):
        from socle import hooks

        hooks.garder_les_liens(self.racine, "s", "x" * (hooks.LIENS_RENDUS_MAX + 500))
        rendu = hooks.liens_a_rendre(self.racine, {"session_id": "s"})
        self.assertLessEqual(len(rendu), hooks.LIENS_RENDUS_MAX + 2)
        self.assertTrue(rendu.endswith("…"))
        self.assertIsNone(hooks.liens_a_rendre(self.racine, {"session_id": "s"}))


if __name__ == "__main__":
    unittest.main()
