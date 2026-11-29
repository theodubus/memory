<!-- socle: couche=backlog zone=publique -->
# B-0397 — La feuille de route qui porte sa ligne de titre passe la fin de tour même résumée, et le skill du produit ne donne pas la commande exacte : B-0392 rouvert

> statut : fait · origine : J-2026-11-29-T · ref : D-0254, B-0392, C-0032@c90c1310, D-0246, J-2026-11-29-P, J-2026-11-29-Q, D-0256 · lu : backlog@dfc70941

Le point 2 de la revue de cap 14 (J-2026-11-29-S), retenu par Théo
(D-0254). B-0392, clos le 28 novembre, promettait la sortie de
`socle roadmap` telle quelle, sans que l'humain la réclame. Le
lendemain, Théo l'a reçue résumée deux fois dans l'atelier
(J-2026-11-29-P, J-2026-11-29-Q, C-0032@c90c1310), comme chez chess (D-0246). Les
corrections n'ont touché que l'atelier, le skill `delegate-lot` et une
consigne : ce qu'un projet reçoit n'a pas bougé.

Deux trous vérifiés. La fin de tour ne juge plus un message dès qu'il
porte la ligne de titre de la feuille de route (`porte_le_titre`) : le
titre suivi d'une ligne de résumé passe. Le skill `socle-batch` du
produit dit de coller la sortie de `socle roadmap`, sans
`--format markdown` ni « entière ».

Reste à concevoir : la fin de tour ne refuse qu'après l'affichage, et
l'humain voit le résumé avant la vraie sortie. Sa question d'intention
se pose à Théo dans le lot qui prend ce besoin, selon B-0398.

## Modèle de menace

Le refus rattrape l'agent de bonne foi qui résume la feuille de route
par habitude, comme le 29 novembre ; il n'arrête pas un agent qui
cherche à le tromper (ADR-0098).

Il arrête un dernier message qui porte la ligne de titre de la sortie
sans, à sa suite, la sortie entière que la commande calcule au même
moment, avec ou sans `--all` : le titre suivi d'un résumé, une sortie
coupée ou retouchée, une sortie collée avant un changement de la
mémoire. Une fois par tour, comme les autres refus de la fin de tour ;
après le rappel, il avertit seulement.

Il laisse passer la sortie entière suivie d'un résumé ou d'un
commentaire, qui ne la remplace pas ; une feuille donnée dans un message
qui n'est pas le dernier du tour ; une feuille sans sa ligne de titre,
que juge la règle de B-0392 (un compte d'avancement, trois étapes
nommées). Ce qu'il coûte à tort : un refus, et un appel, quand la
sortie collée est indentée, ou quand la mémoire change entre la commande
et la fin du tour sans que l'agent la relance.

## Satisfait quand

- [x] un dernier message qui porte la ligne de titre de la feuille de route, mais pas sa sortie, est refusé à la fin du tour, et un test le montre
- [x] le skill `socle-batch` du produit, en français et en anglais, fait lancer `socle roadmap --format markdown` au moment de donner la suite, et coller sa sortie entière
- [x] la question d'intention sur le refus qui n'arrive qu'après l'affichage est posée à Théo, et ce qu'il en retient est fait ou rangé
