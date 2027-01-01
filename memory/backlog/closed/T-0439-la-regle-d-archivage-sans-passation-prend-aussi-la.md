<!-- socle: couche=backlog zone=publique -->
# T-0439 — La règle d'archivage sans passation prend aussi la session blocked quand l'humain demande de reprendre, et le récap nomme celle qui reste

> statut : fait · origine : J-2027-01-01-A · besoin : B-0564 · lu : backlog@118634db · ref : ce commit

Le rappel de `archivage_sans_passation` (`engine/socle/handoff.py`), dans les deux langues, le guide, et une décision qui amende ADR-0159@04d400ba. Les phrases que les tests lisent restent
telles quelles : le cas de la reprise s'ajoute après elles.

## Fait quand

- [x] le rappel dit, dans les deux langues, d'archiver la session `blocked` ou `review_ready` quand le premier message de l'humain demande de reprendre, sa question redite dans le récap
- [x] il dit de nommer au récap chaque session du projet laissée ouverte, avec sa raison
