<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0091 (J-2026-12-20-V, J-2026-12-20-W, J-2026-12-20-X) : T-0321 et
T-0323 sont fusionnées (#177, ADR-0150). T-0322 a sa spécification, et
Théo a validé ses dix tests (D-0326@57d8cffc) : son code reste, dans une
session neuve programmée à la remise à zéro de la semaine. Théo règle
lui-même le plafond de la semaine à 85 %, approuvé par D-0327 : sa
branche est fusionnée dans celle de l'agent, T-0319 close
(J-2026-12-20-Y).

## Prochaines étapes

1. T-0322 sur D-0318@f07a8144 et D-0326@57d8cffc : le code
   (`engine/socle/roadmap.py`, `BLOC = 34`, `RETRAIT_BLOC = 3`, le
   paramètre `sous_jalon`, et `porte_la_sortie` qui juge les deux
   formes), les dix tests qu'elle nomme, `recopie` qui ne relit pas la
   mémoire sur la sortie coupée, le guide, la note de version ; les
   pièges du prototype sont au journal (J-2026-12-20-W). Puis L-0091 clos
   avec `--usage` (départ : 76 % @ 2026-12-20T08:10:00Z, 88 % @
   2026-12-20T20:00:00Z), livré et fusionné.
2. La pull request de la session livre aussi la 178 de Théo, que GitHub
   tiendra pour fusionnée.
3. Au backlog, s'il passe le tri : le contrôle de la feuille recopiée a
   pris pour elle une liste numérotée de tests qui citait « 2. [0/1] »
   (un tour relancé) ; la garde de la passation ne lit pas un commit de
   fusion (`--no-merges`).
4. B-0466, sur D-0323 : sa spécification d'abord.
