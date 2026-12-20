<!-- socle: couche=demandes zone=publique -->
# D-0326 — Valider le changement de valeur attendue des dix tests de la feuille de route que T-0322 nomme

> date : 2026-12-20 · forme : séance

## Question posée

Valider, ou non, le changement de valeur attendue de dix tests de tests/test_suite_du_projet.py, qu'impose la feuille de route lisible sur ton téléphone (T-0322, D-0318) : le bloc de code coupé à 34 caractères, la suite de chaque ligne sous sa colonne, les besoins d'un jalon à 3 espaces au lieu de 9.
- test_seul_le_premier_jalon_est_deplie_all_les_deplie_tous, test_sans_lot_en_cours_la_premiere_tache_prete_sinon_rien_en_cours, test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon, test_socle_roadmap_et_ses_options, test_la_ci_posee_ecrit_le_rendu_markdown_dans_le_resume_de_son_execution : leurs lignes du bloc passent à la ligne à 34 caractères, la suite sous sa colonne, et les besoins d'un jalon passent de 9 à 3 espaces (avant : « besoin : L'entrée B-0001 (B-0001) » sur une ligne ; après : « besoin : L'entrée », puis « B-0001 (B-0001) » sous sa colonne).
- test_le_travail_hors_jalon_est_sous_maintenant_et_nulle_part_ailleurs : il compte « (B-0002) » une fois dans le bloc, au lieu de « L'entrée B-0002 », que la coupure sépare.
- test_un_besoin_pour_l_humain_ne_se_decoupe_pas et test_le_bloc_de_code_porte_le_texte_du_terminal : le bloc comparé au texte coupé à 34, besoins à 3 espaces, au lieu du texte du terminal (48 caractères) ou du texte sans coupure.
- test_le_bloc_de_code_ne_passe_pas_a_la_ligne_le_terminal_si et test_la_feuille_sans_coupure_collee_telle_quelle_passe : remplacés par leur contraire, le bloc coupé à 34 caractères, sa suite sous sa colonne, les besoins à 3 espaces, le terminal gardant 48.
