<!-- socle: couche=backlog zone=publique -->
# T-0424 — Le dossier de la revue de cap propose le dernier lot clos, jamais un lot ouvert

> statut : fait · origine : J-2026-12-28-C · besoin : B-0551 · après : D-0389 · lu : backlog@507e081d · ref : ce commit

La valeur que propose le dossier ne laisse hors du compte aucun lot encore ouvert, sans recompter ceux que la revue a déjà vus. Le `trié`
des besoins, qui part de la même fonction, garde sa règle.

Un test affirme le contraire : `test_la_valeur_a_ecrire_est_le_plus_haut_lot_ouvert_ou_clos`. D-0389 demande de le changer. La valeur : le
dernier lot clos, suivi des lots encore ouverts d'un numéro plus petit ; le plus haut du champ est le seuil, les autres comptent une fois
clos. `FORMAT.md` et le skill de la revue de cap le disent aussi.

## Fait quand

- [x] un test : deux lots ouverts au moment de la revue, clos ensuite, comptent tous deux ; ceux clos avant elle, aucun
- [x] sans lot ouvert, la valeur ne change pas
