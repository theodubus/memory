"""Le projet d'essai que plusieurs modules de tests partagent : installé, avec
un sujet et une décision que des documents citent."""

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import cli, config, context as contexte, checks_memory as controles_memoire
from socle.report import Rapport
from tests import depots_modeles

MOTEUR = Path(__file__).resolve().parent.parent / "engine"
SUJET = """<!-- socle: couche=backlog zone=publique -->
# B-0001 — Démarcher le client Orion

> statut : ouvert · origine : {journal} · lu : backlog@00000000

Le contrat se signe en novembre.
"""
DECISION = """<!-- socle: couche=decisions zone=publique -->
# ADR-0001 — Viser le client Orion

> statut : acceptée · date : 2026-10-11

## Décision

Le premier client sera Orion.
"""
DOC = ("Voir [le sujet](../memory/backlog/B-0001-demarcher-le-client-orion.md) et "
       "[la décision](../memory/decisions/ADR-0001-viser-le-client-orion.md).\n")


SUJET_PUBLIC = "memory/backlog/B-0001-demarcher-le-client-orion.md"


def git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_"))}
    env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)})
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env,
                          stdin=subprocess.DEVNULL).stdout


class Projet(unittest.TestCase):
    """Un projet installé, un sujet et une décision que des documents
    citent."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-essai-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        depots_modeles.installer(self.racine)
        journal = next((self.racine / "memory/journal").glob("*.md"))
        ident = journal.read_text().split("## ", 2)[1].split(" ", 1)[0]
        (self.racine / SUJET_PUBLIC).write_text(SUJET.format(journal=ident))
        (self.racine / "memory/decisions").mkdir(exist_ok=True)
        (self.racine / "memory/decisions/ADR-0001-viser-le-client-orion.md").write_text(DECISION)
        (self.racine / "docs").mkdir(exist_ok=True)
        (self.racine / "docs/notes.md").write_text(DOC)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "base", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        self.projet = config.Projet.charger(self.racine)

    def socle(self, *args) -> tuple[int, str]:
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            code = cli.main(["--root", str(self.racine), *args])
        return code, sortie.getvalue()

    def erreurs(self) -> list[str]:
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.base)
        r = Rapport()
        for f in (controles_memoire.format_memoire, controles_memoire.references, controles_memoire.backlog,
                  controles_memoire.ajout_seul, controles_memoire.lectures):
            f(ctx, r)
        return [c.message for c in r.erreurs()]
