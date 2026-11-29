<!-- socle: couche=decisions zone=publique -->
# ADR-0125 — La fin de tour juge la feuille de route sous sa ligne de titre contre la sortie que la commande calcule au même moment, pas contre une forme

> statut : acceptée · date : 2026-11-29 · source : B-0397@d652c11e, D-0254@18d3396f, D-0256@f946be53, ADR-0098@3081a5ed, T-0240@e6bc4f22, J-2026-11-29-Y@e978a8e4, L-0063@b85e0f3b · lu : decisions@925eab03

## Contexte

B-0397 demande que la fin de tour refuse un dernier message qui porte la
ligne de titre de la feuille de route sans sa sortie (D-0254). Deux voies
le permettent : reconnaître une forme sous le titre (ses sections
« Maintenant » et « Ensuite », des étapes numérotées), ou comparer ce qui
suit le titre à la sortie que `socle roadmap` calcule au moment où le
tour finit. La première laisse passer une sortie coupée ou retouchée qui
garde sa forme ; la seconde refuse aussi une sortie collée avant un
changement de la mémoire. Le relecteur de L-0063@b85e0f3b relève que ce choix de
voie, réversible et mesurable, s'écrit en ADR (politique, point 3).

## Décision

`roadmap.porte_la_sortie` compare : à la suite d'une ligne de titre, le
message porte, ligne pour ligne sans les espaces de fin, la sortie
entière que la commande calcule sur la mémoire de la racine, avec ou sans
`--all` ; ce qui suit la sortie ne se juge pas. Sinon le hook `stop`
refuse une fois (`Stop:feuille-resumee`), et le rattrapage dans la même
réponse suffit (D-0256@f946be53). Le refus rattrape l'agent de bonne foi,
il n'arrête pas un agent qui triche (ADR-0098@3081a5ed).

## Conséquences

Une sortie collée puis rendue fausse par un changement de la mémoire, une
sortie indentée ou dont un caractère a changé en route, se refuse une
fois, et coûte un appel : la règle de lancer la commande au moment de la
donner le demande déjà. Si un faux refus se voit en usage réel, la voie
se défait en relâchant la comparaison (des blancs ignorés, ou la forme
seule) dans `porte_la_sortie`, sans changer le refus ni ses tests de
résumé.
