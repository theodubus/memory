<!-- socle: couche=backlog zone=publique -->
# B-0504 — Un échec de fin de tour que l'agent ne peut pas corriger, déjà dit à l'humain, bloque encore la fin des tours suivants

> statut : fait · origine : J-2026-12-22-AJ · lu : backlog@b716951d · ref : ce commit

Vu chez turtle_survival le 22 décembre
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md`, gêne 3) :
Théo avait demandé à l'agent d'attendre ; les contrôles échouaient sur ce que
l'agent ne pouvait pas corriger, et trois refus l'ont fait se répéter.

ADR-0061@514e0797 laisse passer une relance sans changement dans le même tour,
mais le premier arrêt du tour suivant bloque de nouveau, sur le même arbre et
le même échec, que l'humain a déjà lus. L'agent n'a alors rien de plus à dire
qu'au tour d'avant.

Rejoué par la revue de L-0110, même arbre et même échec : les tours 1 et 2
bloquent, le 3 passe par l'escalade, les tours 4 et 5 bloquent, le 6 passe. Le
socle seul ne fait donc pas trois refus de suite. L'environnement cloud de Claude Code a aussi son propre contrôle de fin
de tour, sur ce qui n'est ni commité ni poussé, que le socle ne règle pas.

## Modèle de menace

L'échec reste dit à l'humain à chaque fin de tour, et le commit, le push et la
CI refusent toujours. Un arbre qui change, ou un autre contrôle en échec,
bloque comme avant : l'agent garde sa chance de corriger.

## Satisfait quand

- [x] Une session qui attend l'humain sur un échec qu'elle ne peut pas corriger ne lui répète plus son message à chaque tour
