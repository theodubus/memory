<!-- socle: couche=backlog zone=publique -->
# T-0275 — Le juge des phrases d'ADR-0110 prend le gabarit d'AGENTS.md et le guide ; les étapes de la reprise passent dans un gabarit texte, que leurs tests attendent par la clé de chaque étape

> statut : fait · origine : J-2026-12-07-X · besoin : B-0428 · lu : backlog@3a8a1825 · après : D-0281 · ref : J-2026-12-07-AC

La spécification de B-0428, une fois D-0281 validée. Dans
`engine/socle/checks_tests.py`, le juge d'ADR-0110 prend aussi
`templates/AGENTS*.md` et `HELP*.md`, sauf les sections « Politique
d'autonomie » et « Ne jamais », et refuse une phrase d'un autre fichier
texte du paquet ; la garde d'ADR-0111 accepte un test qui nomme `AGENTS`
ou `HELP`. Les étapes de `etapes()` (`engine/socle/handoff.py`) passent
dans un gabarit texte, handoff-steps.md et handoff-steps.en.md, leurs
traductions retirées de `messages_en.py` ; les huit tests que D-0281
nomme, et sa constante `CHAINE`, les attendent par leur clé. Une ADR ; la revue adversariale du lot
(un contrôle qui s'assouplit). Aucune note de version : rien ne change
pour un projet installé, la garde imprimant les mêmes étapes.

## Fait quand

- [x] Un test : en mode amont, une assertion qui ne perd qu'une phrase quittée du gabarit d'`AGENTS.md`, ou du guide, passe ; une phrase de « Politique d'autonomie », de « Ne jamais », d'un module ou de `FORMAT.md` refuse ; en mode projet, refusée
- [x] Un test : la garde imprime, en français et en anglais, les mêmes étapes qu'avant, lues dans le gabarit
- [x] Un test : le texte d'une étape changé dans le gabarit, les tests de la garde passent sans changer
