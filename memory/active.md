<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0091 (J-2026-12-20-V, J-2026-12-20-W, J-2026-12-20-X) : T-0321 et
T-0323 sont fusionnées (#177, ADR-0150). T-0322 est codée et close
(349f1bce, J-2026-12-20-AA, ADR-0151) ; sa revue adversariale
(passe 1, `socle review --base 52b7bb2a`) attend la remise à zéro de la
semaine, 94 % à 19 h 19 UTC. Théo règle lui-même le plafond de la
semaine à 85 %, approuvé par D-0327 : sa branche est fusionnée dans
celle de l'agent, T-0319 close (J-2026-12-20-Y).

## Prochaines étapes

1. La revue de T-0322, ses constats traités ; puis L-0091 clos avec
   `--usage` (départ : 76 % @ 2026-12-20T08:10:00Z, 88 % @
   2026-12-20T20:00:00Z), livré et fusionné.
2. La pull request de la session livre aussi la 178 de Théo, que GitHub
   tiendra pour fusionnée.
3. Au backlog, s'il passe le tri : le contrôle de la feuille recopiée a
   pris pour elle une liste numérotée de tests qui citait « 2. [0/1] »
   (un tour relancé) ; la garde de la passation ne lit pas un commit de
   fusion (`--no-merges`).
4. B-0466, sur D-0323 : sa spécification d'abord.
