<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0099 est clos (J-2026-12-21-AK) : B-0484 et B-0485 satisfaits. Sa
pull request attend sa CI verte et la fusion par la session suivante,
que Théo ouvre sur un autre compte par « reprends » (D-0340), et qui
mène ensuite L-0100 (T-0336, T-0337, le fichier protégé de
l'humain), dernier lot de JA-0006 avant B-0486.

## Prochaines étapes

1. Fusionner la pull request de L-0099 sur sa CI verte ; lire le verdict
   de Python 3.14 sur la fusion de #188.
2. L-0100 : `--protected --from <ref>`, puis le chemin dans le skill
   `socle-request`, rejoué par un test, hooks git compris ; revue
   adversariale (un garde-fou touché).
3. Tous clos : dire à Théo de mettre à jour turtle_survival puis chess
   (B-0486). `MOTEUR_DE_CHESS` reste au moteur de turtle_survival.
