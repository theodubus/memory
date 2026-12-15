<!-- socle: couche=backlog zone=publique -->
# L-0081 — Lot — les sessions terminées renommées à la reprise

> statut : fait · origine : J-2026-12-15-A · lu : backlog@80ec7e23 · après : T-0295, T-0296 · utilisation-début : 1 % @ 2026-12-15T17:50:00Z, 42 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 41 % @ 2026-12-15T17:50:00Z, 47 % @ 2026-12-21T02:00:00Z

Le lot de B-0446 dans JA-0006 : le renommage des sessions terminées
du projet, une étape de plus que la garde de la reprise imprime
(`engine/socle/handoff.py`, `engine/socle/templates/handoff-steps.md`
et son pendant anglais), sans octet de skill (D-0289). Hors de L-0080,
dont la règle est la fin de tour. La tâche de B-0447, le nom de la session dès
le premier tour, le rejoint à son découpage (D-0294) : elle touche les
mêmes étapes de la garde.

## Revues

### Passe 1 — 2026-12-15

Commits : 84fe3d43..4439dff9
- Bloquant : le critère `completed` de l'étape `renommer` laissait ✋ aux sessions `blocked`, vues à la reprise du 15 décembre (ADR-0142)
- Ouvre : rien
