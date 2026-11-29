<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Le développement du socle est en pause depuis le 29 novembre, pour que
Théo continue chess, sauf bloquant majeur sur chess (D-0258,
J-2026-11-29-AE). Chess est mis à jour d'un coup (C-0024@68f54ebf) :
sa pull request 329 est fusionnée, sur le moteur de `main`. Son compte
rendu, versé et trié (`docs/fabrication/chess/mise-a-jour-2026-11-29.md`,
J-2026-11-29-AD), a ouvert B-0400 dans JA-0006. JA-0006 reste ouvert : il
attend le relevé d'après que chess fera sur sa première séance
ordinaire, qui jugera l'état satisfaisant de C-0031@d3a29a9d. Mode : le
prompt à copier (C-0003@b3e65851).

## Prochaines étapes

1. Pendant la pause, rien ne se mène, sauf un bloquant majeur que Théo
   rapporte de chess : il se trie de façon critique (C-0029@4ec7bc8f),
   et seul ce qui bloque se corrige.
2. Le relevé d'après de chess, quand Théo l'apporte : le verser sous
   `docs/fabrication/chess/`, juger ses cinq critères, puis B-0394 ; si
   l'état est satisfaisant, JA-0006 se clôt.
3. À la reprise du socle : B-0400, en lot. Il change `engine/` :
   `MOTEUR_DE_CHESS` y avance à `e0f31788`, le moteur que chess a reçu
   (B-0368). Puis B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188,
   B-0369.
