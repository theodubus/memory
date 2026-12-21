<!-- socle: couche=backlog zone=publique -->
# T-0333 — L'état dit une couche bornée de la mémoire que sa prochaine entrée ferait déborder, avec sa voie

> statut : fait · origine : J-2026-12-21-AC · besoin : B-0405 · lu : backlog@e77663d5 · ref : ce commit

Un commit. L'état dit d'une couche bornée de la mémoire qui s'accumule
(la mémoire canonique, les consignes) qu'elle ne tiendrait plus son entrée
suivante, avec sa voie : la resserrer, ou demander à l'humain un budget
plus grand. Le seuil, une estimation de la taille de l'entrée suivante,
se choisit dans la tâche et s'écrit en décision (ADR) : un choix
réversible et mesurable. Le chantier actif a déjà son alerte
(`alerte_budget_actif`, `engine/socle/state.py`). Les tests, la note de
version en français et en anglais, les messages traduits.

## Fait quand

- [x] Un test pose une couche à moins d'une entrée de son budget et lit dans l'état l'avertissement et sa voie ; loin de son budget, l'état n'en dit rien
