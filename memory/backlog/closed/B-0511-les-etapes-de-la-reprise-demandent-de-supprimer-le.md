<!-- socle: couche=backlog zone=publique -->
# B-0511 — Les étapes de la reprise demandent de supprimer les branches même quand la politique du projet coupe cette suppression

> statut : fait · origine : J-2026-12-22-AO · lu : backlog@5d77ef5d · ref : ce commit

Vu chez JustCook (`docs/fabrication/justcook/mise-a-jour-2026-12-22-soir.md`) : une
consigne de Théo y interdit de supprimer des branches, et les étapes que la
garde imprime à la reprise demandent `prune-branches` sans exception. L'agent
l'a lancée contre la consigne ; seul GitHub a refusé.

La politique a le réglage qui le dit au socle (`[irreversible]
prune_branches`), et la commande lui obéit ; les étapes de la reprise ne le
lisent pas. Une consigne écrite en toutes lettres, le socle ne peut pas la
comprendre : chez JustCook, Théo pose le réglage dans la politique, le compte
rendu de la 0.3.2 le lui dira.

## Satisfait quand

- [x] Sous une politique qui coupe la suppression des branches, la reprise ne la demande plus
