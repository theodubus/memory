<!-- socle: couche=backlog zone=publique -->
# T-0254 — La fin de tour juge le statut du lot dans l'arbre, non la clôture lancée

> statut : fait · origine : J-2026-12-05-A · besoin : B-0415 · lu : backlog@c68c35ac · ref : ce commit

La fin de tour lit le statut du lot de la marque dans l'arbre ; un lot
qui n'est plus clos retire la marque. Un lot introuvable garde
l'exigence.

## Fait quand

- [x] `test_une_cloture_defaite_avant_la_fin_du_tour_n_exige_pas_la_feuille` (`tests/test_suite_du_projet.py`) échoue sur le commit parent et passe
