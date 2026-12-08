<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Le socle est en pause, sur la décision de Théo du 8 décembre (D-0288) :
il attend les prochains retours de chess et de turtle_survival, mis à
jour jusqu'à 2026-12-07-p. JA-0006 reste ouvert tant que le socle n'est
pas stable (D-0287) ; les quatre besoins du tri du 8 décembre, B-0433 à
B-0436, y attendent (J-2026-12-08-E, J-2026-12-08-F). Aucun lot n'est
formé, aucune pull request ouverte.

## Prochaines étapes

1. Aux prochains retours des pilotes : les recopier tels quels, les
   trier de façon critique (`docs/fabrication/but-et-tri.md`), puis un
   seul lot qui prend B-0433 (priorité haute), B-0436, B-0435 et B-0434
   avec les besoins neufs ; B-0435 porte la règle du prompt de mise à
   jour dans `delegate-lot`. Si l'attente dure, B-0433 seul plus tôt.
2. `MOTEUR_DE_CHESS` avance (B-0368) au premier lot qui change `engine/`.
3. Après ce lot, une seule mise à jour des deux pilotes, et le relevé
   d'une séance ordinaire de chess, le second critère de JA-0006.
4. Ensuite : B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188, B-0369.
