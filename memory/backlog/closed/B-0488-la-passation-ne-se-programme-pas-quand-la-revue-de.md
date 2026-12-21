<!-- socle: couche=backlog zone=publique -->
# B-0488 — La passation ne se programme pas quand la revue de cap est le seul travail prêt : le mode automatique s'arrête, et l'humain doit écrire « reprends »

> statut : fait · origine : J-2026-12-21-AQ · ref : C-0042@50b4127c, D-0343@227ba949, ce commit · lu : backlog@bdbd3ff1

Le 21 décembre, L-0100 clos et aucune tâche prête, la revue de cap était
due : `socle handoff write --scheduled` a refusé (« le prochain lot n'a
aucune tâche prête »), et l'agent a demandé à Théo d'écrire « reprends »,
contre le mode automatique (C-0042@50b4127c). La revue de cap est pourtant un
travail que l'agent mène seul ; la borne ne regarde que les tâches.

## Satisfait quand

- [x] Une revue de cap due suffit à programmer la session suivante, sans tâche prête
