<!-- socle: couche=decisions zone=publique -->
# ADR-0132 — Sur la garde acceptée, la branche courante dit si la pull request de la passation devient celle de la session ou celle d'une autre session

> statut : acceptée · date : 2026-12-07 · source : T-0267@af2a5de6, ADR-0129@c3827e0e, ADR-0131@922a7754 · lu : decisions@30692fea

## Contexte

La garde acceptée imprime l'étape de la pull request (T-0267) : sur la
branche de la session, la pull request ouverte devient la sienne ; sur
la branche d'une autre session, où elle ne pousse pas, la voie
d'ADR-0129. Le moteur ne sait pas où la session pousse : T-0267 demandait
de le trancher dans sa conception, et de dire si une session locale
encore sur la branche par défaut est sur la branche d'une autre session.
La revue du lot a relevé que le choix n'était écrit dans aucune
décision.

## Décision

La garde juge sur la branche courante. La branche de la passation, une
branche locale qui la suit, la branche par défaut et une tête détachée
peuvent se placer sur la référence : la pull request ouverte devient
celle de la session (`handoff.etapes`). Toute autre branche est celle de
la session, qui ne pousse pas sur celle d'une autre, comme la branche
`ccr-…` d'une session cloud : la voie d'ADR-0129, la fusion d'abord si
la politique la permet. La passation déjà dans la branche par défaut y
fait repartir la session, quelle que soit sa branche.

## Conséquences

Une session locale qui travaille sur une branche à elle, sans pousser
sur celle de la passation, suit aussi la voie d'ADR-0129 : elle n'ouvre
sa pull request qu'après la fusion de l'autre. Défaire : changer la
règle dans `handoff.etapes` et les tests de `TestLesEtapes`
(`tests/test_passation.py`).
