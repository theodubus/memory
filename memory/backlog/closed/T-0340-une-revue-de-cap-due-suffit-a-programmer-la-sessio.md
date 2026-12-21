<!-- socle: couche=backlog zone=publique -->
# T-0340 — Une revue de cap due suffit à programmer la session suivante, sans tâche prête

> statut : fait · origine : J-2026-12-21-AT · ref : D-0343@227ba949, ce commit · besoin : B-0488 · lu : backlog@ad9d223d

Un commit dans `engine/socle/handoff.py` : `write --scheduled` accepte
quand l'état dit la revue de cap due, même sans tâche prête ; la borne de
la chaîne reste. Le skill `socle-handoff` (« Les bornes ») le dit, en
français et en anglais, et la note de version.

## Fait quand

- [x] Un test : sans tâche prête, la passation programmée passe avec une revue de cap due, et reste refusée sans elle
