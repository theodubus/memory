import json
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import config, human as humain


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestBranchesASupprimer(unittest.TestCase):
    """Un cas réel, généralisé : une ligne qui se tait
    presque toujours s'éprouve sur des dépôts fabriqués."""

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-humain-"))
        source = self.dossier / "source"
        source.mkdir()
        git(source, "init", "-q", "-b", "main")
        (source / "f").write_text("un")
        git(source, "add", "f")
        git(source, "commit", "-qm", "un")
        for b in ("fusionnee", "codex/ui", "travail"):
            git(source, "branch", b)
        (source / "f").write_text("deux")
        git(source, "commit", "-qam", "deux")
        git(source, "switch", "-q", "-c", "en-cours")
        (source / "f").write_text("trois")
        git(source, "commit", "-qam", "trois")
        git(source, "switch", "-q", "main")
        self.clone = self.dossier / "clone"
        git(self.dossier, "clone", "-q", str(source), str(self.clone))
        git(self.clone, "switch", "-q", "travail")
        self.projet = config.Projet(racine=self.clone)

    def tearDown(self):
        shutil.rmtree(self.dossier, ignore_errors=True)

    def test_seules_les_branches_contenues_sont_proposees(self):
        self.assertEqual(humain.branches_a_supprimer(self.projet), ["codex/ui", "fusionnee"])

    def test_la_politique_garde_certaines_branches(self):
        self.projet.politique = {"human": {"keep_branches": ["codex/*"]}}
        self.assertEqual(humain.branches_a_supprimer(self.projet), ["fusionnee"])

    def test_une_branche_contenue_dans_la_branche_de_travail_poussee_est_proposee(self):
        """B-0145 : une branche fusionnée dans la branche de travail, poussée,
        n'était proposée qu'une fois la pull request de celle-ci fusionnée."""
        import time

        source = self.dossier / "source"
        git(source, "branch", "morceau", "en-cours")
        git(source, "switch", "-q", "en-cours")
        (source / "f").write_text("quatre")
        git(source, "commit", "-qam", "quatre")
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [])
        git(self.clone, "switch", "-q", "en-cours")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [("morceau", "origin/en-cours")])
        # Celles que la branche par défaut contient restent à part, et la
        # politique en garde.
        self.assertEqual(humain.branches_a_supprimer(self.projet), ["codex/ui", "fusionnee", "travail"])
        self.projet.politique = {"human": {"keep_branches": ["morc*"]}}
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [])
        self.projet.politique = {}
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any("`morceau`" in q and "`origin/en-cours`" in q for q in quoi), quoi)
        # Inactive, elle n'est pas dite deux fois.
        with unittest.mock.patch.object(time, "time", return_value=time.time() + 30 * 86400):
            quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertEqual(sum("`morceau`" in q for q in quoi), 1, quoi)
        # Une branche de travail qui n'est pas poussée ne contient rien.
        git(self.clone, "switch", "-q", "-c", "locale")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [])

    def test_ni_un_prototype_ni_une_branche_au_meme_sommet(self):
        """La revue de B-0145 : une branche de travail jetable ne se fusionne
        pas, son contenu n'est gardé nulle part ailleurs ; deux branches au
        même sommet se désigneraient l'une l'autre."""
        source = self.dossier / "source"
        git(source, "branch", "morceau", "en-cours")
        git(source, "branch", "jumelle", "en-cours")
        git(source, "switch", "-q", "en-cours")
        (source / "f").write_text("plus")
        git(source, "commit", "-qam", "plus")
        git(source, "switch", "-q", "-c", "proto/essai")
        (source / "f").write_text("essai")
        git(source, "commit", "-qam", "essai")
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "switch", "-q", "jumelle")
        # `jumelle` au sommet de `morceau` : ni l'une ni l'autre n'est dite.
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [])
        git(self.clone, "switch", "-q", "proto/essai")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [])
        git(self.clone, "switch", "-q", "en-cours")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet),
                         [("jumelle", "origin/en-cours"), ("morceau", "origin/en-cours")])

    def test_elles_apparaissent_dans_ce_qui_revient_a_l_humain(self):
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any("`fusionnee`" in q for q in quoi), quoi)

    def test_une_branche_que_l_origine_n_a_plus_n_est_plus_donnee_a_supprimer(self):
        """B-0193 : le clone garde la référence d'une branche supprimée sur
        l'origine tant qu'un fetch ne l'élague pas ; l'état la donnait à
        supprimer à l'humain, qui l'avait déjà supprimée."""
        (self.clone / "memory").mkdir()
        git(self.dossier / "source", "branch", "-D", "fusionnee")
        # Le dernier fetch la garde : la liste calculée sur lui la contient.
        self.assertIn("fusionnee", humain.branches_a_supprimer(self.projet))
        self.assertNotIn("fusionnee", humain.branches_de_l_origine(self.projet))
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertFalse(any("`fusionnee`" in q for q in quoi), quoi)
        self.assertTrue(any("`codex/ui`" in q for q in quoi), quoi)
        self.assertFalse(any("dernier fetch" in q for q in quoi), quoi)

    def test_de_meme_une_branche_contenue_dans_le_travail_ou_inactive(self):
        import time

        source = self.dossier / "source"
        git(source, "branch", "morceau", "en-cours")
        git(source, "switch", "-q", "en-cours")
        (source / "f").write_text("quatre")
        git(source, "commit", "-qam", "quatre")
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "switch", "-q", "en-cours")
        (self.clone / "memory").mkdir()
        git(source, "branch", "-D", "morceau")
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [("morceau", "origin/en-cours")])
        # Dans trente jours aussi : elle ne se dit pas (le filtre des inactives a son propre test, plus bas).
        with unittest.mock.patch.object(time, "time", return_value=time.time() + 30 * 86400):
            quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertFalse(any("`morceau`" in q for q in quoi), quoi)

    def test_une_branche_de_travail_que_l_origine_n_a_plus_ne_garde_rien(self):
        """B-0292 : supprimée sur l'origine, la branche de travail poussée ne
        garde plus le contenu d'une autre ; l'état le disait encore, et
        supprimer l'autre en aurait perdu les commits."""
        import time

        source = self.dossier / "source"
        git(source, "branch", "morceau", "en-cours")
        git(source, "switch", "-q", "en-cours")
        (source / "f").write_text("quatre")
        git(source, "commit", "-qam", "quatre")
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        git(self.clone, "switch", "-q", "en-cours")
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any("`morceau`" in q and "`origin/en-cours`" in q for q in quoi), quoi)
        git(source, "branch", "-D", "en-cours")
        # Le dernier fetch garde sa référence : le calcul sur lui la dit encore.
        self.assertEqual(humain.branches_contenues_dans_le_travail(self.projet), [("morceau", "origin/en-cours")])
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertFalse(any("`origin/en-cours`" in q for q in quoi), quoi)
        # Inactive, elle se signale comme une branche que rien ne garde.
        with unittest.mock.patch.object(time, "time", return_value=time.time() + 30 * 86400):
            quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any(q.startswith("examiner la branche distante `morceau`") for q in quoi), quoi)

    def test_sans_reponse_de_l_origine_la_liste_dit_qu_elle_vient_du_dernier_fetch(self):
        (self.clone / "memory").mkdir()
        git(self.clone, "remote", "set-url", "origin", str(self.dossier / "absente"))
        self.assertIsNone(humain.branches_de_l_origine(self.projet))
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        ligne = next(q for q in quoi if "`fusionnee`" in q)
        self.assertIn("dernier fetch", ligne)
        self.assertIn("`git fetch --prune origin`", ligne)
        # Une origine qui ne répond pas dans le délai : de même.
        with unittest.mock.patch.object(humain.subprocess, "run",
                                        side_effect=subprocess.TimeoutExpired("git", humain.DELAI_ORIGINE)):
            self.assertIsNone(humain.branches_de_l_origine(self.projet))

    def test_rien_a_proposer_rien_a_demander_a_l_origine(self):
        """L'origine n'est interrogée que s'il y a une branche à dire."""
        (self.clone / "memory").mkdir()
        self.projet.politique = {"human": {"keep_branches": ["*", "*/*"]}}
        with unittest.mock.patch.object(humain, "branches_de_l_origine") as origine:
            humain.a_faire(self.projet)
        self.assertEqual(origine.call_count, 0)

    def test_une_branche_dont_le_contenu_est_arrive_par_un_autre_commit_est_proposee_en_le_disant(self):
        """B-0445 : chez chess, des branches dont chaque fichier était déjà,
        identique, dans la branche par défaut, arrivé par un autre commit,
        ne revenaient à l'humain qu'inactives, à examiner."""
        from socle import branches

        source = self.dossier / "source"
        git(source, "switch", "-q", "-c", "squash", "main")
        (source / "g").write_text("réseau")
        git(source, "add", "g")
        git(source, "commit", "-qm", "séance")
        git(source, "switch", "-q", "-c", "differente", "main")
        (source / "h").write_text("à livrer")
        git(source, "add", "h")
        git(source, "commit", "-qm", "travail")
        git(source, "switch", "-q", "main")
        (source / "g").write_text("réseau")
        git(source, "add", "g")
        git(source, "commit", "-qm", "le même contenu, par un autre commit")
        git(self.clone, "fetch", "-q", "origin")
        self.assertEqual(humain.branches_au_contenu_dans_le_defaut(self.projet), ["squash"])
        self.assertNotIn("squash", humain.branches_a_supprimer(self.projet))
        self.assertNotIn("squash", [b for b, _ in branches.candidates(self.projet)])
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any(q.startswith("supprimer la branche distante `squash` : chacun des fichiers") for q in quoi),
                        quoi)
        self.assertFalse(any("`differente`" in q and q.startswith("supprimer") for q in quoi), quoi)
        # La revue de L-0077 : un `git diff` en échec (un clone partiel sans
        # ses arbres) ne dit rien, et aucune branche n'est donnée à supprimer.
        from unittest import mock
        from socle import utils as outils

        vrai_git = outils.git

        def diff_en_echec(racine, *args, **kw):
            if args and args[0] == "diff":
                raise outils.ErreurGit("fatal: arbre absent")
            return vrai_git(racine, *args, **kw)
        with mock.patch.object(outils, "git", diff_en_echec):
            self.assertEqual(humain.branches_au_contenu_dans_le_defaut(self.projet), [])

    def test_une_branche_gardee_contenue_sans_commit_tiers_revient_a_l_humain(self):
        """T-0313 (B-0463, D-0303) : chez chess, `keep_branches` garde `ccr-*`,
        le préfixe des sessions d'un autre agent, sur `ui/` ; des sessions de
        chess elles-mêmes ont poussé sur ce préfixe, sans toucher `ui/`, et
        leurs branches, contenues, ne revenaient jamais à l'humain."""
        from socle import branches

        source = self.dossier / "source"

        def branche(nom, fichier, fusion):
            git(source, "switch", "-q", "-c", nom, "main")
            (source / fichier).parent.mkdir(parents=True, exist_ok=True)
            (source / fichier).write_text(nom)
            git(source, "add", "-A")
            git(source, "commit", "-qm", f"travail de {nom}")
            git(source, "switch", "-q", "main")
            if fusion == "commit":
                git(source, "merge", "-q", "--no-ff", "-m", f"fusion de {nom}", nom)
            else:
                git(source, "merge", "-q", "--squash", nom)
                git(source, "commit", "-qm", f"{nom}, écrasée")

        branche("ccr-session", "memory/note.md", "commit")
        branche("ccr-ui", "ui/a.js", "commit")
        branche("ccr-ecrasee", "tools/t.sh", "squash")
        git(source, "switch", "-q", "-c", "ccr-a-livrer", "main")
        (source / "tools/u.sh").write_text("à livrer")
        git(source, "add", "-A")
        git(source, "commit", "-qm", "pas encore livré")
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        self.projet.politique = {"human": {"keep_branches": ["ccr-*"]}}
        # Sans chemin tiers déclaré, rien ne distingue une branche gardée exprès.
        self.assertEqual(humain.branches_gardees_a_supprimer(self.projet), [])
        self.projet.garde_fous = {"thirdparty": {"paths": ["ui/**"]}}
        self.assertEqual(humain.branches_gardees_a_supprimer(self.projet), ["ccr-ecrasee", "ccr-session"])
        self.assertTrue(humain.touche_les_tiers(self.projet, "origin/main", "origin/ccr-ui"))
        self.assertFalse(humain.touche_les_tiers(self.projet, "origin/main", "origin/ccr-session"))
        # L'agent ne les supprime jamais : la politique les garde.
        candidates = [b for b, _ in branches.candidates(self.projet)]
        self.assertFalse(any(b.startswith("ccr-") for b in candidates), candidates)
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        for b in ("ccr-session", "ccr-ecrasee"):
            self.assertTrue(any(q.startswith(f"supprimer la branche distante `{b}`, que `[human] keep_branches` "
                                             "garde") for q in quoi), (b, quoi))
        self.assertFalse(any("`ccr-ui`" in q or "`ccr-a-livrer`" in q for q in quoi), quoi)

    def test_une_branche_non_fusionnee_et_inactive_se_signale(self):
        """B-0112 : les branches de session du pilote, jamais livrées,
        restaient sans que personne ne les signale."""
        import time

        source = self.dossier / "source"
        git(source, "switch", "-q", "-c", "ancienne", "main")
        (source / "g").write_text("vieux")
        git(source, "add", "g")
        vieux = "2026-01-01T12:00:00"
        subprocess.run(["git", "commit", "-qm", "vieux"], cwd=source, check=True, capture_output=True,
                       env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                            "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(source),
                            "GIT_COMMITTER_DATE": vieux, "GIT_AUTHOR_DATE": vieux})
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        inactives = humain.branches_inactives(self.projet)
        # `en-cours` a un commit absent de main, mais récent : elle ne se signale pas.
        self.assertEqual([b for b, _, _ in inactives], ["ancienne"])
        self.assertEqual(inactives[0][1], 1)
        self.assertGreater(inactives[0][2], 7)
        self.assertEqual(humain.branches_inactives(self.projet, maintenant=time.time() + 30 * 86400)[0][0], "ancienne")
        (self.clone / "memory").mkdir()
        quoi = [e.quoi for e in humain.a_faire(self.projet)]
        self.assertTrue(any(q.startswith("examiner la branche distante `ancienne`") for q in quoi), quoi)

    def test_une_branche_qui_seule_garde_un_commit_cite_dit_de_l_etiqueter(self):
        """B-0116 : supprimer une telle branche avait fait échouer
        `memoire.references` en CI, dont le clone ne récupère que les
        branches et les étiquettes."""
        from socle import utils as outils

        source = self.dossier / "source"
        git(source, "switch", "-q", "-c", "ancienne", "main")
        (source / "g").write_text("vieux")
        git(source, "add", "g")
        vieux = "2026-01-01T12:00:00"
        subprocess.run(["git", "commit", "-qm", "vieux"], cwd=source, check=True, capture_output=True,
                       env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                            "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(source),
                            "GIT_COMMITTER_DATE": vieux, "GIT_AUTHOR_DATE": vieux})
        sha = git(source, "rev-parse", "--short=7", "HEAD").strip()
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        deux = git(self.clone, "rev-parse", "--short=7", "origin/main").strip()
        journal = self.clone / "memory/journal/2026-01.md"
        journal.parent.mkdir(parents=True)
        journal.write_text("<!-- socle: couche=journal zone=publique -->\n# Journal\n\n"
                           f"## J-2026-01-01-A — Essai\n\n> ref : commit:{sha}, commit:{deux}\n\nTexte.\n")
        self.assertEqual(humain.commits_cites(self.projet), {sha, deux})
        outils._PULL_REQUESTS_RECUPEREES.clear()
        self.assertEqual(humain.commits_cites_seuls(self.projet, "ancienne"), [sha])
        quoi = [e.quoi for e in humain.a_faire(self.projet) if "`ancienne`" in e.quoi]
        self.assertEqual(len(quoi), 1, quoi)
        self.assertIn(f"dont {sha}, que la mémoire cite et qu'elle seule garde", quoi[0])
        self.assertIn(outils.etiqueter([sha]), quoi[0])
        self.assertEqual(outils.etiqueter(["a1b2c3d", "e4f5a6b"]),
                         "git tag cite/a1b2c3d a1b2c3d && git tag cite/e4f5a6b e4f5a6b"
                         " && git push origin cite/a1b2c3d cite/e4f5a6b")
        # Une pull request le garde : la CI le retrouve (B-0117), rien à étiqueter.
        git(source, "update-ref", "refs/pull/3/head", "ancienne")
        outils._PULL_REQUESTS_RECUPEREES.clear()
        self.assertEqual(humain.commits_cites_seuls(self.projet, "ancienne"), [])
        # Une étiquette aussi.
        git(self.clone, "update-ref", "-d", "refs/socle/pull/3")
        git(self.clone, "tag", f"cite/{sha}", sha)
        outils._PULL_REQUESTS_RECUPEREES.add(str(self.clone.resolve()))
        self.assertEqual(humain.commits_cites_seuls(self.projet, "ancienne"), [])

    def test_une_branche_inactive_que_l_origine_n_a_plus_ne_se_dit_que_pour_un_commit_cite_qu_elle_seule_garde(self):
        """La revue de L-0017 : une branche inactive supprimée sur l'origine ne
        se propose plus à examiner ; mais si sa référence, dans ce clone, garde
        seule un commit que la mémoire cite, l'état dit encore de l'étiqueter,
        sans quoi un `git fetch --prune` le perdrait (B-0116)."""
        from socle import utils as outils

        source = self.dossier / "source"
        git(source, "switch", "-q", "-c", "abandon", "main")
        (source / "g").write_text("vieux")
        git(source, "add", "g")
        vieux = "2026-01-01T12:00:00"
        subprocess.run(["git", "commit", "-qm", "vieux"], cwd=source, check=True, capture_output=True,
                       env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                            "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(source),
                            "GIT_COMMITTER_DATE": vieux, "GIT_AUTHOR_DATE": vieux})
        sha = git(source, "rev-parse", "--short=7", "HEAD").strip()
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        (self.clone / "memory").mkdir()
        self.assertTrue(any("`abandon`" in e.quoi for e in humain.a_faire(self.projet)))
        git(source, "branch", "-D", "abandon")
        # Ni la mémoire ne cite son commit : elle ne se dit plus du tout.
        self.assertEqual([b for b, _, _ in humain.branches_inactives(self.projet)], ["abandon"])
        self.assertFalse(any("`abandon`" in e.quoi for e in humain.a_faire(self.projet)))
        # La mémoire le cite : l'étiqueter d'abord, depuis ce clone.
        journal = self.clone / "memory/journal/2026-01.md"
        journal.parent.mkdir(parents=True)
        journal.write_text("<!-- socle: couche=journal zone=publique -->\n# Journal\n\n"
                           f"## J-2026-01-01-A — Essai\n\n> ref : commit:{sha}\n\nTexte.\n")
        outils._PULL_REQUESTS_RECUPEREES.clear()
        quoi = [e.quoi for e in humain.a_faire(self.projet) if "`abandon`" in e.quoi]
        self.assertEqual(len(quoi), 1, quoi)
        self.assertTrue(quoi[0].startswith(f"étiqueter {sha}, que la mémoire cite"), quoi[0])
        self.assertIn("que l'origine n'a plus", quoi[0])
        self.assertIn(outils.etiqueter([sha]), quoi[0])

    def entree(self, meta: str, statut: str = "ouvert", ident: str = "T-0001"):
        p = self.clone / f"memory/backlog/{ident}-essai.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"<!-- socle: couche=backlog zone=publique -->\n# {ident} — Garder l'essai\n\n"
                     f"> statut : {statut} · origine : fichier:f{meta}\n", encoding="utf-8")

    def inactive(self, nom: str) -> str:
        """Une branche non fusionnée, vieille d'un mois au moins ; son commit."""
        source = self.dossier / "source"
        git(source, "switch", "-q", "-c", nom, "main")
        fichier = nom.replace("/", "-")
        (source / fichier).write_text("vieux")
        git(source, "add", fichier)
        vieux = "2026-01-01T12:00:00"
        subprocess.run(["git", "commit", "-qm", "vieux"], cwd=source, check=True, capture_output=True,
                       env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                            "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(source),
                            "GIT_COMMITTER_DATE": vieux, "GIT_AUTHOR_DATE": vieux})
        sha = git(source, "rev-parse", "--short=7", "HEAD").strip()
        git(source, "switch", "-q", "main")
        git(self.clone, "fetch", "-q", "origin")
        return sha

    def branches_dites(self, *noms: str) -> tuple[list[str], dict[str, list[str]]]:
        """Parmi `noms`, celles que ce qui revient à l'humain cite, et celles
        que le backlog garde."""
        tenues: dict[str, list[str]] = {}
        quoi = [e.quoi for e in humain.a_faire(self.projet, None, None, tenues)]
        return [n for n in noms if any(f"branche distante `{n}`" in q for q in quoi)], tenues

    def test_une_branche_que_le_backlog_garde_ne_revient_pas_a_l_humain(self):
        """T-0408 (B-0538, l'issue 220 de chess) : une branche que l'agent
        garde, et dont le backlog dit pourquoi, était redonnée à l'humain à
        chaque démarrage."""
        self.inactive("proto/essai")
        self.inactive("proto/essai-2")
        noms = ("fusionnee", "proto/essai", "proto/essai-2")
        self.entree("")
        self.assertEqual(self.branches_dites(*noms), (list(noms), {}))
        # Nommées par une entrée ouverte, elles ne reviennent plus, inactive
        # comme contenue ; le nom est exact, et `origin/` se retire.
        self.entree(" · branche : `proto/essai`, origin/fusionnee, jamais-poussee")
        gardees = {"fusionnee": ["T-0001"], "proto/essai": ["T-0001"]}
        self.assertEqual(self.branches_dites(*noms), (["proto/essai-2"], gardees))
        # Le rappel de fin de tour ne la dit pas non plus.
        self.assertNotIn("`proto/essai`", "\n".join(humain.texte(humain.a_faire(self.projet))))
        # Un motif ne garde rien.
        self.entree(" · branche : proto/*")
        self.assertEqual(self.branches_dites(*noms), (list(noms), {}))
        # Bloquée ou en cours, l'entrée est encore ouverte ; close, elle rend
        # ses branches.
        for statut in ("en cours", "bloqué"):
            self.entree(" · branche : proto/essai", statut)
            self.assertEqual(self.branches_dites("proto/essai")[0], [], statut)
        for statut in ("fait", "abandonné"):
            self.entree(" · branche : proto/essai", statut)
            self.assertEqual(self.branches_dites("proto/essai"), (["proto/essai"], {}), statut)

    def test_le_backlog_garde_une_branche_de_quelque_liste_qu_elle_vienne(self):
        """La revue de L-0128 : contenue dans la branche de travail, au contenu
        déjà dans la branche par défaut, ou gardée par la politique hors des
        chemins tiers, elle ne revient pas non plus à l'humain."""
        self.inactive("proto/essai")
        for liste, valeur in (("branches_contenues_dans_le_travail", [("proto/essai", "origin/travail")]),
                              ("branches_au_contenu_dans_le_defaut", ["proto/essai"]),
                              ("branches_gardees_a_supprimer", ["proto/essai"])):
            with self.subTest(liste=liste), unittest.mock.patch.object(humain, liste, return_value=valeur):
                self.entree("")
                self.assertEqual(self.branches_dites("proto/essai")[0], ["proto/essai"])
                self.entree(" · branche : proto/essai")
                self.assertEqual(self.branches_dites("proto/essai")[0], [])

    def test_une_branche_gardee_par_deux_entrees_attend_les_deux(self):
        self.inactive("proto/essai")
        self.entree(" · branche : proto/essai")
        self.entree(" · branche : proto/essai", ident="T-0002")
        self.assertEqual(self.branches_dites("proto/essai"), ([], {"proto/essai": ["T-0001", "T-0002"]}))
        self.entree(" · branche : proto/essai", "fait")
        self.assertEqual(self.branches_dites("proto/essai"), ([], {"proto/essai": ["T-0002"]}))

    def test_une_branche_inactive_dit_comment_la_garder(self):
        """L'agent l'apprend là où la branche revient, dans les deux
        langues, qu'elle garde ou non un commit cité."""
        from socle import messages, utils as outils

        sha = self.inactive("proto/essai")
        self.entree("")

        def dite() -> str:
            quoi = [e.quoi for e in humain.a_faire(self.projet) if "`proto/essai`" in e.quoi]
            self.assertEqual(len(quoi), 1, quoi)
            return quoi[0]
        self.assertIn("(`branche : proto/essai`), et elle ne revient plus tant que l'entrée est ouverte", dite())
        with messages.dans("en"):
            self.assertIn("(`branch : proto/essai`), and it does not come back while the entry is open", dite())
        self.entree(f" · ref : commit:{sha}")
        outils._PULL_REQUESTS_RECUPEREES.clear()
        self.assertIn(outils.etiqueter([sha]), dite())
        self.assertIn("(`branche : proto/essai`)", dite())

    def test_une_branche_gardee_que_l_origine_n_a_plus_dit_encore_d_etiqueter_son_commit_cite(self):
        """ADR-0195, point 6 : la garder ne sauve pas un commit que seule la
        référence de ce clone tient encore."""
        from socle import utils as outils

        sha = self.inactive("proto/essai")
        self.entree(f" · ref : commit:{sha} · branche : proto/essai")
        outils._PULL_REQUESTS_RECUPEREES.clear()
        self.assertEqual(self.branches_dites("proto/essai")[0], [])
        git(self.dossier / "source", "branch", "-D", "proto/essai")
        quoi = [e.quoi for e in humain.a_faire(self.projet) if "`proto/essai`" in e.quoi]
        self.assertEqual(len(quoi), 1, quoi)
        self.assertTrue(quoi[0].startswith(f"étiqueter {sha}, que la mémoire cite"), quoi[0])

    def test_une_action_humaine_vient_avec_le_lien_de_son_sujet(self):
        # ADR-0025 : le mode d'emploi d'une action humaine (commandes,
        # résultats attendus) vit dans son sujet, que l'état donne par son lien.
        sujet = self.clone / "memory/backlog/B-0001-entrainer-le-reseau.md"
        sujet.parent.mkdir(parents=True)
        sujet.write_text("<!-- socle: couche=backlog zone=publique -->\n# B-0001 — Entraîner le réseau\n\n"
                         "> statut : ouvert · origine : fichier:f · pour : humain\n")
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-qm", "sujet")
        git(self.clone, "push", "-q", "-u", "origin", "travail")
        self.projet.politique = {"human": {"repo_url": "https://github.com/essai/calc"}}
        actions = [e for e in humain.a_faire(self.projet) if e.quoi.startswith("B-0001")]
        self.assertEqual([e.quoi for e in actions], ["B-0001 — Entraîner le réseau"])
        self.assertTrue(actions[0].lien.startswith("https://github.com/essai/calc/blob/"), actions[0].lien)
        self.assertIn("/memory/backlog/B-0001-entrainer-le-reseau.md", actions[0].lien)

    def test_une_action_qui_attend_encore_ne_revient_pas_a_l_humain(self):
        """T-0395 (B-0527) : chez chess, copier des données qu'une séance
        d'entraînement lisait encore était redonné à Théo à chaque récap."""
        def poser(ident: str, titre: str, meta: str, statut: str = "ouvert"):
            p = self.clone / f"memory/backlog/{ident}-essai.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"<!-- socle: couche=backlog zone=publique -->\n# {ident} — {titre}\n\n"
                         f"> statut : {statut} · origine : fichier:f{meta}\n")

        def lire() -> tuple[list[str], dict[str, tuple[str, ...]]]:
            plus_tard: list[humain.Element] = []
            res = [e.quoi[:6] for e in humain.a_faire(self.projet, None, plus_tard) if e.quoi[1:2] == "-"]
            # Sans la liste, comme au rappel de fin de tour : rien de plus.
            self.assertEqual(res, [e.quoi[:6] for e in humain.a_faire(self.projet) if e.quoi[1:2] == "-"])
            return res, {e.quoi[:6]: e.attend for e in plus_tard}

        demandes = self.clone / "memory/requests"
        demandes.mkdir(parents=True)
        (demandes / "D-0001-essai.md").write_text("<!-- socle: couche=demandes zone=publique -->\n"
                                                  "# D-0001 — Une question\n\n> date : 2026-12-24\n")
        poser("B-0001", "Le réseau", "")
        poser("B-0002", "Le disque", " · après : B-0001")
        poser("T-0107", "Entraîner", " · besoin : B-0001")
        poser("T-0108", "Copier les données", " · besoin : B-0001 · pour : humain · après : T-0107")
        poser("T-0109", "Payer le disque", " · besoin : B-0001 · pour : humain · après : D-0001")
        poser("T-0110", "Brancher le disque", " · besoin : B-0002 · pour : humain")
        poser("T-0111", "Ouvrir le compte", " · besoin : B-0001 · pour : humain")
        # Ce qu'attend son besoin compte aussi, comme pour une tâche prête.
        attendu = {"T-0108": ("T-0107",), "T-0109": ("D-0001",), "T-0110": ("B-0001",)}
        self.assertEqual(lire(), (["D-0001", "T-0111"], attendu))
        poser("T-0107", "Entraîner", " · besoin : B-0001 · ref : fichier:f", "fait")
        attendu.pop("T-0108")
        self.assertEqual(lire(), (["D-0001", "T-0108", "T-0111"], attendu))


FAUX_GH = """#!/usr/bin/env python3
import os, sys
if sys.argv[1] != "api":
    print("[]")  # `gh run list` : aucune exécution
else:
    chemin = sys.argv[2]
    print(os.environ["FAUX_REGLES" if "/rules/branches/" in chemin else
                     "FAUX_PROTECTION" if chemin.endswith("/protection") else "FAUX_BRANCHE"])
"""
CI = "Socle — verify, contrôles, auto-test"


class TestCiExigee(unittest.TestCase):
    """B-0044, L2 (R1) : la garantie « seule la CI est incontournable » tient
    à une règle de GitHub que rien ne vérifiait. Ce dépôt l'a montré : sa
    branche se dit protégée (`protected`) alors que la protection classique
    n'exige rien ; c'est un ensemble de règles qui exige la CI."""

    def setUp(self):
        from socle import state as etat

        self.etat = etat
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-protection-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        (self.racine / ".github/workflows").mkdir(parents=True)
        (self.racine / ".github/workflows/socle.yml").write_text(f"jobs:\n  socle:\n    name: {CI}\n")
        (self.racine / "memory").mkdir()
        git(self.racine, "init", "-q", "-b", "main")
        git(self.racine, "commit", "-q", "--allow-empty", "-m", "un")
        self.projet = config.Projet(racine=self.racine)
        self.projet.politique = {"human": {"repo_url": "https://github.com/o/r"}}
        outils_gh = self.dossier / "bin"
        outils_gh.mkdir()
        (outils_gh / "gh").write_text(FAUX_GH)
        (outils_gh / "gh").chmod(0o755)
        self.enterContext(unittest.mock.patch.dict(os.environ, {"PATH": f"{outils_gh}{os.pathsep}{os.environ['PATH']}"}))

    def repondre(self, regles, protection=None):
        os.environ["FAUX_REGLES"] = json.dumps(regles)
        os.environ["FAUX_BRANCHE"] = json.dumps({"protected": True, "protection": protection or {
            "enabled": False, "required_status_checks": {"enforcement_level": "off", "contexts": [], "checks": []}}})

    def test_un_ensemble_de_regles_qui_exige_la_ci(self):
        self.repondre([{"type": "required_status_checks",
                        "parameters": {"required_status_checks": [{"context": CI}]}}])
        exigee, detail = self.etat.ci_exigee(self.projet)
        self.assertTrue(exigee)
        self.assertEqual(detail, "main ; revue des propriétaires du code non exigée")

    def test_marquee_protegee_sans_ci_exigee(self):
        self.repondre([{"type": "deletion"}])
        self.assertEqual(self.etat.ci_exigee(self.projet)[0], False)
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn("branche  : main — CI du socle NON exigée", texte)
        self.assertIn("action : protéger la branche `main`", texte)
        self.assertIn("https://github.com/o/r/settings/rules", texte)

    def test_le_push_force_et_la_suppression_de_la_branche(self):
        """B-0317 : hors du hook de l'agent, seul l'ensemble de règles de
        GitHub refuse un push forcé sur la branche par défaut, ou sa
        suppression ; l'état ne le lisait pas."""
        ci = {"type": "required_status_checks", "parameters": {"required_status_checks": [{"context": CI}]}}
        self.repondre([ci])
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn("branche  : main — CI du socle exigée avant fusion ; revue des propriétaires du code non "
                      "exigée ; push forcé PERMIS ; suppression PERMISE", texte)
        self.assertIn("action : faire refuser par GitHub le push forcé et la suppression de la branche `main` : "
                      "cocher « Block force pushes » et « Restrict deletions »", texte)
        self.repondre([ci, {"type": "deletion"}])
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn("push forcé PERMIS ; suppression refusée", texte)
        self.assertIn("action : faire refuser par GitHub le push forcé de la branche `main` : cocher « Block force "
                      "pushes » dans", texte)
        self.repondre([ci, {"type": "deletion"}, {"type": "non_fast_forward"}])
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn("push forcé refusé ; suppression refusée", texte)
        self.assertNotIn("faire refuser par GitHub", texte)

    def test_une_protection_classique_se_lit_dans_son_detail(self):
        """Une protection classique refuse le push forcé et la suppression
        sauf si on les y permet, ce que seul son détail dit."""
        self.repondre([], {"enabled": True, "required_status_checks": {
            "enforcement_level": "non_admins", "contexts": [CI], "checks": []}})
        p = self.etat.protection(self.projet)[0]
        self.assertEqual((p["push_force"], p["suppression"]), (None, None))
        self.assertNotIn("faire refuser par GitHub", self.etat.calculer(self.projet, contenus=False))
        os.environ["FAUX_PROTECTION"] = json.dumps({"allow_force_pushes": {"enabled": True},
                                                    "allow_deletions": {"enabled": False}})
        p = self.etat.protection(self.projet)[0]
        self.assertEqual((p["push_force"], p["suppression"]), (False, True))

    def test_une_protection_classique_qui_exige_la_ci(self):
        self.repondre([], {"enabled": True, "required_status_checks": {
            "enforcement_level": "non_admins", "contexts": [CI], "checks": []}})
        self.assertTrue(self.etat.ci_exigee(self.projet)[0])

    def test_sans_github_on_ne_sait_pas(self):
        self.projet.politique = {}
        self.assertEqual(self.etat.ci_exigee(self.projet), (None, "dépôt hors de GitHub"))
        self.assertIsNone(self.etat.page_protection(self.projet))
        self.assertEqual(self.etat.nom_de_la_ci(self.projet), CI)



FAUX_GH_EXECUTIONS = """#!/usr/bin/env python3
import json, os, sys
executions = json.loads(os.environ["FAUX_EXECUTIONS"])
args = sys.argv[1:]
if args[:2] != ["run", "list"]:
    sys.exit(1)
if "--commit" in args:
    print(json.dumps(executions.get(args[args.index("--commit") + 1], [])))
else:
    # Par la branche : sa dernière exécution, celle d'un commit d'avant.
    print(json.dumps([r for rs in executions.values() for r in rs][:1]))
"""


def execution(nom, sha, conclusion, status="completed"):
    return {"workflowName": nom, "status": status, "conclusion": conclusion, "headSha": sha}


class TestLigneCi(unittest.TestCase):
    """B-0334 : après la fusion, la branche repartie de la branche par défaut
    a pour tête le commit de fusion ; la ligne « CI » disait encore la
    dernière exécution de la branche, celle de l'ancienne tête, et une
    boucle qui attendait `success sur <tête>` n'aboutissait jamais."""

    def setUp(self):
        from socle import state as etat

        self.etat = etat
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-ligne-ci-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        (self.racine / "memory").mkdir(parents=True)
        git(self.racine, "init", "-q", "-b", "travail")
        git(self.racine, "commit", "-q", "--allow-empty", "-m", "ancienne tête")
        self.ancienne = git(self.racine, "rev-parse", "HEAD").strip()
        git(self.racine, "commit", "-q", "--allow-empty", "-m", "fusion")
        self.tete = git(self.racine, "rev-parse", "HEAD").strip()
        self.projet = config.Projet(racine=self.racine)
        outils_gh = self.dossier / "bin"
        outils_gh.mkdir()
        (outils_gh / "gh").write_text(FAUX_GH_EXECUTIONS)
        (outils_gh / "gh").chmod(0o755)
        self.enterContext(unittest.mock.patch.dict(os.environ, {"PATH": f"{outils_gh}{os.pathsep}{os.environ['PATH']}"}))
        self.executions({self.ancienne: [execution("Socle", self.ancienne, "success")]})

    def executions(self, par_commit):
        os.environ["FAUX_EXECUTIONS"] = json.dumps(par_commit)

    def test_un_commit_de_tete_sans_execution_ne_dit_pas_celle_d_un_autre(self):
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn(f"CI       : aucune exécution sur {self.tete[:7]}, le commit de tête", texte)
        self.assertNotIn(f"sur {self.ancienne[:7]}", texte)

    def test_un_commit_de_tete_qui_a_son_execution(self):
        self.executions({self.ancienne: [execution("Socle", self.ancienne, "failure")],
                         self.tete: [execution("Socle", self.tete, "success")]})
        texte = self.etat.calculer(self.projet, contenus=False)
        self.assertIn(f"CI       : Socle : success sur {self.tete[:7]}", texte)

    def test_plusieurs_executions_disent_la_pire(self):
        """La fusion lance la CI et la distribution sur le même commit :
        `success` ne se dit qu'une fois toutes réussies."""
        socle = execution("Socle", self.tete, "success")
        cas = [([socle, execution("distribution", self.tete, "", "in_progress")], "distribution : in_progress"),
               ([socle, execution("distribution", self.tete, "failure")], "distribution : failure"),
               ([execution("distribution", self.tete, "skipped"), socle], "Socle : success"),
               ([socle, execution("distribution", self.tete, "success")], ": success")]
        for executions, attendu in cas:
            self.executions({self.tete: executions})
            self.assertEqual(self.etat._ligne_ci(self.racine, self.tete).split(" sur ")[0][-len(attendu):], attendu,
                             executions)

    def test_gh_en_erreur(self):
        os.environ["FAUX_EXECUTIONS"] = "illisible"
        self.assertEqual(self.etat._ligne_ci(self.racine, self.tete), "non disponible (gh non authentifié, ou en erreur)")

class TestDernierMessage(unittest.TestCase):
    def ecrire(self, objets):
        p = Path(tempfile.mkdtemp()) / "t.jsonl"
        p.write_text("\n".join(json.dumps(o) for o in objets) + "\n")
        return p

    def test_dernier_texte_de_l_agent(self):
        p = self.ecrire([
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "ancien"}]}},
            {"type": "user", "message": {"content": [{"type": "tool_result", "content": "x"}]}},
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash"}]}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "Fait.\n\nPour toi : rien.\nEnsuite : B-0001."}]}},
        ])
        message = humain.dernier_message(p)
        self.assertEqual(message, "Fait.\n\nPour toi : rien.\nEnsuite : B-0001.")
        self.assertEqual(humain.recap_manquant(config.Projet(racine=Path(".")), message), [])

    def test_sans_recap(self):
        manque = humain.recap_manquant(config.Projet(racine=Path(".")), "Fait. Rien à signaler pour toi.")
        self.assertEqual(manque, ["Pour toi :", "Ensuite :"])

    def test_recap_en_gras(self):
        # Relevé de la passe de recul, E : « **Pour toi** : » n'était pas reconnu.
        message = "Fait.\n\n**Pour toi** : rien.\n__Ensuite__ : B-0001."
        self.assertEqual(humain.recap_manquant(config.Projet(racine=Path(".")), message), [])

    # Le compact de `socle roadmap`, que le récap de la clôture d'un lot
    # colle dans un bloc de code, finit par sa propre ligne « Ensuite : ».
    COMPACT = ("JA-0005  Fini avant les nouvelles fonctions        1/11 besoins clos\n"
               " ▶ L-0013  Structure du backlog, chantier en rond  2/3   en cours\n"
               "Hors lot : 4 besoins sans tâche · 1 bloqué (B-0179)\n"
               "Ensuite : JA-0002 Le pilote équipé (B-0126) · puis B-0055, B-0101")

    def test_une_ligne_du_recap_dans_un_bloc_de_code_ne_compte_pas(self):
        """ADR-0089 (L-0016, passe 1 de la revue) : la ligne « Ensuite : »
        d'une sortie collée dans un bloc de code remplissait le contrôle,
        et un récap sans la sienne passait."""
        projet = config.Projet(racine=Path("."))
        for cloture, fin in (("```", "```"), ("```text", "```"), ("~~~", "~~~"), ("````markdown", "`````")):
            message = f"Lot clos.\n\n{cloture}\n{self.COMPACT}\n{fin}\n\nPour toi : rien."
            with self.subTest(cloture=cloture):
                self.assertEqual(humain.recap_manquant(projet, message), ["Ensuite :"])
        # Les deux lignes, toutes deux dans un bloc : aucune ne compte.
        self.assertEqual(humain.recap_manquant(projet, "Fait.\n\n```\nPour toi : rien.\nEnsuite : rien.\n```"),
                         ["Pour toi :", "Ensuite :"])

    def test_un_bloc_jamais_ferme_court_jusqu_a_la_fin_du_message(self):
        projet = config.Projet(racine=Path("."))
        ouvert = f"Lot clos.\n\nPour toi : rien.\n\n```text\n{self.COMPACT}\n\nEnsuite : L-0017."
        self.assertEqual(humain.recap_manquant(projet, ouvert), ["Ensuite :"])
        # Une clôture d'un autre caractère, ou plus courte, ne le ferme pas.
        for interieur, cloture in (("```", "~~~"), ("~~~", "```"), ("``", "```"), ("```", "````")):
            message = f"Fait.\n\n{cloture}\n{interieur}\nPour toi : rien.\nEnsuite : rien.\n"
            with self.subTest(interieur=interieur, cloture=cloture):
                self.assertEqual(humain.recap_manquant(projet, message), ["Pour toi :", "Ensuite :"])
        # Une clôture d'accents graves ne porte pas d'autre accent grave : ```a``` est du code en ligne.
        self.assertEqual(humain.recap_manquant(projet, "Fait.\n```a```\nPour toi : rien.\nEnsuite : rien."), [])

    def test_les_deux_lignes_en_texte_avec_un_compact_colle_dans_un_bloc(self):
        projet = config.Projet(racine=Path("."))
        message = (f"Lot clos.\n\n```text\n{self.COMPACT}\n```\n\n  ~~~~\n  sortie\n  ~~~~~\n\n"
                   "Pour toi : rien.\n> Ensuite : L-0017.")
        self.assertEqual(humain.recap_manquant(projet, message), [])

    def test_les_motifs_de_la_politique_ne_se_cherchent_pas_dans_un_bloc_non_plus(self):
        projet = config.Projet(racine=Path("."), politique={"human": {"recap_markers": {
            "Bilan :": r"(?im)^\s*bilan\s*:", "Après :": r"(?im)^\s*après\s*:"}}})
        message = "Fait.\n\nBilan : rien.\n\n~~~\nAprès : la suite.\n~~~"
        self.assertEqual(humain.recap_manquant(projet, message), ["Après :"])
        self.assertEqual(humain.recap_manquant(projet, message.replace("~~~\n", "")), [])

    def test_transcript_illisible(self):
        self.assertIsNone(humain.dernier_message(Path("/inexistant/t.jsonl")))


if __name__ == "__main__":
    unittest.main()


class TestSpecificationsNonSoumises(unittest.TestCase):
    """D-0066 : le pilote avait écrit le code de deux spécifications que
    l'humain n'avait jamais vues. Une spécification déclarée qu'aucune
    demande ne soumet, ni en attente ni approuvée, revient à l'humain."""

    def test_une_specification_qu_aucune_demande_ne_soumet_se_signale(self):
        import types

        dossier = Path(tempfile.mkdtemp(prefix="socle-specs-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        git(dossier, "init", "-q", "-b", "main")
        (dossier / "docs/specs").mkdir(parents=True)
        for nom in ("approuvee", "en-attente", "refusee", "jamais"):
            (dossier / f"docs/specs/{nom}.md").write_text("# Spécification\n")
        git(dossier, "add", "-A")

        def projet(motifs):
            return types.SimpleNamespace(racine=dossier, gf=lambda *cles, defaut=None:
                                         motifs if cles == ("specs", "paths") else defaut)

        demandes = [
            types.SimpleNamespace(texte="Approuver `docs/specs/approuvee.md`.", reponse={"reponse": "valider"}),
            types.SimpleNamespace(texte="Approuver `docs/specs/en-attente.md`.", reponse=None),
            types.SimpleNamespace(texte="Approuver `docs/specs/refusee.md`.", reponse={"reponse": "reject"}),
        ]
        self.assertEqual(sorted(humain.specifications_non_soumises(projet(["docs/specs/*.md"]), demandes)),
                         ["docs/specs/jamais.md", "docs/specs/refusee.md"])
        # Sans spécification déclarée, rien ne se signale.
        self.assertEqual(humain.specifications_non_soumises(projet(None), demandes), [])
