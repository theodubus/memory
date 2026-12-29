<!-- socle: couche=backlog zone=publique -->
# T-0427 — Le hook avant push refuse quand la branche a bougé pendant sa vérification

> statut : fait · origine : J-2026-12-29-A · besoin : B-0554 · lu : backlog@be10455c · ref : ce commit

La spécification de B-0554, en un commit : le hook avant push (`engine/socle/hooks.py`), son défaut injecté et son témoin sain dans l'auto-test, la référence,
la note de version. Le défaut est vu en usage réel, ce qu'ADR-0098 demande pour toucher à ce fichier ; le relecteur du lot ne cherche pas de contournement.

## Fait quand

- [x] un test : une branche qui avance pendant la vérification fait refuser le push, et rien ne s'inscrit comme poussé
- [x] un test : la même vérification, sans commit pendant elle, passe et inscrit la tête
- [x] le défaut injecté et son témoin sont dans `engine/socle/selftest.py`
