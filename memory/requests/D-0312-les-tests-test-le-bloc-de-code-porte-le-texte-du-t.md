<!-- socle: couche=demandes zone=publique -->
# D-0312 — Les tests test_le_bloc_de_code_porte_le_texte_du_terminal et test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon suivent la feuille de route sans coupure du format markdown (T-0318)

> date : 2026-12-20 · forme : séance

## Question posée

Question 3, posée par la session d'avant à la clôture de L-0088, le 19 décembre. Valides-tu deux valeurs attendues, pour la feuille de route sans coupure (T-0318) ? Les deux tests sont dans `tests/test_suite_du_projet.py` :
- `test_le_bloc_de_code_porte_le_texte_du_terminal` : avant, le bloc porte le texte coupé à 48 caractères ; après, le même texte sans coupure.
- `test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon` : avant, la ligne coupée « nothing ready, » ; après, la ligne entière.
- Le terminal garde sa coupure. Oui : je le fais ; non : la feuille de route reste coupée.
