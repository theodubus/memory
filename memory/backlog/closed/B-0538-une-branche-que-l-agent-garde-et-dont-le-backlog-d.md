<!-- socle: couche=backlog zone=publique -->
# B-0538 — Une branche que l'agent garde, et dont le backlog dit pourquoi, est redonnée à l'humain à chaque démarrage

> statut : fait · origine : J-2026-12-24-AG · ref : B-0463, ADR-0114, ADR-0188, ce commit · lu : backlog@cd241e76

Vu chez chess en 0.5.0 (issue 220, chess-B-0156). L'agent a décidé de garder une branche distante, et une entrée du backlog dit
pourquoi et ce qui la fera supprimer. Sans activité depuis sept jours, elle sort pourtant à chaque démarrage sous « ce qui revient
à l'humain », « à livrer ou à supprimer » ; l'agent l'a redemandée à Théo, qui a répondu que c'était à lui de le savoir. Seule la
clé `[human] keep_branches` de la politique la tairait, et l'agent n'écrit pas ce fichier.

## Spécification

1. Une entrée ouverte du backlog, de toute forme, nomme les branches distantes qu'elle garde : `branche : <nom>`, plusieurs séparées
   par des virgules. Le nom est exact, jamais un motif : une entrée ne tait que ce qu'elle nomme.
2. Tant que l'entrée est ouverte, la branche n'est ni dans ce qui revient à l'humain, ni parmi celles que l'agent supprime
   (`socle prune-branches`), même contenue ailleurs.
3. L'état la dit à part, avec l'entrée qui la garde : rien ne disparaît.
4. L'entrée close, la branche se juge comme les autres. La raison de la garder et ce qui y met fin sont ceux de l'entrée : rien
   d'autre à tenir à jour.
5. Quand l'état donne une branche inactive à l'humain, il dit à l'agent comment la garder.

Écarté : une liste de branches dans la mémoire ou dans les garde-fous, un registre de plus, que rien ne vide.

## Modèle de menace

Déclarer une branche ne fait que taire une ligne et retenir une suppression : rien ne se perd par une déclaration de trop, que
l'état montre. Un nom mal écrit ne garde rien, et la branche revient. Une entrée close trop tôt rend la branche à l'humain, qui
seul fait supprimer celle dont le travail n'est nulle part ailleurs.

## Satisfait quand

- [x] Une branche dont une entrée ouverte du backlog dit qu'elle se garde n'est redonnée à l'humain ni au démarrage ni en fin de tour
- [x] Cette branche reste visible dans l'état, et revient au tri ordinaire quand l'entrée se clôt
