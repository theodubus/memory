<!-- socle: couche=backlog zone=publique -->
# B-0430 — tests.attendus compte la documentation changée d'un test parmi ses valeurs attendues, et avertit qu'elle exige une validation humaine

> statut : fait · origine : J-2026-12-07-AG · lu : backlog@e6ef5532 · ref : ce commit

Vu à la revue de L-0074 (J-2026-12-07-AG) : `lits()`
(`engine/socle/checks_tests.py`) compte la documentation qui ouvre le
corps d'un test parmi ses littéraux ; une documentation changée fait
avertir « valeurs changées hors des assertions … exige une validation
humaine » (politique, point 2), en mode projet comme en mode amont, où
elle empêche aussi l'exemption d'ADR-0110 et d'ADR-0136 de taire
l'avertissement. Une documentation n'est pas une valeur attendue ;
l'avertissement pousse l'agent à une demande inutile.

Vérifié à l'ouverture de L-0075 : l'adaptateur Python du moteur ôte déjà
une documentation entre triples guillemets (`block_comment`), pas une
documentation entre guillemets simples ; l'adaptateur de ce dépôt n'a
pas de `block_comment`, d'où l'avertissement vu à la revue.

## Modèle de menace

L'avertissement de `tests.attendus` arrête, en le disant, l'agent qui
change une valeur attendue écrite hors d'une ligne d'assertion (une
variable, une table, un paramètre) : la changer exige une validation
humaine (politique, point 2). La correction ôte du corps comparé la
seule chaîne qui l'ouvre, seule sur sa ligne (`sans_documentation`,
déjà employée par le juge d'ADR-0110) ; tout autre littéral du corps,
de son en-tête et de ses attributs compte comme avant, et une assertion
changée reste une erreur. Elle laisse passer une valeur que le test lirait
dans sa propre documentation (`__doc__`) : une forme qu'aucun test ne
prend pour affirmer, laissée de côté (C-0005@ef96e253). Une chaîne suivie d'autre
chose sur sa ligne, ou qui n'ouvre pas le corps, n'est pas ôtée.

## Satisfait quand

- [x] Un test dont seule la documentation change ne fait pas avertir `tests.attendus`
