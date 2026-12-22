<!-- socle: couche=backlog zone=publique -->
# B-0492 — Chez chess, la session d'avant reste non archivée à chaque reprise programmée

> statut : fait · pour : humain · origine : J-2026-12-22-A · ref : J-2026-12-22-D, B-0441, B-0469, B-0480, C-0036@1dd1e2aa, J-2026-12-22-AM · lu : backlog@6a3dfe0a

Le retour de chess du 22 décembre
(`docs/fabrication/chess/mise-a-jour-2026-12-22.md`) : « la session d'avant
reste non archivée à chaque reprise programmée ». Théo a nommé cette gêne
lui-même, chez chess puis dans l'atelier (C-0036@1dd1e2aa) ; B-0441, B-0469
et B-0480 devaient la lever.

**La cause, établie le 22 décembre sur la réponse de chess**
(J-2026-12-22-D) : l'archivage n'a pas été tenté. La session d'avant était
`blocked`, une demande y attendant Théo, sa créatrice `review_ready` :
l'étape de la chaîne ne prend que `completed`, et celle qui balaie le
projet se lisait comme réservée à une chaîne cassée. L'atelier ne le
voyait pas : ses sessions d'avant finissaient `completed`.

Ce qui était établi avant elle : dans l'atelier, chaque reprise programmée depuis le 21
décembre a archivé la session d'avant, par les mêmes étapes de la garde
(`engine/socle/templates/handoff-steps.md`), que chess avait depuis sa
mise à jour du 21 décembre. Ces étapes gardent une session qui travaille
encore, qui a du travail non poussé ou qu'une tâche programmée vise ; un
appel d'archivage peut aussi échouer. Laquelle de ces raisons joue chez
chess, son compte rendu ne le dit pas, et ses sessions ne se voient pas
depuis l'atelier.

La correction est livrée (T-0343, ADR-0158). Le geste de Théo, une fois
sa pull request fusionnée : écrire « mets à jour le socle » dans une
session de chess, puis rapporter ici si, à la reprise programmée qui suit,
la session d'avant a quitté sa liste.

## Satisfait quand

- [x] La raison qui garde la session d'avant chez chess est établie sur ses propres faits
- [x] Après une reprise programmée de chess, la session d'avant est archivée, ou le récap dit la raison, vraie, de la garder
