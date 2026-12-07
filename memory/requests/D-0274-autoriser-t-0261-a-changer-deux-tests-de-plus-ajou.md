<!-- socle: couche=demandes zone=publique -->
# D-0274 — Autoriser T-0261 à changer deux tests de plus, ajoutés par T-0262 après D-0267, qui montrent la tâche prête au format validé

> date : 2026-12-07 · forme : séance

## Question posée

Autoriser T-0261 à changer deux tests de plus, ajoutés par T-0262 après D-0267, qui montrent une tâche prête au format que D-0267 a validé :

- `test_l_etat_signale_le_jalon_sans_rien_avant_la_tache_prete_hors_du_jalon` (tests/test_structure.py) : la ligne « tâche prête : T-0002 — L'entrée T-0002 » devient « tâche prête : T-0002 — L'entrée T-0002 (besoin B-0002) ».
- `test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon` (tests/test_suite_du_projet.py) : sous « Maintenant », la ligne « prête : L'entrée T-0002 (T-0002) » devient deux lignes, « besoin : L'entrée B-0002 (B-0002) » puis, en retrait, « prête : L'entrée T-0002 (T-0002) ».
