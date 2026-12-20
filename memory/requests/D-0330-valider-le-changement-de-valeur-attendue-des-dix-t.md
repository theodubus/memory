<!-- socle: couche=demandes zone=publique -->
# D-0330 — Valider le changement de valeur attendue des dix tests de la feuille de route que T-0324 nomme

> date : 2026-12-20 · forme : séance

## Question posée

Valider, ou non, le changement de valeur attendue de dix tests de tests/test_suite_du_projet.py. Ce changement est imposé par le bloc marqué diff, sans coupure, que tu as choisi (T-0324, D-0329). Le terminal garde ses 48 caractères, et les besoins d'un jalon restent à 3 espaces. Je les ai trouvés en prototypant le changement à part ; aucun autre test ne bouge.

Quatre tests où le bloc s'ouvre par diff au lieu de text, et porte le texte du terminal sans coupure, au lieu du texte coupé à 34 :
- test_un_besoin_pour_l_humain_ne_se_decoupe_pas
- test_le_bloc_de_code_porte_le_texte_du_terminal : aussi, la clôture allongée d'un titre qui contient trois accents graves s'ouvre par quatre accents graves suivis de diff.
- test_socle_roadmap_et_ses_options
- test_la_ci_posee_ecrit_le_rendu_markdown_dans_le_resume_de_son_execution : avant « besoin : Ajouter », puis « triple (B-0001) » sous sa colonne ; après « besoin : Ajouter triple (B-0001) » sur une ligne ; de même pour « reste : Écrire triple (T-0001) ».

Trois tests où une entrée que la coupure à 34 pliait tient sur sa ligne :
- test_seul_le_premier_jalon_est_deplie_all_les_deplie_tous : avant « 2. [0/1] L'entrée », puis « JA-0002 (JA-0002) » sous sa colonne ; après, les deux sur une ligne.
- test_sans_lot_en_cours_la_premiere_tache_prete_sinon_rien_en_cours : avant « besoin : L'entrée » puis « B-0001 (B-0001) », et « prête : L'entrée » puis « T-0002 (T-0002) » ; après, chacun sur une ligne.
- test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon : avant, l'alerte en anglais sur quatre lignes ; après, sur une seule.

Trois tests remplacés par leur contraire, ou mesurés hors du bloc :
- test_le_bloc_de_code_passe_a_la_ligne_a_34_caracteres_le_terminal_a_48 devient test_le_bloc_de_code_ne_passe_pas_a_la_ligne_le_terminal_a_48. Chaque entrée du bloc tient sur sa ligne, avec les mêmes mots qu'au terminal et les besoins à 3 espaces ; le terminal tient en 48. La constante de 34 caractères disparaît.
- test_la_feuille_coupee_a_34_collee_telle_quelle_passe_celle_sans_coupure_non devient test_la_feuille_sans_coupure_collee_telle_quelle_passe_celle_coupee_a_34_non. La fin de tour reconnaît la sortie du bloc sans coupure et celle du terminal ; elle refuse celle coupée à 34, comme elle refuse un résumé sous le titre.
- test_une_marque_large_compte_pour_deux_dans_la_largeur_du_bloc : il mesure le texte coupé à 34 que rend la fonction du terminal, et non plus le bloc, qui ne coupe plus. Ses valeurs ne changent pas.

Si tu valides, le lot suivant écrit la spécification, puis le code et ces tests. Si tu refuses, je reprends la question avec toi avant tout code.
