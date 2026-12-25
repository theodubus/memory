<!-- socle: couche=backlog zone=publique -->
# L-0129 — Lot JA-0006 — ce que l'agent lit avant d'agir est entier et vrai : l'index des décisions, l'alerte de passation caduque, et quatre tests

> statut : fait · origine : J-2026-12-25-A · après : T-0409, T-0410, T-0411 · lu : backlog@1e8415b2 · utilisation-début : 1 % @ 2026-12-25T05:10:00Z, 54 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 11 % @ 2026-12-25T05:10:00Z, 55 % @ 2026-12-28T02:00:00Z

Trois tâches prêtes du jalon JA-0006, un commit chacune. Deux corrigent ce que l'agent lit avant d'agir : un index que Claude Code
couperait en silence (`engine/socle/cli.py`), et une alerte de fin de tour qui conseille à tort (`engine/socle/handoff.py`). La
troisième ne change que des tests (`tests/test_passation.py`, `tests/test_skills.py`), le premier de ces fichiers étant celui des tests
de l'alerte.

## Revues

### Passe 1 — 2026-12-25

Commits : fed81159..ada313ff

- Bloquant : l'alerte de passation caduque tue aussi quand la session a vraiment repoussé sa branche sur `main`
- Ouvre : rien
