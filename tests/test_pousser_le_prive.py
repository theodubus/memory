"""T-0370 (B-0513, D-0358) : l'agent pousse seul la branche principale du
dépôt privé de la mémoire, sous chaque forme de la commande ; la même vers le
dépôt public, et tout push forcé, restent refusés."""

import os
import unittest
import unittest.mock

from socle import commands as commandes, config, hooks
from tests.test_prive import Compagnon, P, git

PRIVE = "memory/private"


class TestPousserLePrive(Compagnon):
    def setUp(self):
        super().setUp()
        for clone, nom in ((self.racine, "projet"), (self.prive, "projet-memoire")):
            distant = self.dossier / "moi" / f"{nom}.git"
            distant.mkdir(parents=True)
            git(distant, "init", "-q", "--bare", "-b", "main")
            git(clone, "remote", "add", "origin", str(distant))
            git(clone, "push", "-q", "-u", "origin", "main")
        git(self.racine, "checkout", "-q", "-b", "travail")
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.enterContext(unittest.mock.patch.dict(os.environ, env, clear=True))
        self.projet = config.Projet.charger(self.racine)

    def refus(self, cmd: str, cwd: str | None = None) -> str | None:
        return hooks.refus_bash(self.projet, cmd, cwd)

    def test_la_branche_principale_du_prive_passe_sous_chaque_forme(self):
        for cmd in (f"git -C {PRIVE} push origin main",
                    f"git -C {self.prive} push origin main",
                    f"git -C {PRIVE} push",
                    f"git -C {PRIVE} push -u origin main",
                    f"git -C {PRIVE} push origin HEAD",
                    f"git -C {PRIVE} push origin HEAD:main",
                    f"git -C {PRIVE} push origin {self.sha[:12]}:refs/heads/main",
                    "git -C memory -C private push origin main",
                    f"cd {PRIVE} && git push origin main",
                    f"cd {PRIVE} && git push",
                    f"cd {self.prive} && git add -A && git commit -m essai && git push origin main",
                    f"(cd {PRIVE}; git push origin main)",
                    f'D={PRIVE}; git -C "$D" push origin main',
                    f'B=main; git -C {PRIVE} push origin "$B"'):
            with self.subTest(cmd):
                self.assertIsNone(self.refus(cmd))
        for cwd in (str(self.prive), PRIVE):
            for cmd in ("git push origin main", "git push", "git push origin HEAD:main"):
                with self.subTest(cmd, cwd=cwd):
                    self.assertIsNone(self.refus(cmd, cwd))

    def test_la_meme_vers_le_depot_public_reste_refusee(self):
        public = str(self.dossier / "moi" / "projet.git")
        git(self.prive, "remote", "add", "public", public)
        for cmd, cwd in (("git push origin main", None),
                         ("git push origin HEAD:main", None),
                         ("git -C . push origin main", None),
                         (f"cd {PRIVE} && cd ../.. && git push origin main", None),
                         (f"cd {PRIVE}; git -C ../.. push origin main", None),
                         ("git -C ../.. push origin main", str(self.prive)),
                         ("cd ../.. && git push origin main", str(self.prive)),
                         # Du clone privé, mais vers le dépôt public.
                         (f"git -C {PRIVE} push public main", None),
                         (f"git -C {PRIVE} push {public} main", None),
                         (f"git -C {PRIVE} push --repo={public} origin main", None),
                         # Un autre dépôt que celui du dossier.
                         (f"git -C {PRIVE} --git-dir={self.racine}/.git push origin main", None),
                         (f"git -c remote.origin.url={public} -C {PRIVE} push origin main", None),
                         (f"GIT_DIR={self.racine}/.git git -C {PRIVE} push origin main", None)):
            with self.subTest(cmd, cwd=cwd):
                self.assertIn("push sur la branche par défaut (main)", self.refus(cmd, cwd) or "")

    def test_forcer_supprimer_ou_tout_pousser_reste_refuse_vers_le_prive(self):
        for suite, dit in (("--force origin main", "push forcé"), ("-f", "push forcé"),
                           ("--force-with-lease origin main", "push forcé"), ("origin +main", "push forcé (+)"),
                           ("origin --delete travail", "suppression d'une branche distante"),
                           ("origin :travail", "suppression d'une branche distante"),
                           ("--mirror", "push de toutes les références")):
            for cmd, cwd in ((f"git -C {PRIVE} push {suite}", None), (f"cd {PRIVE} && git push {suite}", None),
                             (f"git push {suite}", str(self.prive))):
                with self.subTest(cmd):
                    self.assertIn(dit, self.refus(cmd, cwd) or "")

    def test_hors_du_mode_compagnon_ou_sans_le_clone_rien_ne_change(self):
        cmd = f"git -C {PRIVE} push origin main"
        c = commandes.analyser(cmd)[0]
        self.assertTrue(hooks.pousse_au_prive(self.racine, c, c.argv, str(self.racine)))
        (self.racine / ".socle/policy.toml").write_text('[private]\nmode = "chiffre"\n')
        self.projet = config.Projet.charger(self.racine)
        self.assertIn("branche par défaut", self.refus(cmd) or "")
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        self.assertFalse(hooks.pousse_au_prive(self.racine, c, c.argv, str(self.racine)))

    def test_depuis_le_clone_prive_rien_n_est_une_publication(self):
        """Le dossier courant de l'agent y reste d'une commande à l'autre."""
        cite = f"git commit -m '{P}F-0001 : précisé'"
        self.assertIsNone(hooks._fuite_bash(self.projet, cite, str(self.prive)))
        for cmd, cwd in ((cite, None), (f"cd ../.. && {cite}", str(self.prive)),
                         (cite.replace("git", "git -C ../..", 1), str(self.prive))):
            with self.subTest(cmd, cwd=cwd):
                self.assertIn("fuite de la mémoire privée", hooks._fuite_bash(self.projet, cmd, cwd) or "")

    def test_depuis_le_clone_prive_gh_publie_quand_meme(self):
        """Revue de L-0115 : `gh` écrit sur GitHub, où qu'il parte."""
        for gh in (f"gh pr comment 3 --repo moi/projet --body 'voir {P}F-0001'",
                   f"gh api repos/moi/projet/issues/3/comments -f body='voir {P}F-0001'",
                   f"gh pr create --repo moi/projet --body \"$(cat <<'FIN'\nvoir {P}F-0001\nFIN\n)\""):
            for cmd, cwd in ((gh, str(self.prive)), (f"cd {PRIVE} && {gh}", None), (f"git status && {gh}", str(self.prive))):
                with self.subTest(cmd, cwd=cwd):
                    self.assertIn("fuite de la mémoire privée", hooks._fuite_bash(self.projet, cmd, cwd) or "")
        for cmd in ("gh pr comment 3 --repo moi/projet --body 'fait'",
                    # Un message qui parle de `gh` n'en lance aucun.
                    f"git commit -m '{P}F-0001 : le hook lit aussi gh pr comment'"):
            self.assertIsNone(hooks._fuite_bash(self.projet, cmd, str(self.prive)))


if __name__ == "__main__":
    unittest.main()
