<!-- socle: couche=backlog zone=publique -->
# L-0141 — Lot JA-0006 — deux défauts vus dans 3D-chess et turtle_survival : le rappel du contexte que l'agent filtre, les noms de tests coupés à l'apostrophe

> statut : fait · origine : J-2026-12-30-A · après : T-0436, T-0437 · lu : backlog@118634db · utilisation-début : 6 % @ 2026-12-30T05:40:00Z, 56 % @ 2027-01-04T02:00:00Z · ref : ce commit · utilisation-fin : 18 % @ 2026-12-30T05:40:00Z, 57 % @ 2027-01-04T02:00:00Z

Deux défauts vus par des projets équipés sur la 0.7.0, sans fichier commun : ce qui les réunit est la version qui les corrige. La description de la pull request dit `Closes #248` et
`Closes #249`. T-0436 touche le hook de l'agent : sa preuve d'usage est dans B-0561 (ADR-0098@3081a5ed).

## Revues

### Passe 1 — 2026-12-30

Commits : 6c41fd8e..36f172b5 + arbre de travail a9efcac83f7c
- Bloquant : après un compactage, le rappel se taisait jusqu'au palier suivant quand il avait été fait près du seuil ; ADR-0206 promettait l'inverse.
- Ouvre : rien
