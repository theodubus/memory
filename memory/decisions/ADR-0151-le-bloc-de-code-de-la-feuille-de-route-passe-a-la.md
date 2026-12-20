<!-- socle: couche=decisions zone=publique -->
# ADR-0151 — Le bloc de code de la feuille de route passe à la ligne à 34 caractères, la suite sous sa colonne, les besoins d'un jalon à 3 espaces ; le terminal garde 48

> statut : remplacée · date : 2026-12-20 · validation : D-0318@f07a8144 · source : B-0471@ff2a4b8b, T-0322@14255050, D-0326@57d8cffc, ADR-0147@63e3ca40, ADR-0125@3e50944c, C-0019@d9242bea · lu : decisions@47c29992 · remplacée-par : ADR-0153

## Contexte

ADR-0147@63e3ca40 avait retiré la coupure du bloc de code de la feuille
de route, pour que l'application d'un téléphone le fasse défiler. Sur la
capture de Théo (B-0471@ff2a4b8b), elle ne le fait pas défiler : elle
coupe chaque ligne vers 34 caractères, et sa suite repart en colonne 0 ;
le retrait des besoins d'un jalon, aligné sous son titre, mange plus
d'un tiers de la largeur. Théo a choisi de faire couper le socle lui-même
et de raccourcir ce retrait (D-0318@f07a8144), puis validé les dix
valeurs attendues qui changent (D-0326@57d8cffc).

## Décision

`markdown` passe la sortie à la ligne à `BLOC`, 34 caractères, chaque
suite sous sa colonne, la ligne des besoins clos comprise ; les besoins
d'un jalon y viennent à `RETRAIT_BLOC`, 3 espaces, sous le crochet de son
compte (`texte`, paramètre `sous_jalon`). L'en-tête reste sur sa ligne,
où la fin de tour le cherche (ADR-0125@3e50944c). Le terminal garde
`LARGEUR`, 48, et ses besoins sous le titre du jalon. La fin de tour
reconnaît la sortie collée coupée à 48 ou à 34, et non plus celle du bloc sans
coupure (C-0019@d9242bea). `recopie` lit un compte d'avancement avec
les lignes en retrait qui le prolongent, puisque la coupure y renvoie
l'identifiant.

## Conséquences

Sur un téléphone, la feuille de route se lit alignée, sans que
l'application la recoupe ; un titre long y prend plus de lignes. Le
résumé de la CI porte la même sortie. Une largeur d'écran autre que 34
caractères la recouperait de nouveau : `BLOC` se change alors, avec les
valeurs attendues qui le lisent. Se défait en rendant à `markdown` la
largeur et le retrait du terminal, et aux dix tests de D-0326 leur
valeur d'avant.
