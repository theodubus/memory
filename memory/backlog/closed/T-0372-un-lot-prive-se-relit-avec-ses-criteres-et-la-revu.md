<!-- socle: couche=backlog zone=publique -->
# T-0372 — Un lot privé se relit avec ses critères, et la revue de cap se tient sur une mémoire privée

> statut : fait · origine : J-2026-12-23-N · besoin : B-0515 · lu : backlog@30630287 · ref : ce commit

La spécification de B-0515, point 1. `lot_de_la_revue` et `sujets_du_lot`
(`engine/socle/review.py`), `commit_de_l_entree` (`engine/socle/direction.py`).
`test_un_sujet_prive_n_est_pas_dans_le_dossier` reste vrai : le dossier d'un lot public
ne donne rien de privé.

## Fait quand

- [x] Un test : le dossier d'un lot privé donne ses tâches, leurs critères et les décisions privées qu'elles citent, et sa passe s'écrit dans le lot
- [x] Un test : le dossier d'un lot public ne donne toujours rien de privé
- [x] Un test : la revue de cap mesure sa fenêtre depuis une revue consignée dans un journal privé
