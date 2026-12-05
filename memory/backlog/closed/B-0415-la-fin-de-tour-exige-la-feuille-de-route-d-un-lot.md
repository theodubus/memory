<!-- socle: couche=backlog zone=publique -->
# B-0415 — La fin de tour exige la feuille de route d'un lot dont la clôture a été défaite avant la fin du tour

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 16 de chess, vu le 5 décembre (J-2026-12-05-A). `socle close`
d'un lot pose une marque locale (`.socle/trace/lot-clos`) que la fin de
tour lit pour exiger la feuille de route ; la clôture défaite ensuite
dans le même tour (`git reset --soft`, le fichier du lot restauré, la
revue pas encore faite), la marque restait, et l'agent a dû envoyer un
message de plus qui annonçait une clôture qui n'avait pas eu lieu.

## Satisfait quand

- [x] Un lot que l'arbre ne dit plus clos à la fin du tour ne fait pas exiger la feuille de route, et sa marque tombe
