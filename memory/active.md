<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0091 (J-2026-12-20-V, J-2026-12-20-W, J-2026-12-20-X) : T-0321 et
T-0323 sont fusionnées (#177, ADR-0150). T-0322 est codée et close
(349f1bce, J-2026-12-20-AA, ADR-0151), et corrigée sur la capture de
Théo : ▶ et ✓ comptent pour deux (0fbbc5f9, J-2026-12-20-AB, ADR-0152).
La politique à 85 % de Théo (D-0327) est dans la branche de l'agent ;
sa pull request 178 est fermée, sans fusion, avec sa branche
(J-2026-12-20-AC).

## Prochaines étapes

1. La revue adversariale de T-0322 et de son correctif, le dossier
   refait (`socle review --base 52b7bb2a`), ses constats traités ; puis
   L-0091 clos avec `--usage` (départ : 76 % @ 2026-12-20T08:10:00Z,
   88 % @ 2026-12-20T20:00:00Z), livré, fusionné et distribué.
2. La revue de cap si elle est due (skill `direction-review`), puis le
   lot suivant.
3. Au backlog, s'il passe le tri : le contrôle de la feuille recopiée a
   pris pour elle une liste numérotée de tests qui citait « 2. [0/1] »
   (un tour relancé) ; la garde de la passation ne lit pas un commit de
   fusion (`--no-merges`).
4. B-0466, sur D-0323 : sa spécification d'abord.
