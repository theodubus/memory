<!-- socle: couche=backlog zone=publique -->
# T-0283 — L'état dit supprimable une branche dont chaque fichier changé est identique dans la branche par défaut

> statut : fait · origine : J-2026-12-14-A · besoin : B-0445 · lu : backlog@929a2f7e · ref : ce commit

Une branche distante absente de la branche par défaut, dont chaque fichier changé depuis sa base commune est identique dans la branche par défaut, revient à l'humain comme supprimable, sa ligne disant que son contenu y est ; elle ne se dit plus inactive. `socle prune-branches` reste jugé sur les commits (ADR-0114).

## Fait quand

- [x] Un test fait une branche dont le contenu est arrivé dans la branche par défaut par un autre commit : l'état la donne à supprimer en le disant, et `prune-branches` ne la supprime pas
- [x] Un test fait une branche dont un fichier diffère : elle n'est pas donnée à supprimer
