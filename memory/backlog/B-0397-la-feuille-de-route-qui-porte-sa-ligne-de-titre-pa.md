<!-- socle: couche=backlog zone=publique -->
# B-0397 — La feuille de route qui porte sa ligne de titre passe la fin de tour même résumée, et le skill du produit ne donne pas la commande exacte : B-0392 rouvert

> statut : ouvert · origine : J-2026-11-29-T · ref : D-0254, B-0392, C-0032@c90c1310, D-0246, J-2026-11-29-P, J-2026-11-29-Q · lu : backlog@dfc70941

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

## Satisfait quand

- [ ] un dernier message qui porte la ligne de titre de la feuille de route, mais pas sa sortie, est refusé à la fin du tour, et un test le montre
- [ ] le skill `socle-batch` du produit, en français et en anglais, fait lancer `socle roadmap --format markdown` au moment de donner la suite, et coller sa sortie entière
- [ ] la question d'intention sur le refus qui n'arrive qu'après l'affichage est posée à Théo, et ce qu'il en retient est fait ou rangé
