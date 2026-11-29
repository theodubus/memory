<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Le développement du socle est en pause depuis le 29 novembre, pour que
Théo continue chess, sauf bloquant majeur sur chess (D-0258,
J-2026-11-29-AE). Chess est à jour, sur le moteur de `main`. Son relevé
d'après, versé et trié
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`,
J-2026-11-29-AF), ne contredit pas les critères 1, 2 et 4 de JA-0006 ;
il manque le 3 de peu, et le 5 en part, tenu en nombre. JA-0006 reste
ouvert sur B-0400 à B-0403. Mode : le prompt à copier (C-0003@b3e65851).

Question posée à Théo le 29 novembre, sans réponse : le critère 5 se
juge-t-il en nombre d'appels du socle par lot plutôt qu'en part ?
Recommandé : en nombre. Sa réponse se consigne en séance.

## Prochaines étapes

1. Pendant la pause, rien ne se mène, sauf un bloquant majeur que Théo
   rapporte de chess : il se trie de façon critique (C-0029@4ec7bc8f),
   et seul ce qui bloque se corrige.
2. À la reprise du socle : un lot de B-0400 à B-0403 (T-0244, T-0245 ;
   B-0400 et B-0402 ensemble, la même reprise). Il change `engine/` :
   `MOTEUR_DE_CHESS` y avance à `e0f31788`, le moteur que chess a reçu
   (B-0368). Puis la clôture de JA-0006 selon la réponse sur le
   critère 5, et une mise à jour de chess.
3. Après JA-0006 : B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188,
   B-0369.
