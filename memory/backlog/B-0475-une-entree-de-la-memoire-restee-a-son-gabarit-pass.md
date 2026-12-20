<!-- socle: couche=backlog zone=publique -->
# B-0475 — Une entrée de la mémoire restée à son gabarit passe le commit et la CI : une parole de l'humain s'y perd

> statut : ouvert · origine : J-2026-12-20-L · ref : D-0321, D-0284, C-0038@f34b7bc2 · lu : backlog@21450dd1 · réserve : D-0321 et D-0284 : un constat de la revue de cap, en réserve jusqu'aux relevés d'après la mise à jour de chess et de turtle_survival · trié : L-0089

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

## Satisfait quand

- [ ] Une entrée de la mémoire dont le corps est encore le gabarit de `socle new` est refusée au commit, pendant que la parole de l'humain est encore dans le contexte de la session
