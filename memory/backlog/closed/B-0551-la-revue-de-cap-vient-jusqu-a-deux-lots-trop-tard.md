<!-- socle: couche=backlog zone=publique -->
# B-0551 — La revue de cap vient jusqu'à deux lots trop tard : son champ prend le plus haut lot, même encore ouvert

> statut : fait · origine : J-2026-12-28-C · ref : C-0039@0ef785d3, ce commit · lu : backlog@507e081d

Le dossier de la revue de cap donne pour son champ `revue-de-cap` le plus haut lot du backlog, ouvert ou non (`valeur_de_revue_de_cap`,
`engine/socle/memory.py`), et le compte ne prend que les lots d'un numéro supérieur. Un lot formé avant la revue et clos après ne compte
donc jamais : avec L-0133 et L-0134 ouverts, la suivante viendrait après sept lots, au lieu des cinq que Théo a fixés. Déjà arrivé
aux revues tenues à L-0096 et à L-0101 ; le journal l'avait noté sans l'ouvrir.

## Satisfait quand

- [x] la revue suivante vient au rythme réglé, que des lots soient ouverts ou non quand la précédente se tient
