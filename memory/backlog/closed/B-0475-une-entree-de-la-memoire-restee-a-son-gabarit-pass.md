<!-- socle: couche=backlog zone=publique -->
# B-0475 — Une entrée de la mémoire restée à son gabarit passe le commit et la CI : une parole de l'humain s'y perd

> statut : fait · origine : J-2026-12-20-L · ref : D-0321, D-0284, C-0038@f34b7bc2, ce commit · lu : backlog@21450dd1 · réserve : retenu par Théo (D-0321), les relevés attendus sont faits ; à mener avec B-0498, au lot qui suit L-0107 · trié : L-0107

La suggestion 2 de la revue de cap 21 (J-2026-12-20-L), que Théo
retient (D-0321). Deux entrées du journal sont parties avec le seul
corps qu'écrit `socle new` (`SQUELETTES` d'`engine/socle/language.py`,
« <ce qui s'est passé, avec ses références> ») : J-2026-11-30-T, dont le
hook avait refusé le texte, et J-2026-12-16-T, dont le script visait un
autre fichier du journal. Chacune a dû être doublée, le journal étant en
ajout seul, et la source de C-0038@f34b7bc2 pointe encore sur l'entrée
vide. Le relecteur a vu, dans un clone jetable, `verify --fast` passer
sur un tel squelette ; les deux entrées ont passé la CI.

Le contrôle qui le refuse vient avec son défaut injecté et son témoin
sain dans `engine/socle/selftest.py`.

## Modèle de menace

Ce qu'il arrête : l'oubli, d'un agent dont l'écriture du texte a été refusée
ou a visé un autre fichier, et qui commite l'entrée comme si elle était
remplie. Laissé passer : une entrée remplie d'un texte creux, qu'aucun script
ne juge, et une entrée vide d'avant la base, que l'ajout seul interdit de
corriger. Refusé à tort : rien d'attendu, si seul un paragraphe entier du
gabarit compte ; une phrase qui le cite, comme plus haut, passe.

## Satisfait quand

- [x] Une entrée de la mémoire dont le corps est encore le gabarit de `socle new` est refusée au commit, pendant que la parole de l'humain est encore dans le contexte de la session
