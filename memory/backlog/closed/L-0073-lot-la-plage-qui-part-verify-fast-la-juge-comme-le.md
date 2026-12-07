<!-- socle: couche=backlog zone=publique -->
# L-0073 — Lot — la plage qui part : verify --fast la juge comme le push, tests.attendus n'y compte pas un test que la branche a ajouté

> statut : fait · origine : J-2026-12-07-R · lu : backlog@5e27eb5c · après : T-0263, T-0272 · utilisation-début : 25 % @ 2026-12-07T19:00:00Z, 3 % @ 2026-12-14T14:00:00Z · ref : ce commit · utilisation-fin : 63 % @ 2026-12-07T19:00:00Z, 8 % @ 2026-12-14T14:00:00Z

Deux corrections de JA-0006 sur la plage qui part, celle que le hook
avant push et la CI d'un push jugent depuis le commit distant de la
branche (`plage_poussee`, `engine/socle/hooks.py`) : `verify --fast` la
juge aussi, pour prédire le refus avant le commit (T-0263, B-0407,
`engine/socle/cli.py`) ; `tests.attendus` n'y compte pas un test que la
branche a ajouté puis retiré (T-0272, B-0424,
`engine/socle/checks_tests.py`, un contrôle qui s'assouplit : revue
adversariale, modèle de menace dans B-0424).

## Revues

### Passe 1 — 2026-12-07

Commits : 293be17c..7d2505b2

- Bloquant : la plage ne se jugeait pas quand la branche distante est la base de travail, l'étage git ne lançant pas les contrôles de la CI (corrigé, ADR-0135)
- Ouvre : rien
