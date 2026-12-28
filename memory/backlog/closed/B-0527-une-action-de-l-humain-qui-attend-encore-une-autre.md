<!-- socle: couche=backlog zone=publique -->
# B-0527 — Une action de l'humain qui attend encore une autre entrée lui est redonnée à chaque récap, avant qu'il puisse la faire

> statut : fait · origine : J-2026-12-24-J · lu : backlog@b0141062 · ref : ce commit

Vu chez chess le 22 décembre, toujours là en 0.3.3 (`docs/fabrication/chess/mise-a-jour-2026-12-24.md`, constat 31) : copier
des données qu'une séance d'entraînement lisait encore, une tâche `pour : humain` dont l'`après` nommait une tâche ouverte,
figurait sous « ce qui revient à l'humain ». L'agent l'a redonnée à Théo à chaque récap, qui a dû répondre que ce n'était pas
encore possible. Lu dans `a_faire` (`engine/socle/human.py`) : seuls le statut et `pour` comptent, jamais l'`après`. La feuille
de route fait de même.

## Spécification

1. Une entrée `pour : humain` qui attend encore une entrée ouverte ou une demande sans réponse, par son `après` ou celui de son
   besoin, ne compte plus dans ce qui revient à l'humain : ni dans l'état, ni dans le rappel de fin de tour, ni sous
   « Pour toi » de la feuille de route.
2. L'état la dit à part, avec ce qu'elle attend, et dit de ne pas la reprendre dans « Pour toi ». La feuille de route la dit
   sur une ligne « Plus tard » : l'humain sait qu'elle viendra, et rien ne disparaît.
3. Ce qu'elle attendait clos, elle revient seule parmi ce qui revient à l'humain.

Fermé sur la parole de Théo, qui n'a plus vu cette gêne et rouvrira une issue si elle revient (D-0393) : ses critères d'usage ne sont pas
vérifiés un à un.

## Satisfait quand

- [x] Aucun récap ne redonne à l'humain une action qui attend encore une autre entrée
