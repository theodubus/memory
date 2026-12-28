<!-- socle: couche=backlog zone=publique -->
# B-0548 — Une mise à jour du socle qui vaut la peine se dit une seule fois par session, là où l'humain ne regarde pas : il ne la voit pas

> statut : fait · origine : J-2026-12-28-B · ref : ADR-0164@11f56b39, C-0036@1dd1e2aa, ce commit · lu : backlog@e24fd2f9

turtle_survival-B-0048 (issue 233), vu en 0.5.0 : la 0.6.0 est sortie, l'agent l'a dite une fois, à la fin d'« Ensuite : », dans un message de
fin de soirée. L'humain attendait d'en être prévenu, et l'a découverte le lendemain, en passant.

Fondé, lu dans `retard` (`engine/socle/versions.py`) : la ligne de l'état dit « une fois dans la session, sous « Ensuite : » et jamais sous
« Pour toi : » ». C'est le choix d'ADR-0164, une mise à jour pouvant s'ignorer. Théo n'avait validé que d'être prévenu, en une ligne
(D-0350). Une gêne que l'humain nomme : elle ne va pas en réserve.

## Satisfait quand

- [x] l'humain voit qu'une mise à jour qui vaut la peine l'attend, à chaque session, sans la chercher
- [x] une fois écartée par lui, elle ne revient qu'à la version suivante
