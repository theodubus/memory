<!-- socle: couche=backlog zone=publique -->
# T-0392 — La garde accepte une passation quand la branche par défaut a avancé sans toucher à son lot, et fait la fusionner d'abord

> statut : fait · origine : J-2026-12-24-D · besoin : B-0525 · lu : backlog@ffac9497 · ref : ce commit

La spécification de B-0525, dans `juger` et les étapes de la reprise (`engine/socle/templates/handoff-steps.md`, en français et en anglais).

## Fait quand

- [x] Un test : une passation à lot, puis un commit de mémoire et de moteur fusionné dans la branche par défaut, est acceptée, avec l'étape qui la fait fusionner
- [x] Un test : le même cas, une tâche du lot close dans la branche par défaut, est refusé ; sans lot, refusé aussi
- [x] L'auto-test injecte ce second défaut et garde un témoin sain du premier
