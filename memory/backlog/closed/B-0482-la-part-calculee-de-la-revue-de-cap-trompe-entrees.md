<!-- socle: couche=backlog zone=publique -->
# B-0482 — La part calculée de la revue de cap trompe : « entrées ouvertes » compte tout ce qui s'est ouvert pendant la fenêtre, et la réserve ne voit pas un besoin qui y est entré puis en est sorti

> statut : fait · origine : J-2026-12-21-X · ref : B-0466, J-2026-12-21-A, J-2026-12-21-P, J-2026-12-21-AB · lu : backlog@ec8caed0

Vu en usage réel le 21 décembre, à la première revue de cap de chess
(son constat 29 et sa deuxième gêne de la revue,
`docs/fabrication/chess/mise-a-jour-2026-12-21.md`). Le dossier écrit
« entrées ouvertes : 291 », qui compte toutes les entrées créées pendant
la fenêtre (220 faites, 1 abandonnée, 70 encore ouvertes), quand l'état
en dit 68 ouvertes ; le relecteur juge la convergence sur cette ligne
d'abord, et elle se lit « 291 ouvertes contre 221 closes ». Il écrit aussi
« réserve : sortis 0 » alors que deux besoins en sont sortis pendant la
fenêtre. Vérifié dans `part_calculee` (`engine/socle/direction.py`) :
« ouvertes », ce sont les entrées absentes de la mémoire de la dernière
revue ; la réserve se compare entre ses deux bouts, si bien qu'un besoin
entré puis sorti dans la fenêtre ne compte nulle part, et qu'à la
première revue, comparée à une mémoire vide, rien n'en sort jamais. Le
relecteur de chess a recompté, ce qui lui a coûté des appels ; celui de
l'atelier aussi, à la revue 22 (J-2026-12-21-P).

Satisfait par T-0332 (L-0097), avec une limite que sa revue a mesurée :
la réserve ne voit passer que les besoins qui ont porté le champ
`réserve` dans la fenêtre. Sur un historique où ce champ manquait, la
première revue compterait trop peu de sortis : sur tout l'historique de
l'atelier, 4 contre au moins 272, mais tous depuis ADR-0118. La limite
revient si elle se voit à une première revue.

## Satisfait quand

- [x] Chaque ligne de la part calculée se lit juste sans recompter : ce qui s'est ouvert pendant la fenêtre séparé de ce qui reste ouvert, et la réserve comptant les besoins qui y sont entrés ou en sont sortis pendant la fenêtre, à la première revue comme aux suivantes
