<!-- socle: couche=backlog zone=publique -->
# T-0334 — La session programmée se crée sur la branche par défaut, qui ne disparaît pas ; la garde la place sur la référence de la passation

> statut : fait · origine : J-2026-12-21-AG · besoin : B-0484 · lu : backlog@837280e2 · ref : ce commit

Un commit. Le skill `socle-handoff` (gabarit français et anglais, copie
remise par l'installeur en mode amont) crée la session programmée avec
`source_revision` la branche par défaut, toujours : la branche de travail
peut disparaître à la fusion par l'agent, avant comme après la création,
et la garde place la session neuve sur la référence de la passation
(« se placer sur origin/… »), pull request fusionnée ou non, ce que le
commit vérifie. `outcome_branch` reste la branche de travail. Le test de
`tests/test_skills.py` qui lit l'ancienne phrase suit le gabarit
(ADR-0110@5263f8fb, point 3). Note de version, française et anglaise.

## Fait quand

- [x] Le test du skill `socle-handoff` dans `tests/test_skills.py` lit, en français et en anglais, `source_revision` la branche par défaut, sans exception pour la branche de travail
