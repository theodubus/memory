<!-- socle: couche=backlog zone=publique -->
# T-0444 — Une table de valeurs écrite sur plusieurs lignes dans l'annotation d'un test se compare, en Python et en Kotlin

> statut : fait · origine : J-2027-01-01-F · besoin : B-0567 · lu : backlog@67bdf743 · ref : J-2027-01-01-H

Le motif `attribute` (`^\s*@`) ne reconnaît que la première ligne d'une annotation : la suite d'une table écrite sur plusieurs lignes n'appartient à aucun test, et ses valeurs ne se comparent pas.
Une annotation va jusqu'à la fermeture de sa parenthèse. Vu en Python et en Kotlin ; regarder les autres adaptateurs maintenus qui déclarent `attribute`, et n'y toucher que s'ils ont le défaut.

## Fait quand

- [x] un test par langage touché : une valeur changée, une ligne de table retirée, chacun échouant sur le commit parent, le témoin sur une ligne passant des deux côtés
- [x] un défaut injecté dans `engine/socle/selftest.py`, et son témoin sain
- [x] la note de version, en français et en anglais
