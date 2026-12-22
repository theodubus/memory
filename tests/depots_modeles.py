"""Les dépôts modèles que les tests copient, un par classe, avant chacun de
leurs tests (B-0399).

Après un commit, git lance sa maintenance automatique en arrière-plan ; elle
pose et retire `.git/objects/maintenance.lock` pendant que `setUp` copie le
dépôt, et la copie échoue au hasard (`shutil.Error`). Comme l'auto-test du
socle (`engine/socle/selftest.py`), un dépôt modèle la coupe avant son
premier commit.

L'installeur finit par un audit, `socle check`, dans un processus à part :
près de trois secondes, que chaque test d'un module payait dans son `setUp`
sans rien en lire, et les trois quarts de la durée des plus longs (T-0348).
Un dépôt de tests s'installe donc par `installer`, sans lui. Un test qui
porte sur l'installeur, sa sortie ou son code appelle
`installeur.installer`."""

import contextlib
import io
import subprocess
import unittest.mock
from pathlib import Path

from socle import installer as installeur

MOTEUR = Path(__file__).resolve().parent.parent / "engine"

# Les réglages qui coupent la maintenance automatique de git, écrits dans la
# configuration du dépôt : ses copies les gardent.
SANS_MAINTENANCE = (("gc.auto", "0"), ("maintenance.auto", "false"))


def initialiser(racine: Path) -> None:
    """Un dépôt neuf sur `main` dans `racine`, la maintenance automatique de
    git coupée avant tout commit."""
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=racine, check=True)
    for cle, valeur in SANS_MAINTENANCE:
        subprocess.run(["git", "config", cle, valeur], cwd=racine, check=True)


def installer(racine: Path, adaptateur: str = "python", source: Path = MOTEUR, **options) -> None:
    """Le socle posé dans `racine` par l'installeur, sans son audit final ni
    sa sortie. Une installation refusée lève une erreur, avec cette sortie."""
    with unittest.mock.patch.object(installeur, "_audit", return_value=(0, [])), \
            contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(sortie):
        code = installeur.installer(racine, adaptateur, "@essai", source=source, **options)
    if code != 0:
        raise AssertionError(f"installation refusée (code {code}) :\n{sortie.getvalue()}")
