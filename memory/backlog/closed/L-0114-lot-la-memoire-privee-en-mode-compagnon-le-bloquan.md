<!-- socle: couche=backlog zone=publique -->
# L-0114 — Lot — la mémoire privée en mode compagnon, le bloquant d'Alarme : ses validations et ses citations jugées contre leur base, le dépôt privé poussé et récupéré

> statut : fait · origine : J-2026-12-22-BB · après : T-0366, T-0367, T-0368, T-0369 · lu : backlog@b22cc2e4 · utilisation-début : 4 % @ 2026-12-23T07:40:00Z, 77 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 38 % @ 2026-12-23T07:40:00Z, 81 % @ 2026-12-28T02:00:00Z

Ce qui empêche Alarme de rendre sa mémoire privée (D-0355), le trou des validations
d'abord. Les quatre tâches lisent la même zone privée à une révision
(`engine/socle/private.py`) : une seule relecture les juge. Le lot se publie dès
qu'il est prêt, un projet étant bloqué (D-0353). T-0369 peut passer au lot suivant si
la fenêtre ne le tient pas ; la conversion d'une mémoire existante, B-0514, y ira
aussi, une fois spécifiée.

## Revues

### Passe 1 — 2026-12-23

Commits : cd47ac05..4da28ffa
- Bloquant : le verrou perdu se remettait sur la branche par défaut du dépôt privé, que rien n'avance : la mémoire privée reculait
- Bloquant : une session sans accès au privé citait un index que la CI, qui a la clé, refusait sans issue
- Bloquant : sans la clé du mode chiffré, toute réponse privée était dite modifiée ou supprimée
- Ouvre : rien

### Passe 2 — 2026-12-23

Commits : 4da28ffa..d4954ac6
- Bloquant : aucun
- Ouvre : rien
