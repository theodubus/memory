<!-- socle: couche=backlog zone=publique -->
# T-0277 — tests.attendus ne compte plus la documentation qui ouvre le corps d'un test parmi ses valeurs changées hors des assertions (sans_documentation dans lits)

> statut : fait · origine : J-2026-12-07-AG · besoin : B-0430 · lu : backlog@e6ef5532 · ref : ce commit

`lits()` applique `sans_documentation` (déjà employée par le juge
d'ADR-0110) au corps du test avant d'en compter les littéraux.

## Fait quand

- [x] Un test : une documentation changée seule ne fait pas avertir ; un littéral changé hors des assertions avertit toujours
