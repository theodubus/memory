"""Tests du moteur. Le paquet `socle` vit sous `engine/` : on l'y cherche,
pour que `python3 -m unittest discover -s tests -t .` marche sans réglage.

Les variables d'une session de Claude Code (`CLAUDECODE`,
`CLAUDE_CODE_SESSION_ID`…) se retirent : lancée par un agent, la suite doit
juger comme en CI, et un test qui veut une session d'agent la pose lui-même
(B-0060). La configuration git de la machine ne compte pas non plus."""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine"))
for _variable in [v for v in os.environ if v.startswith("CLAUDE")]:
    del os.environ[_variable]
# Ni la configuration git de la machine ni celle du système : la CI de
# GitHub n'a pas d'identité git, et un test qui en dépendait passait ici et
# échouait là-bas (J-2026-10-30-F).
os.environ["GIT_CONFIG_GLOBAL"] = os.devnull
os.environ["GIT_CONFIG_NOSYSTEM"] = "1"
# Les deux dépôts du socle, que l'état d'un projet en ligne interroge
# (ADR-0164, ADR-0197), mènent à un dossier absent : aucun test ne dépend du
# réseau, de la version publiée ni des issues reçues.
os.environ.update(GIT_CONFIG_COUNT="2", GIT_CONFIG_KEY_0="url./socle-public-absent.insteadOf",
                  GIT_CONFIG_VALUE_0="https://github.com/theodubus/socle",
                  GIT_CONFIG_KEY_1="url./socle-public-absent.insteadOf",
                  GIT_CONFIG_VALUE_1="https://github.com/theodubus/memory.git")
