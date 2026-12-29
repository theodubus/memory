<!-- socle: couche=demandes zone=publique -->
# D-0397 — Autoriser les dix tests qui affirment l'ancien plafond de 75 % de la semaine à passer à 80 %

> date : 2026-12-29 · forme : séance

## Question posée

Autoriser les dix tests, qui affirment l'ancien plafond de 75 % de la semaine, à passer à 80 % (D-0396) : neuf dans `tests/test_passation.py`, un dans `tests/test_skills.py`, chacun avec sa valeur avant et après dans T-0429 :

- `test_un_lot_qui_tient_part_la_minute_qui_suit` : « sous 75 % », puis « sous 80 % » ;
- `test_la_fenetre_de_cinq_heures_qui_bloque_recule_le_depart_a_sa_remise_a_zero` : « sous 75 % », puis « sous 80 % » ;
- `test_la_semaine_qui_bloque_recule_le_depart_a_sa_remise_a_zero` : 72 + 5 = 77 au-delà de 75 %, puis 77 + 5 = 82 au-delà de 80 % ;
- `test_a_la_remise_a_zero_des_cinq_heures_la_semaine_se_rejuge` : semaine à 72 %, puis à 77 % ;
- `test_les_bornes_sont_comprises` : semaine à 70 %, puis à 75 % ;
- `test_un_lot_qui_ne_tient_dans_aucune_fenetre_entiere_est_refuse` : 76 refusé et 75 accepté, puis 81 refusé et 80 accepté ;
- `test_l_heure_demandee_par_l_humain_s_ecrit_et_la_garde_l_imprime` : 80 refusé et 75 accepté, puis 81 refusé et 80 accepté ;
- `test_sous_un_plafond_regle_a_100_une_semaine_a_90_ne_recule_pas_le_depart` : « au-delà de 75 % », puis « au-delà de 80 % » ;
- `test_les_gabarits_de_la_politique_nomment_le_plafond_de_la_semaine` : `week_ceiling = 75`, puis `week_ceiling = 80` ;
- `test_le_moment_ses_seuils_et_les_bornes` (`tests/test_skills.py`) : « 75 % », puis « 80 % », en français et en anglais.
