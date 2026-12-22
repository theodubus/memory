<!-- socle: couche=backlog zone=publique -->
# B-0510 — L'état donne pour dernière entrée du journal celle du matin : il trie les identifiants comme du texte, « Z » après « AD »

> statut : fait · origine : J-2026-12-22-AO · lu : backlog@5d77ef5d · ref : ce commit

Vu chez JustCook (`docs/fabrication/justcook/mise-a-jour-2026-12-22-soir.md`) et ici
le même soir : l'état donnait `J-2026-12-22-Z` pour dernière entrée, alors que
le journal allait jusqu'à `J-2026-12-22-AN`. L'agent qui lit l'état croit le
journal plus court qu'il n'est, dès la vingt-septième entrée d'une journée.

## Satisfait quand

- [x] L'état donne la dernière entrée du journal, quel que soit leur nombre dans la journée
