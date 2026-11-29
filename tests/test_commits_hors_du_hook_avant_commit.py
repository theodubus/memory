"""B-0387, ADR-0121 : un commit d'agent que le hook avant commit n'a pas vu
passer (`git revert`, `git cherry-pick`, `git merge`) se juge dans
prepare-commit-msg, comme le hook avant commit l'aurait jugé, et son message
comme commit-msg."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from socle import config, hooks, installer as installeur, verification

# Chaque cas fait tirer de vrais hooks git, qui lancent les contrôles
# rapides : trop long pour une étape rapide, la CI le joue à chaque push.
ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))

MOTEUR = Path(__file__).resolve().parent.parent / "engine"

LANCEUR = ".socle/" + "socle"  # en morceaux : ce fichier ne lance rien

SESSION = "session-essai"

# Un fait mesuré sans preuve : `memoire.preuves`, un contrôle rapide de
# l'étage git, le refuse.
FAUX = "\n## F-0001 — Un fait sans preuve\n\n> statut : mesuré\n"


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestCommitsQueLeHookAvantCommitNAPasVus(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.modele = Path(tempfile.mkdtemp(prefix="socle-hors-pre-commit-"))
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=cls.modele, check=True)
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(cls.modele, "python", "@essai", source=MOTEUR)
        hooks.installer_hooks_git(cls.modele)
        cls._git(cls.modele, "add", "-A")
        cls._git(cls.modele, "commit", "-q", "-m", "Projet d'essai", hooks_git=False)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.modele, ignore_errors=True)

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-hors-pre-commit-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        shutil.copytree(self.modele, self.racine, dirs_exist_ok=True)
        self.canonique = self.racine / "memory/canonical.md"
        hooks.tracer(self.racine, "SessionStart", SESSION, "startup")
        # Une branche de travail : sa base est le projet d'essai, sur `main`.
        self.git("checkout", "-q", "-b", "travail")

    @staticmethod
    def _git(racine, *args, agent=False, hooks_git=True, check=True):
        env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
        env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                    "GIT_COMMITTER_EMAIL": "t@t", "GIT_EDITOR": "true"})
        if agent:
            env.update({"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": SESSION})
        options = [] if hooks_git else ["-c", "core.hooksPath=/dev/null"]
        r = subprocess.run(["git", *options, *args], cwd=racine, capture_output=True, text=True, env=env)
        if check and r.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} : {r.stdout}{r.stderr}")
        return r

    def git(self, *args, **options):
        return self._git(self.racine, *args, **options)

    def commande(self):
        """Une commande de l'agent : son filtre vient de passer."""
        hooks.tracer(self.racine, "PreToolUse", SESSION, "Bash")

    def commit_sans_hooks(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message, hooks_git=False)

    def sujet(self, rev="HEAD"):
        return self.git("log", "-1", "--format=%s", rev).stdout.strip()

    def corriger(self):
        """Le fait sans preuve devient supposé : le défaut corrigé, le commit
        garde un changement."""
        self.canonique.write_text(self.canonique.read_text().replace("> statut : mesuré\n", "> statut : supposé\n"))
        self.git("add", "memory/canonical.md")

    def dernier_refus(self):
        return [l.split("\t") for l in config.lire_trace(self.racine) if "\tRefus\t" in l][-1]

    def test_un_revert_d_agent_se_juge_dans_prepare_commit_msg(self):
        """Le revert qui retire un défaut passe ; celui qui le ramène est
        refusé par `git_prepare_commit_msg`, qui juge comme `git_pre_commit`
        ; corrigé, `git commit` le reprend."""
        self.canonique.write_text(self.canonique.read_text() + FAUX)
        self.commit_sans_hooks("défaut")
        self.commande()
        self.git("revert", "--no-edit", "HEAD", agent=True)
        self.assertEqual(self.sujet(), 'Revert "défaut"')
        self.assertIn("Socle-Agent: claude-code", self.git("log", "-1", "--format=%B").stdout)

        self.commande()
        r = self.git("revert", "--no-edit", "HEAD", agent=True, check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("prepare-commit-msg l'a jugé comme lui", r.stderr)
        self.assertIn("memoire.preuves", r.stderr)
        self.assertEqual(self.sujet(), 'Revert "défaut"')
        refus = self.dernier_refus()
        self.assertEqual(refus[3].split(":", 1)[0], hooks.ETAGE_PREPARE)
        self.assertIn("memoire.preuves", refus[3])

        self.corriger()
        self.commande()
        self.git("commit", "-q", "--no-edit", agent=True)
        self.assertEqual(self.sujet(), 'Reapply "défaut"')

    def test_un_cherry_pick_d_agent_se_juge_dans_prepare_commit_msg(self):
        self.git("checkout", "-q", "-b", "autre", "main")
        self.canonique.write_text(self.canonique.read_text() + FAUX)
        self.commit_sans_hooks("défaut")
        self.git("checkout", "-q", "travail")
        self.commande()
        r = self.git("cherry-pick", "autre", agent=True, check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("prepare-commit-msg l'a jugé comme lui", r.stderr)
        self.assertIn("memoire.preuves", r.stderr)
        self.assertEqual(self.sujet(), "Projet d'essai")

        self.corriger()
        self.commande()
        self.git("cherry-pick", "--continue", agent=True)
        self.assertEqual(self.sujet(), "défaut")

    def test_un_second_commit_de_revert_dans_la_meme_commande_est_refuse(self):
        """La règle d'un commit par commande compte aussi le commit d'un
        revert : sans passage du filtre depuis le commit d'avant, refusé."""
        actif = self.racine / "memory/active.md"
        actif.write_text(actif.read_text() + "\nUn essai de plus.\n")
        self.git("add", "-A")
        self.commande()
        self.git("commit", "-q", "-m", "Un essai", agent=True)
        r = self.git("revert", "--no-edit", "HEAD", agent=True, check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("un second commit dans la même commande", r.stderr)
        self.assertEqual(self.sujet(), "Un essai")
        self.assertEqual(self.dernier_refus()[3], f"{hooks.ETAGE_PREPARE}:hooks.filtre")

    def test_un_revert_de_l_humain_ne_change_pas(self):
        """Hors d'une session d'agent, prepare-commit-msg ne juge rien :
        `--no-verify` reste le contournement de l'humain, que la CI rattrape."""
        self.canonique.write_text(self.canonique.read_text() + FAUX)
        self.commit_sans_hooks("défaut")
        self.git("revert", "--no-edit", "HEAD")
        self.git("revert", "--no-edit", "HEAD")
        self.assertEqual(self.sujet(), 'Reapply "défaut"')

    def test_un_commit_d_agent_n_est_juge_qu_une_fois(self):
        """Le hook avant commit note ce qu'il a accepté
        (`noter_le_jugement_avant_commit`) : prepare-commit-msg ne rejuge pas
        ce commit (`commit_a_juger`), et la note ne sert qu'une fois."""
        actif = self.racine / "memory/active.md"
        actif.write_text(actif.read_text() + "\nUn essai de plus.\n")
        self.git("add", "-A")
        self.commande()
        projet = config.Projet.charger(self.racine)
        message = self.racine / "MSG"
        message.write_text("Un essai\n")
        env = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": SESSION}
        with mock.patch.dict(os.environ, env), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(hooks.git_pre_commit(projet), 0)
            with mock.patch.object(hooks, "juger_avant_commit", return_value=0) as juge:
                self.assertEqual(hooks.git_prepare_commit_msg(projet, str(message), "message"), 0)
                juge.assert_not_called()
                self.assertTrue(hooks.commit_a_juger(self.racine))
                hooks.noter_le_jugement_avant_commit(self.racine)
                self.assertFalse(hooks.commit_a_juger(self.racine))
                self.assertTrue(hooks.commit_a_juger(self.racine))
                self.assertEqual(hooks.git_prepare_commit_msg(projet, str(message), "message"), 0)
                juge.assert_called_once_with(projet, hooks.ETAGE_PREPARE)

    def test_le_message_d_un_revert_d_agent_se_juge_comme_dans_commit_msg(self):
        """Une fuite de la mémoire privée dans le message d'un revert est
        refusée par `juger_le_message`, que `git_commit_msg` rend aussi ;
        celui d'une fusion (`MERGE_MSG`) est laissé à commit-msg, que git lance
        ensuite."""
        self.canonique.write_text(self.canonique.read_text() + "\nUne ligne.\n")
        self.commit_sans_hooks("Une ligne")
        self.git("revert", "--no-commit", "HEAD", hooks_git=False)
        projet = config.Projet.charger(self.racine)
        env = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": SESSION}
        for nom, attendu in (("COMMIT_EDITMSG", 1), ("MERGE_MSG", 0)):
            message = self.racine / ".git" / nom
            message.write_text('Revert "Une ligne"\n')
            with self.subTest(nom), mock.patch.dict(os.environ, env), \
                    mock.patch.object(hooks, "juger_avant_commit", return_value=0), \
                    mock.patch.object(hooks.prive, "mode", return_value="compagnon"), \
                    mock.patch.object(hooks, "_fuites_dans", return_value="terme privé dans le message"), \
                    contextlib.redirect_stderr(io.StringIO()) as sortie:
                self.assertEqual(hooks.git_prepare_commit_msg(projet, str(message), "message"), attendu)
                self.assertEqual("terme privé dans le message" in sortie.getvalue(), bool(attendu))
        self.assertEqual(self.dernier_refus()[3], f"{hooks.ETAGE_PREPARE}:fuite")
        with mock.patch.object(hooks.prive, "mode", return_value="compagnon"), \
                mock.patch.object(hooks, "_fuites_dans", return_value="terme privé"), \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(hooks.git_commit_msg(projet, str(self.racine / ".git/MERGE_MSG")), 1)
        self.assertEqual(self.dernier_refus()[3], "git-commit-msg:fuite")

    # Les commits de fusion (T-0237) : la branche par défaut est `origin/main`,
    # que `base_du_commit` lit.

    def origine(self):
        self.git("update-ref", "refs/remotes/origin/main", "main")

    def socle(self, *args):
        return subprocess.run(["python3", str(self.racine / LANCEUR), *args], cwd=self.racine, capture_output=True,
                              text=True, check=True).stdout

    def test_un_commit_de_fusion_d_agent_se_juge_dans_prepare_commit_msg(self):
        """`git merge` ne lance pas le hook avant commit : prepare-commit-msg
        juge le commit de fusion, et refuse le défaut que la fusion apporte ;
        corrigé, `git commit` conclut la fusion."""
        self.git("checkout", "-q", "-b", "autre", "main")
        self.canonique.write_text(self.canonique.read_text() + FAUX)
        self.commit_sans_hooks("défaut")
        self.git("checkout", "-q", "travail")
        self.origine()
        self.commande()
        r = self.git("merge", "--no-ff", "--no-edit", "autre", agent=True, check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("prepare-commit-msg l'a jugé comme lui", r.stderr)
        self.assertIn("memoire.preuves", r.stderr)
        self.assertEqual(self.sujet(), "Projet d'essai")
        self.corriger()
        self.commande()
        self.git("commit", "-q", "--no-edit", agent=True)
        self.assertEqual(self.git("rev-list", "--count", "--merges", "HEAD").stdout.strip(), "1")

    def test_la_fusion_de_la_branche_par_defaut_se_juge_contre_la_base_d_apres(self):
        """Une branche partie d'un `main` ancien fusionne le `main` actuel, qui
        cite une version d'un fait que seul son historique porte : contre la
        base d'avant la fusion, `memoire.lectures` la refusait à tort ; contre
        celle que donne `base_du_commit`, elle passe, et le commit de fusion
        de l'agent aussi."""
        from socle import context as contexte, utils as outils

        self.git("checkout", "-q", "main")
        self.canonique.write_text(self.canonique.read_text() + "\n## F-0001 — Un fait\n\n> statut : supposé\n")
        self.commit_sans_hooks("Un fait")
        version = self.socle("show", "F-0001").split()[1]  # `F-0001@xxxxxxxx`
        journal = self.racine / self.socle("new", "journal", "Le fait lu").split("\t")[-1].strip()
        journal.write_text(journal.read_text().replace("<ce qui s'est passé, avec ses références>",
                                                       f"> ref : {version}\n\nLe fait, lu."))
        self.commit_sans_hooks("Le fait lu")
        self.canonique.write_text(self.canonique.read_text().replace("— Un fait\n", "— Un fait précisé\n"))
        self.commit_sans_hooks("Le fait précisé")
        self.git("checkout", "-q", "travail")
        self.origine()
        self.git("merge", "-q", "--no-ff", "--no-commit", "main", hooks_git=False)

        projet = config.Projet.charger(self.racine)
        arbre = outils.arbre_de_l_index(self.racine)
        avant = outils.base_de_travail(self.racine)
        apres = hooks.base_du_commit(self.racine)
        self.assertEqual(avant, self.git("rev-parse", "travail").stdout.strip())
        self.assertEqual(apres, self.git("rev-parse", "main").stdout.strip())

        def juger(base):
            return contexte.executer(contexte.Contexte(projet, etage="git", base=base, tete=arbre, rapide=True))

        self.assertIn("memoire.lectures", juger(avant).controles_en_echec())
        self.assertTrue(juger(apres).reussi, juger(apres).controles_en_echec())

        self.commande()
        self.git("commit", "-q", "--no-edit", agent=True)
        self.assertEqual(self.git("rev-list", "--count", "--merges", "HEAD").stdout.strip(), "1")

    def test_un_commit_qu_aucun_hook_du_commit_n_a_juge_se_juge_au_push(self):
        """`git am` ne lance aucun des hooks du commit que le socle pose ; le
        hook avant envoi juge la plage qui part, et refuse le défaut que ce
        commit porte (ADR-0121, point 5)."""
        origine = self.racine.parent / (self.racine.name + "-origine.git")
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "--bare", str(origine)], check=True)
        self.git("remote", "add", "origin", str(origine))
        self.git("push", "-q", "origin", "main", hooks_git=False)
        self.git("fetch", "-q", "origin")
        self.git("checkout", "-q", "-b", "autre", "main")
        self.canonique.write_text(self.canonique.read_text() + FAUX)
        self.commit_sans_hooks("défaut")
        correctif = self.git("format-patch", "-1", "--stdout", "autre").stdout
        self.git("checkout", "-q", "travail")
        trace = len(config.lire_trace(self.racine))
        self.commande()
        r = subprocess.run(["git", "am", "-q"], cwd=self.racine, input=correctif, capture_output=True, text=True,
                           env={**{k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")},
                                "CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": SESSION, "GIT_COMMITTER_NAME": "t",
                                "GIT_COMMITTER_EMAIL": "t@t"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.sujet(), "défaut")
        self.assertFalse([l for l in config.lire_trace(self.racine)[trace:] if "\tgit-" in l])
        self.commande()
        r = self.git("push", "-q", "origin", "travail", agent=True, check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("memoire.preuves", r.stdout + r.stderr)

    def test_un_rebase_d_agent_de_plusieurs_commits_passe_et_se_juge_au_push(self):
        """`git rebase` lance prepare-commit-msg à chaque commit qu'il rejoue,
        sans le hook avant commit : prepare-commit-msg ne juge rien pendant un
        rebase (`rebase_en_cours`), que le push juge, sans quoi le deuxième
        commit rejoué serait refusé comme un second commit de la même
        commande (la revue de L-0061)."""
        actif = self.racine / "memory/active.md"
        for i in range(3):
            actif.write_text(actif.read_text() + f"\nUn essai, le {i}.\n")
            self.git("add", "-A")
            self.commande()
            self.git("commit", "-q", "-m", f"Essai {i}", agent=True)
        self.git("checkout", "-q", "main")
        (self.racine / "docs").mkdir(exist_ok=True)
        self.canonique.write_text(self.canonique.read_text() + "\n## F-0001 — Un fait\n\n> statut : supposé\n")
        self.commit_sans_hooks("main avance")
        self.git("checkout", "-q", "travail")
        self.origine()
        self.assertFalse(hooks.rebase_en_cours(self.racine))
        self.commande()
        r = self.git("rebase", "main", agent=True, check=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.git("rev-list", "--count", "main..travail").stdout.strip(), "3")
        self.assertEqual(self.sujet(), "Essai 2")

    def test_hors_d_une_fusion_la_base_est_celle_de_la_branche(self):
        from socle import utils as outils

        self.origine()
        self.assertEqual(hooks.base_du_commit(self.racine), outils.base_de_travail(self.racine))


if __name__ == "__main__":
    unittest.main()
