<!-- socle: couche=backlog zone=publique -->
# B-0568 — Une version qui répare un contrôle muet se lit, dans un projet, comme une version qui peut attendre

> statut : fait · origine : J-2027-01-01-F · lu : backlog@67bdf743 · ref : ce commit

Vu par la revue de cap 31, retenu par Théo (D-0400@73f3cd2f) ; la revue 27 l'avait déjà dit (J-2026-12-23-AZ). ADR-0164@11f56b39 fait monter le deuxième chiffre pour un geste demandé, ou une version
qui « vaut la peine », dont l'agent juge. De la 0.7.1 à la 0.7.5, le journal n'a pesé que le geste. Ces versions réparent pourtant un commit parti sans contrôle (0.7.1), un plafond de
mutation écrit trop haut (0.7.3) et une valeur attendue changée sans refus (0.7.4).

L'état d'un projet en 0.7.0 dit donc de la 0.7.5 : « corrections seulement, rien à en dire à l'humain » (`versions.vaut_la_peine` rend faux). turtle_survival et 3D-chess, que touche la 0.7.4,
étaient en 0.7.0 à leur dernière issue.

La règle reste étroite, pour que le signal garde son sens : un contrôle qui laissait passer en silence, ou un défaut qui gêne chaque session d'un projet.

## Satisfait quand

- [x] la règle est écrite là où l'agent de l'atelier choisit le numéro, et la prochaine version est la 0.8.0
