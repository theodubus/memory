"""Les dépôts modèles que les tests copient, un par classe, avant chacun de
leurs tests (B-0399).

Après un commit, git lance sa maintenance automatique en arrière-plan ; elle
pose et retire `.git/objects/maintenance.lock` pendant que `setUp` copie le
dépôt, et la copie échoue au hasard (`shutil.Error`). Comme l'auto-test du
socle (`engine/socle/selftest.py`), un dépôt modèle la coupe avant son
premier commit."""

import subprocess
from pathlib import Path

# Les réglages qui coupent la maintenance automatique de git, écrits dans la
# configuration du dépôt : ses copies les gardent.
SANS_MAINTENANCE = (("gc.auto", "0"), ("maintenance.auto", "false"))


def initialiser(racine: Path) -> None:
    """Un dépôt neuf sur `main` dans `racine`, la maintenance automatique de
    git coupée avant tout commit."""
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=racine, check=True)
    for cle, valeur in SANS_MAINTENANCE:
        subprocess.run(["git", "config", cle, valeur], cwd=racine, check=True)
