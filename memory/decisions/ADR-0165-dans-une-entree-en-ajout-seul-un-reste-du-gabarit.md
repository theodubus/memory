<!-- socle: couche=decisions zone=publique -->
# ADR-0165 — Dans une entrée en ajout seul, un reste du gabarit de socle new peut encore se remplir ou se retirer ; le reste de son texte, non

> statut : acceptée · date : 2026-12-22 · source : B-0501@4488ba09, ADR-0163@f2502484 · lu : decisions@9c210493

## Contexte

`memoire.gabarit` (ADR-0163@f2502484) juge les entrées que la branche par
défaut ne connaît pas ; l'ajout seul juge celles que la branche poussée a
déjà. Une entrée poussée sur une branche pas encore fusionnée, son trou
laissé, tombait sous les deux : refusée telle quelle, refusée corrigée.
turtle_survival y est resté bloqué (B-0501).

## Décision

L'ajout seul protège ce que quelqu'un a écrit ; un trou n'est la parole de
personne. Dans une entrée que la base a encore avec un paragraphe ou un champ
du gabarit de son type, ce reste peut se remplacer ou se retirer. Tout autre
paragraphe, le titre compris, doit s'y retrouver tel quel, à sa place, et
rien ne s'insère entre deux paragraphes écrits, ni à leur suite, sauf au
journal, qui le permettait déjà.

Ce que cela laisse passer : du texte neuf là où était le trou, dans une
entrée ancienne. Ce que cela n'ouvre pas : réécrire, effacer ou déplacer un
texte déjà écrit ; l'entrée remplie est aussitôt en ajout seul.

Écartés : que `memoire.gabarit` juge contre la branche poussée, l'entrée vide
arrivant alors sur la branche par défaut ; une tolérance par projet, un geste
de l'humain pour un défaut du socle.

## Conséquences

Une entrée laissée vide avant ce contrôle, dans n'importe quel projet, peut
se remplir après coup. Se défait en retirant `_seulement_rempli` de
`engine/socle/checks_memory.py`, ses quatre appels et son témoin.
