<!-- socle: couche=decisions zone=publique -->
# ADR-0188 — Une action de l'humain qui attend une autre entrée se dit à part, jamais parmi ce qui lui revient (amende ADR-0007)

> statut : acceptée · date : 2026-12-24 · source : B-0527@ca9dc69d, ADR-0007@d1b9c2e7, J-2026-12-24-J@935219ea · lu : decisions@cbfb076a

## Contexte

Ce qui revient à l'humain prend toute entrée `pour : humain` non close (ADR-0007@d1b9c2e7). Le backlog a depuis un ordre : une
telle entrée peut attendre une autre par son `après`. Chez chess, copier des données qu'une séance d'entraînement lisait
encore était donné à Théo à chaque récap, qui a dû répondre que ce n'était pas possible (B-0527@ca9dc69d).

## Décision

1. **La règle est celle d'une tâche prête** : une entrée `pour : humain` revient à l'humain quand plus rien de ce qu'elle
   attend, ou de ce qu'attend son besoin, n'est ouvert ; une demande sans réponse compte.
2. **Elle ne disparaît pas** : l'état la dit à part, avec ce qu'elle attend, et la feuille de route sur une ligne « Pour toi,
   plus tard ». Sans cela, un `après` jamais clos la ferait oublier.
3. **Le rappel de fin de tour ne la dit pas** : il ne sert qu'à écrire « Pour toi ».

Écarté : garder la ligne parmi les autres avec la mention de ce qu'elle attend. L'agent la recopierait encore, et l'humain
lirait une action qu'il ne peut pas faire.

## Conséquences

Une action donnée avec un `après` trop large attend plus longtemps qu'il ne faut : l'état le montre, l'agent corrige l'`après`.
Une entrée `bloqué` suit la même règle, sur son `après`. Se défait en retirant le tri de `a_faire` et de la feuille de route.
