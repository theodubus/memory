<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Aucun lot en cours. La pull request 185 porte la reprise, D-0338, le
tri de la mise à jour de chess et de sa première revue de cap
(J-2026-12-21-W, J-2026-12-21-X) ; B-0466 est clos. JA-0006 garde
B-0405 et B-0481 à B-0485, à découper.

## Prochaines étapes

1. La pull request 185 fusionnée sur sa CI verte, puis
   `socle prune-branches`.
2. Découper B-0405 et B-0481 à B-0485 en tâches, en lots. Le premier lot
   qui change `engine/` avance `MOTEUR_DE_CHESS` à
   c0218cc4a46e73ac021436dceade8bd3369d5b95 (B-0368).
3. La mise à jour de turtle_survival, que Théo lance ; son compte rendu
   se trie (C-0029@4ec7bc8f).
