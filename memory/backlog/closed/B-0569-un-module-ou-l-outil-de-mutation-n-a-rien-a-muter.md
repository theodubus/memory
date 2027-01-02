<!-- socle: couche=backlog zone=publique -->
# B-0569 — Un module où l'outil de mutation n'a rien à muter reste « aucun résultat », et le balayage hebdomadaire rouge pour toujours

> statut : fait · origine : J-2027-01-02-A · lu : backlog@bde3a3b9 · ref : ce commit

Vu dans 3D-chess sous la 0.7.0 (issue 258, 3D-chess-B-0052). Un module TypeScript qui n'a que des types et un import n'a rien à muter. Stryker le lit, n'y crée aucun mutant et l'omet de
`mutation.json` ; `verdict`, dans `engine/socle/mutation.py`, en conclut que le balayage n'a pas tourné sur lui, et casse. Un balayage de quatre heures reste donc rouge chaque semaine et
commente son issue, quoi que fassent les tests. Le projet n'en sort pas seul : retirer le plafond, écrit à zéro, est un assouplissement, qui demande une décision humaine. Le même module
« à mesurer » le reste pour toujours, `--record` n'ayant rien à écrire.

Rejoué ici avec Stryker 10.3 et 8.7. Le rapport garde `config.mutate`, les motifs de ce que Stryker devait muter, ceux par défaut compris.

## Modèle de menace

Le verdict doit toujours casser sur un module du plafond que le balayage n'a pas lu : un vert y passerait pour une couverture parfaite. Il ne cesse de casser que sur une preuve tirée du
rapport même : le fichier y figure sans mutant, ou le rapport l'omet alors que ses motifs le désignent en entier. Restent donc rouges : un module que les motifs excluent, ou ne désignent
que pour une plage de lignes ; un module qu'`ignorePatterns` écarte ; un rapport absent, ou sans ses motifs ; un module que le plafond nomme et qui n'existe plus ; tout module absent des
résultats d'un autre outil que Stryker, dont aucun projet n'a vu le cas. Un motif mal lu doit laisser le rouge, pas l'ôter : la lecture se compare à minimatch, la bibliothèque de Stryker.

## Satisfait quand

- [x] un module que Stryker a lu sans y créer de mutant ne casse plus le balayage, et le verdict le dit
- [x] un module que Stryker n'a pas lu casse toujours le balayage
