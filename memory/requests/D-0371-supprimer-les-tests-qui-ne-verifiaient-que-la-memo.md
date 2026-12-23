<!-- socle: couche=demandes zone=publique -->
# D-0371 — Supprimer les tests qui ne vérifiaient que la mémoire privée retirée du socle, avec leurs fichiers

> date : 2026-12-23

## Décision demandée

Supprimer les 144 tests qui ne vérifiaient que la mémoire privée retirée du socle, avec les 9 fichiers qui les contenaient.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets. Une suite de tests vérifie qu'il marche ; l'agent n'en supprime jamais un sans toi.

**Le chantier.** Le 23 décembre, tu as demandé de retirer du socle ses deux anciens modes de mémoire privée : le second dépôt, qui rangeait la mémoire d'un projet public dans un dépôt privé à côté, et la mémoire chiffrée dans le dépôt même. Aucun projet ne s'en sert, et chaque changement du socle fait tourner leurs tests pour rien. Ton projet Alarme fera autrement : tout reste dans son dépôt privé, et une copie de son code seul devient publique. Le retrait est écrit, un autre agent l'a relu, et les tests qui restent passent ; il n'est pas fusionné.

**La question.** Un test qui vérifie une fonction disparue ne peut plus passer. Ceux-ci vérifiaient le second dépôt (le
cloner, le garder à jour, y pousser), la conversion d'une mémoire publique en privée, et le passage d'une entrée de
l'une à l'autre. Aucune de ces fonctions n'existe plus. Une seconde demande, posée avec celle-ci, porte sur les tests
des autres fichiers, ceux de la mémoire chiffrée compris.

## Éléments cités

- D-0369@f2304c18 — ton accord du 23 décembre pour retirer les deux modes ; la liste des tests devait te revenir
- T-0379@6d155684 — la tâche qui fait le retrait

Les tests, fichier par fichier :

- **`test_bascule`** (16) : `test_par_defaut_tout_est_prive_sauf_les_demandes`, `test_la_politique_choisit_les_couches`, `test_sans_memoire_privee_rien_n_est_prive`, `test_new_suit_les_couches_et_la_consigne_de_l_humain`, `test_un_sujet_basculé_garde_son_identifiant_et_perd_son_texte`, `test_basculer_rend_ce_qu_il_a_fait`, `test_une_decision_basculee_change_de_fichier_et_ses_liens_restent_valides`, `test_en_ci_la_copie_privee_se_lit_a_la_revision`, `test_l_index_ne_montre_plus_l_entree_basculee`, `test_une_pierre_sans_copie_privee_est_un_effacement`, `test_une_copie_qui_ne_reprend_pas_le_texte_est_refusee`, `test_une_pierre_garde_ni_titre_ni_texte`, `test_une_entree_basculee_ne_change_plus`, `test_ce_qui_ne_se_bascule_pas`, `test_l_etat_du_demarrage_injecte_les_faits_prives`, `test_rien_ou_basculer`
- **`test_conversion`** (35) : `test_la_memoire_convertie_passe_les_controles`, `test_chaque_identifiant_prend_un_p_et_chaque_chemin_suit`, `test_les_identifiants_entre_guillemets_restent`, `test_un_ancien_numero_dit_mene_a_l_entree_privee`, `test_un_chemin_et_une_citation_lue_suivent_meme_entre_guillemets`, `test_chaque_reponse_garde_les_mots_de_l_humain`, `test_les_mots_de_l_humain_d_un_fichier`, `test_le_fichier_public_d_un_fichier_converti`, `test_un_document_public_qui_cite_une_entree_est_nomme`, `test_une_seconde_conversion_demande_une_autre_validation`, `test_hors_d_une_memoire_privee`, `test_sans_demande_validee`, `test_une_reponse_qui_ne_porte_plus_sur_sa_demande`, `test_ce_qui_manque_se_dit`, `test_deux_entrees_au_meme_etat_se_relisent`, `test_une_couche_que_la_politique_garde_en_public`, `test_un_mot_de_l_humain_change`, `test_une_reponse_changee`, `test_une_entree_du_journal_perdue`, `test_sans_la_demande_validee_rien_n_est_converti`, `test_la_base_ne_se_relit_convertie_que_sous_la_demande`, `test_une_vieille_validation_n_est_pas_ajoutee_par_la_conversion`, `test_une_entree_changee_sur_la_branche_avant_la_conversion`, `test_une_reponse_dont_la_demande_cite_une_entree_changee_avant_la_conversion`, `test_une_entree_close_avant_la_conversion_garde_les_reponses_et_le_journal`, `test_ce_qu_elle_nomme_a_change_avant_la_conversion`, `test_ce_qu_elle_nomme_n_a_pas_bouge`, `test_un_depot_neuf_dont_le_premier_commit_porte_la_memoire_publique`, `test_un_depot_neuf_dont_la_memoire_publique_n_a_jamais_ete_commitee`, `test_ce_que_le_depot_n_a_pas_devient_du_texte`, `test_convertie_apres_un_premier_commit_la_base_se_relit_de_meme`, `test_l_en_tete_et_l_entree_de_journal_sont_dans_la_langue_du_projet`, `test_le_p_d_un_identifiant_ne_compte_pas_au_budget`, `test_les_archives_privees_ne_sont_pas_de_la_documentation`, `test_une_reponse_privee_deja_vue_n_est_plus_a_citer`
- **`test_mise_en_place_privee`** (8) : `test_le_skill_anglais_dit_les_memes_commandes`, `test_l_accord_que_dit_le_skill_nomme_les_fichiers_proteges_qui_changent`, `test_la_mise_en_place_que_dit_le_skill_sur_un_projet_qui_a_une_memoire`, `test_la_mise_en_place_que_dit_le_skill_dans_un_depot_sans_commit`, `test_la_mise_en_place_que_dit_le_skill_sans_memoire_a_convertir`, `test_relancee_elle_ne_fait_pas_reculer_le_verrou`, `test_les_commandes_de_la_cle_se_lancent_hors_d_un_depot`, `test_les_couches_nommees_s_ecrivent_dans_la_section_deja_la`
- **`test_paroles_en_prive`** (15) : `test_une_decision_s_ecrit_dans_la_zone_privee`, `test_un_gabarit_de_demande_passe_en_prive`, `test_la_zone_demandee_l_emporte_sur_la_couche`, `test_l_approbation_de_l_humain_aussi`, `test_une_decision_n_approuve_que_les_fichiers_que_sa_question_nomme`, `test_l_initialisation_aussi`, `test_une_entree_nouvelle_en_public_est_refusee`, `test_un_depot_sans_commit_ne_publie_pas_la_memoire_qu_il_reprend`, `test_la_demande_de_la_conversion_s_ecrit_en_public`, `test_une_branche_deja_poussee_en_repart`, `test_une_entree_basculee_passe_tous_les_controles`, `test_le_chantier_actif_ne_s_ecrit_plus_en_public`, `test_un_fait_bascule_laisse_son_fichier_en_public`, `test_la_branche_qui_convertit_n_ecrit_plus_en_public_apres`, `test_une_memoire_pas_encore_convertie_vit_en_public`
- **`test_pousser_le_prive`** (6) : `test_la_branche_principale_du_prive_passe_sous_chaque_forme`, `test_la_meme_vers_le_depot_public_reste_refusee`, `test_forcer_supprimer_ou_tout_pousser_reste_refuse_vers_le_prive`, `test_hors_du_mode_compagnon_ou_sans_le_clone_rien_ne_change`, `test_depuis_le_clone_prive_rien_n_est_une_publication`, `test_depuis_le_clone_prive_gh_publie_quand_meme`
- **`test_prive_a_une_revision`** (17) : `test_une_vieille_validation_privee_n_est_pas_ajoutee_par_la_plage`, `test_sans_la_zone_privee_de_la_base_aucune_validation_privee_ne_compte`, `test_le_hook_avant_push_accepte_un_fichier_protege_valide_en_prive`, `test_une_reponse_privee_changee_est_refusee`, `test_le_depot_public_d_avant_un_fichier_prive`, `test_sans_la_cle_une_reponse_privee_n_est_pas_dite_modifiee`, `test_une_citation_deja_a_la_base_n_est_pas_rejugee_quand_l_entree_change`, `test_une_citation_de_la_plage_vaut_pour_la_version_de_son_commit`, `test_une_citation_neuve_et_fausse_est_refusee`, `test_une_entree_privee_d_avant_la_base_n_est_pas_nouvelle`, `test_le_hook_de_l_agent_juge_de_meme`, `test_un_index_prive_a_son_empreinte_et_change_avec_lui`, `test_une_entree_publique_cite_l_index_que_voit_une_session_sans_acces`, `test_elle_se_dit_indisponible_sans_rien_refuser`, `test_un_verrou_abime_ne_passe_pas_pour_une_zone_neuve`, `test_la_base_se_lit_avec_sa_zone`, `test_un_identifiant_prive_ne_s_y_ecrit_pas`
- **`test_recuperer_le_prive`** (14) : `test_le_demarrage_le_clone_au_verrou`, `test_l_adresse_de_la_politique_l_emporte_sur_celle_de_l_environnement`, `test_injoignable_l_etat_dit_la_commande`, `test_rien_ne_dit_plus_d_attacher_le_depot_prive_a_une_session_cloud`, `test_sans_adresse_c_est_a_l_humain_de_la_donner`, `test_en_ci_sans_cle_rien_ne_se_clone`, `test_un_verrou_perdu_rend_le_dernier_que_le_depot_a`, `test_le_depot_d_un_autre_projet_n_est_pas_garde`, `test_un_dossier_qui_n_est_pas_un_clone_reste`, `test_un_clone_qui_pend_est_coupe`, `test_extraire_un_commit_pousse_depuis_un_autre_clone`, `test_la_reprise_fait_suivre_le_verrou_jamais_l_inverse`, `test_la_garde_d_une_passation_le_dit`, `test_l_etat_garde_sa_ligne`
- **`test_tout_prive`** (23) : `test_un_lot_prive_se_relit_avec_ses_criteres`, `test_un_lot_public_ne_donne_rien_de_prive`, `test_le_lot_qui_convertit_la_memoire_n_ouvre_pas_ce_qu_elle_avait`, `test_la_memoire_privee_du_debut_du_lot_ne_se_lit_pas`, `test_la_revue_de_cap_part_d_une_revue_consignee_en_prive`, `test_le_commit_public_d_un_commit_prive`, `test_un_numero_qu_une_branche_du_depot_prive_a_pris`, `test_le_meme_numero_prive_pris_de_deux_cotes`, `test_la_branche_par_defaut_recue_les_deux_memoires_se_fusionnent`, `test_un_numero_d_avant_la_branche_ou_une_demande_repondue_ne_se_renumerote_pas`, `test_sans_la_memoire_privee_d_un_cote_rien_n_est_dit_pris`, `test_un_tour_de_travail_passe`, `test_la_memoire_privee_a_t_elle_change`, `test_sans_le_depot_prive_la_fin_de_tour_le_dit_et_ne_refuse_pas`, `test_les_deux_fichiers_requis_le_sont_en_prive`, `test_le_chantier_actif_prive_perime_se_dit`, `test_une_mise_a_jour_du_socle_ne_repose_rien_en_public`, `test_un_projet_neuf_tout_prive`, `test_un_projet_installe_qui_a_deja_une_memoire`, `test_quelques_couches_nommees`, `test_les_couches_se_lisent`, `test_un_choix_impossible_n_ecrit_rien`, `test_ce_qu_elle_refuse`
- **`test_verrou_pousse`** (10) : `test_refuse_tant_que_le_commit_prive_manque_puis_passe`, `test_une_branche_deja_poussee_avec_un_verrou_perdu_en_repart`, `test_un_commit_pousse_d_un_autre_clone_se_relit`, `test_un_clone_qui_ne_suit_qu_une_branche_voit_son_push`, `test_injoignable_le_refus_le_dit`, `test_un_depot_prive_injoignable_n_a_rien_perdu`, `test_sans_le_clone_ou_sans_distant_le_push_part_et_le_dit`, `test_seul_un_push_qui_envoie_un_verrou_est_juge`, `test_l_etat_dit_d_avancer_la_branche_principale_du_prive`, `test_avancer_le_verrou_dit_quoi_pousser`

## Où regarder

- [La décision qui dit ce qui part et ce qui reste](https://github.com/theodubus/memory/blob/c9b06af090afcb11cddac48a62530527df651640/memory/decisions/ADR-0178-le-socle-n-a-plus-de-memoire-privee-il-garde-les-t.md) : son point 1 liste ce qui part.

## Options

- **`valider`** (recommandée). Effort pour toi : aucun autre. Risque : perdre un test utile à autre chose ; l'agent qui
  a relu l'a cherché, sans en trouver. Réversible : l'historique garde tout.
- **`refuser`**. Effort : l'agent rend le code retiré. Risque : chaque changement du socle continue d'attendre ces
  tests. Réversible.

## Conséquences

- **Si tu valides**, avec l'autre demande : l'agent fusionne le retrait, puis commence la copie publique d'Alarme.
- **Si tu refuses**, même en validant l'autre : le retrait ne se fait pas.
- **Sans réponse** : rien n'est fusionné, et la copie publique attend.

## Recommandation

Valider. Vérifié : tous les tests qui restent passent. Supposé : qu'aucun projet hors des tiens n'utilise ces modes.

## Réponses possibles

- `valider` — ces tests sont supprimés
- `refuser` — ils restent, et le retrait ne se fait pas
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit
