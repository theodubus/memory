<!-- socle: couche=backlog zone=publique -->
# B-0501 — Une entrée poussée avec son trou de gabarit bloque tout push : un contrôle la refuse, l'autre interdit d'y toucher

> statut : fait · origine : J-2026-12-22-AE · ref : T-0350, ADR-0163@f2502484, ADR-0165, J-2026-12-22-AJ · lu : backlog@5378f552

Vu chez turtle_survival le 22 décembre
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-soir.md`), à la
mise à jour qui lui apportait `memoire.gabarit` (T-0350) : une entrée du
journal, poussée le jour même sur sa branche, avait gardé son trou devant le
vrai texte. Le contrôle nouveau la refuse contre la branche par défaut,
l'ajout seul interdit de la corriger contre la branche poussée ; la demande
de la mise à jour, refusée avec elle, ne pouvait donc plus partir, ni aucune
tolérance, qui ne se commite que sous une demande poussée. La revue de L-0108
avait imaginé le cas, écarté faute d'avoir été vu (J-2026-12-22-AA).

## Satisfait quand

- [x] Un projet qui a poussé une entrée au trou oublié la corrige et pousse, sans tolérance ni geste de l'humain
