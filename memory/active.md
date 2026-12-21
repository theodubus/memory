<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Aucun lot en cours. La pull request 185 porte la reprise, D-0338 et le
tri de la mise à jour de chess (J-2026-12-21-W). JA-0006 garde B-0466,
qui attend la revue de cap de chess, et B-0405, à découper.

## Prochaines étapes

1. La pull request 185 fusionnée sur sa CI verte, puis
   `socle prune-branches`.
2. B-0405 découpé en tâches, en un lot. Ce lot, le premier à changer
   `engine/` depuis la mise à jour, avance `MOTEUR_DE_CHESS` à
   c0218cc4a46e73ac021436dceade8bd3369d5b95 (B-0368).
3. Ce que Théo rapporte de chess : sa revue de cap, qui juge B-0466, et
   les constats 26 à 29, triés avec le constat 16 revu
   (C-0029@4ec7bc8f). Puis turtle_survival.
