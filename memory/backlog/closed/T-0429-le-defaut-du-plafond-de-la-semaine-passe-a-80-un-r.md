<!-- socle: couche=backlog zone=publique -->
# T-0429 — Le défaut du plafond de la semaine passe à 80 %, un réglage existant gardé

> statut : fait · origine : J-2026-12-29-G · besoin : B-0556 · lu : backlog@be10455c · ref : ce commit

Un commit : `PLAFONDS` de `engine/socle/handoff.py`, les deux modèles de la politique, le skill `socle-handoff` dans les deux langues et sa copie d'ici, le guide, la
référence, `FORMAT.md`, l'architecture, la note de version.

Neuf tests affirment 75 %, relevés le 29 décembre par un essai dans un clone jetable, et un dixième perd son cas limite ; leurs valeurs ne changent qu'avec
l'accord de Théo, demandé dans la conversation (J-2026-12-29-G).

La question posée à Théo, chaque test avec sa valeur avant et après, tous dans `tests/test_passation.py` sauf le dernier, dans `tests/test_skills.py` :

| Test | Avant | Après |
| --- | --- | --- |
| `test_un_lot_qui_tient_part_la_minute_qui_suit` | « sous 75 % » | « sous 80 % » |
| `test_la_fenetre_de_cinq_heures_qui_bloque_recule_le_depart_a_sa_remise_a_zero` | « sous 75 % » | « sous 80 % » |
| `test_la_semaine_qui_bloque_recule_le_depart_a_sa_remise_a_zero` | 72 + 5 = 77, au-delà de 75 % | 77 + 5 = 82, au-delà de 80 % |
| `test_a_la_remise_a_zero_des_cinq_heures_la_semaine_se_rejuge` | semaine à 72 % | semaine à 77 % |
| `test_les_bornes_sont_comprises` | semaine à 70 % | semaine à 75 % |
| `test_un_lot_qui_ne_tient_dans_aucune_fenetre_entiere_est_refuse` | 76 refusé, 75 accepté | 81 refusé, 80 accepté |
| `test_l_heure_demandee_par_l_humain_s_ecrit_et_la_garde_l_imprime` | 80 refusé, 75 accepté | 81 refusé, 80 accepté |
| `test_sous_un_plafond_regle_a_100_une_semaine_a_90_ne_recule_pas_le_depart` | « au-delà de 75 % » | « au-delà de 80 % » |
| `test_les_gabarits_de_la_politique_nomment_le_plafond_de_la_semaine` | `week_ceiling = 75` | `week_ceiling = 80` |
| `test_le_moment_ses_seuils_et_les_bornes` | « 75 % », en français et en anglais | « 80 % » |

## Fait quand

- [x] un test : sans réglage, une semaine à 75 % et un lot de 5 points partent tout de suite, 76 % attend la remise à zéro
- [x] un test : une politique qui dit 75 garde 75
