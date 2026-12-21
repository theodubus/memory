<!-- socle: couche=decisions zone=publique -->
# ADR-0155 — La passation programmée récrite sans aucun chiffre garde son départ et ses chiffres tant que ce départ est à venir, sur la même branche

> statut : acceptée · date : 2026-12-21 · source : B-0485@adbc7f9d, T-0335@ec28e3fe, ADR-0120@75fb1504 · lu : decisions@65733eab

## Contexte

Le skill `socle-handoff` veut la passation en dernier commit : un commit
nécessaire après la réécrit dans ce même commit. Programmée, elle exige
`--usage` (ADR-0120@75fb1504, point 5), l'utilisation des deux fenêtres
et leurs remises à zéro, à relire chaque fois. Chez chess, le
21 décembre, une session l'a récrite trois fois en continuant de
répondre à Théo, chaque fois pour une ligne de « ce qui attend »
(B-0485@adbc7f9d, le constat 28). Le départ, lui, n'avait pas à
changer : la tâche programmée était déjà à cette heure, et l'agent ne la
déplace pas pour une ligne de texte.

## Décision

1. `socle handoff write --scheduled` sans `--usage`, ni `--cost`, ni
   `--start` récrit la passation programmée en place quand le fichier de
   passation du clone en porte une de la même branche, dont le départ est
   postérieur à l'heure d'écriture nouvelle. Elle garde son `départ`, son
   `utilisation`, son `coût` et son `plafond`, tels qu'écrits ; ne
   changent que « ce qui attend », la chaîne et l'heure `écrite`.
2. Les bornes valent comme avant : la chaîne à sa borne, ou un prochain
   lot sans rien qui avance sans l'humain, refusent la passation
   programmée, gardée ou non.
3. Le motif que la commande imprime dit le départ gardé et la passation
   d'où il vient ; les motifs d'origine ne s'écrivent pas dans le fichier
   (ADR-0120@75fb1504, point 6) et ne se redisent pas.
4. Départ passé ou égal à l'heure d'écriture, autre branche, passation
   non programmée, ou un seul de `--usage`, `--cost` et `--start` donné :
   la commande fait comme avant, et refuse sans `--usage`.

## Conséquences

Un commit qui suit une passation programmée, avant la fusion, se récrit
sans relire les fenêtres, et la tâche programmée reste juste. Une
passation récrite alors que les fenêtres ont bougé garde des chiffres
anciens : ils disent sur quoi le départ a été jugé, ce qui reste vrai,
puisqu'il ne change pas. L'agent qui veut un départ rejugé passe
`--usage`. Se défait en retirant la branche `gardee` de
`handoff.ecrire` : `--usage` redevient exigé à chaque écriture.
