<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0091 est clos (J-2026-12-20-AF) : relu, son bloquant corrigé
(0e0f5ff2), B-0472 et B-0476 clos, B-0478 en réserve. Sa pull request,
qui porte aussi la politique à 85 % de Théo (D-0327), se fusionne sur
sa CI verte, puis la distribution se vérifie.

Théo a choisi le bloc marqué `diff`, sans coupure (D-0329,
J-2026-12-20-AE) : T-0324 le fait, dans le lot suivant.

## Prochaines étapes

1. La pull request de L-0091 fusionnée par l'agent, la distribution
   vérifiée, `socle prune-branches`.
2. Le lot suivant, avec T-0324 : la spécification d'abord, puis la
   question à Théo qui nomme chaque test dont la valeur attendue change,
   avant le code.
3. Au backlog, s'il passe le tri : la garde de la passation ne lit
   pas un commit de fusion.
4. B-0466, sur D-0323 : sa spécification d'abord.
