<!-- socle: couche=demandes zone=publique -->
# D-0372 — Abandonner deux protections liées à la mémoire privée retirée, et supprimer ou changer les autres tests qui la citaient

> date : 2026-12-23

## Décision demandée

Abandonner deux protections du 10 octobre qui servaient la mémoire privée, et pour cela comme pour le reste du retrait : supprimer 66 tests, en changer 32, et retirer une étape de la CI, les vérifications que GitHub lance à chaque envoi.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets. Une suite de tests vérifie qu'il marche ; l'agent n'en supprime jamais un sans toi.

**Le chantier.** Le 23 décembre, tu as demandé de retirer du socle ses deux anciens modes de mémoire privée : le second dépôt, qui rangeait la mémoire d'un projet public dans un dépôt privé à côté, et la mémoire chiffrée dans le dépôt même. Aucun projet ne s'en sert, et chaque changement du socle fait tourner leurs tests pour rien. Ton projet Alarme fera autrement : tout reste dans son dépôt privé, et une copie de son code seul devient publique. Le retrait est écrit, un autre agent l'a relu, et les tests qui restent passent ; il n'est pas fusionné.

**La question.** Le 10 octobre, tu avais choisi deux protections, pour qu'un projet public ne laisse rien fuir de sa
mémoire privée. Rien n'oblige à les retirer avec elle : c'est un choix, que l'agent te propose.

- **La relecture avant publication** : tu pouvais demander à relire chaque envoi vers un dépôt public. Aucun projet ne
  l'a activée.
- **La recherche de noms privés dans les messages** : le socle refusait un message de commit, un nom de branche ou une
  pull request qui citait un nom de ta liste, un client par exemple. Dans un dépôt privé comme Alarme, ces messages
  restent privés, et la copie publique ne les emporte pas.

**Ce qui protège encore la copie d'Alarme** : la même recherche, dans chaque fichier de code et son nom, dès que
l'agent l'écrit ; ta liste ; et la copie elle-même, qui n'emportera ni mémoire, ni message, ni historique.

Le reste ne demande pas de choix : des tests de fichiers partagés, et l'étape de la CI de ce dépôt qui irait chercher
un second dépôt. Elle est posée partout et n'a jamais servi, faute de second dépôt.

## Éléments cités

- D-0369@f2304c18 — ton accord du 23 décembre pour retirer les deux modes
- D-0006@9f157dc4 — ton choix du 10 octobre : la relecture avant publication
- D-0008@b867c2ea — ton choix du 10 octobre : chercher les noms privés dans les messages aussi
- `.github/workflows/socle.yml` sha256:c637d0e0115f89ef

Les tests supprimés, dont 11 pour ces deux protections :

- **`test_autotest`** (1) : `test_une_origine_privee_se_prepare_une_fois_sur_plusieurs_fils`
- **`test_branches_jetables`** (1) : `test_la_memoire_privee_reste_jugee_sur_une_branche_jetable`
- **`test_commits_hors_du_hook_avant_commit`** (1) : `test_le_message_d_un_revert_d_agent_se_juge_comme_dans_commit_msg`
- **`test_consignes`** (5) : `test_la_consigne_privee_aussi`, `test_une_consigne_privee_d_avant_la_plage_reste_exigee_avec_son_empreinte`, `test_une_consigne_privee_nee_dans_la_plage_s_y_cite_sans_empreinte`, `test_les_consignes_ne_sont_privees_que_si_la_politique_les_nomme`, `test_nommees_par_la_politique_elles_s_ecrivent_dans_la_zone_privee`
- **`test_format_3`** (2) : `test_un_sujet_bascule_comme_une_decision`, `test_un_sujet_clos_bascule_parmi_les_clos`
- **`test_initialisation`** (6) : `test_compagnon_sans_clone_le_dit`, `test_chiffre_pose_le_filtre`, `test_la_politique_du_gabarit_reecrite`, `test_la_memoire_privee_s_ajoute_a_un_projet_installe`, `test_une_memoire_privee_deja_choisie_n_est_pas_reecrite`, `test_avec_une_memoire_privee_le_cadrage_s_archive_en_prive`
- **`test_langue`** (1) : `test_une_bascule_en_anglais`
- **`test_passation`** (1) : `test_un_lot_prive_ne_se_nomme_pas`
- **`test_prive`** (43) : `test_rien_de_configure`, `test_un_fichier_prive_commite_sans_mode_est_public`, `test_les_fichiers_de_la_zone_privee`, `test_zone_et_lisibilite`, `test_disponible_et_au_verrou`, `test_ajout_seul_relit_la_memoire_privee_a_la_base`, `test_une_entree_privee_restee_a_son_gabarit_se_juge_contre_la_base_privee`, `test_verrou_perime`, `test_changement_prive_hors_commit`, `test_fichier_prive_force_dans_le_depot_public`, `test_clone_absent_est_indisponible`, `test_commande_verrouiller_puis_extraire`, `test_le_contenu_nouveau_est_prive_par_defaut`, `test_en_ci_un_constat_prive_est_masque`, `test_en_ci_le_detail_d_un_constat_prive_est_masque_aussi`, `test_commite_chiffre_lu_en_clair`, `test_sans_la_cle_la_memoire_est_indisponible`, `test_une_reponse_privee_ne_rend_pas_la_memoire_illisible`, `test_la_liste_des_termes_dechiffree_est_lisible`, `test_la_liste_des_termes_commitee_en_clair`, `test_rien_ne_s_ecrit_a_l_aveugle_sans_la_cle`, `test_commite_en_clair_sans_filtre`, `test_sans_cle_indisponible`, `test_avec_cle_au_verrou_sans_rien_reveler`, `test_fuite_dans_un_fichier_public_et_un_message`, `test_un_bloc_de_code_et_une_archive_sont_publics`, `test_le_nom_d_un_fichier_ou_d_une_branche`, `test_le_hook_lit_les_noms_et_les_fichiers_publies`, `test_le_fichier_publie_se_lit_depuis_le_dossier_courant_de_l_agent`, `test_la_correction_d_une_pull_request_se_lit_comme_son_ouverture`, `test_le_hook_avant_push_lit_le_nom_de_la_branche`, `test_hook_de_l_agent_et_message_de_commit`, `test_sans_reglage_rien_n_est_exige_mais_c_est_dit`, `test_par_lots_un_push_attend_la_relecture`, `test_aucune`, `test_privees_sur_decision`, `test_publiques_par_defaut`, `test_un_fichier_chiffre_n_a_pas_de_lien`, `test_un_geste_puis_les_deux_secrets`, `test_hors_mode_compagnon_refus`, `test_gestes_github_avec_leurs_pages`, `test_adresse_ssh_pour_la_ci`, `test_le_hook_la_refuse_a_l_agent`
- **`test_reserve`** (2) : `test_un_besoin_prive_d_avant_sans_raison_passe`, `test_un_besoin_prive_nouveau_sans_place_reste_refuse`
- **`test_revue`** (2) : `test_un_sujet_prive_n_est_pas_dans_le_dossier`, `test_un_fichier_prive_ne_se_donne_pas_quelle_que_soit_l_ecriture_de_son_chemin`
- **`test_revue_de_cap`** (1) : `test_un_lot_ouvert_abandonne_ou_bascule_ne_compte_pas`

Les tests changés, qui vérifient la même chose sans la mémoire privée :

- **`test_autotest`** (1) : `test_un_clone_de_l_origine_passe_par_le_protocole`
- **`test_cli`** (1) : `test_cmd_checks_liste_tous_les_controles_executes`
- **`test_consignes`** (4) : `test_une_consigne_se_lit_comme_une_entree_de_sa_couche`, `test_une_mention_nue_se_distingue_d_une_citation`, `test_l_etat_donne_la_ligne_de_resume_des_consignes_en_vigueur_et_pas_les_levees`, `test_les_consignes_viennent_juste_apres_le_chantier_actif_dans_leur_part`
- **`test_demarrage`** (4) : `test_la_derniere_entree_du_journal_au_dela_de_la_vingt_sixieme_du_jour`, `test_le_chantier_actif_dans_son_budget_n_est_jamais_coupe_quoi_que_pesent_les_autres`, `test_une_mise_a_jour_signale_un_budget_du_chantier_actif_au_dela_de_sa_part`, `test_une_couche_que_son_entree_suivante_ferait_deborder_se_dit_avec_sa_voie`
- **`test_format_3`** (1) : `test_le_sous_dossier_des_clos_est_du_backlog`
- **`test_garde`** (1) : `test_remise_en_etat_sous_une_demande_que_l_origine_n_a_jamais_eue`
- **`test_identifiants`** (1) : `test_le_numero_qui_suit_le_plus_grand`
- **`test_initialisation`** (1) : `test_rien`
- **`test_langue`** (4) : `test_tout_mot_ecrit_revient_a_sa_cle_interne`, `test_ce_que_le_moteur_ecrit_dans_chaque_langue`, `test_la_ci_posee_est_en_anglais`, `test_une_mise_a_jour_garde_le_nom_du_travail_en_place`
- **`test_memoire`** (3) : `test_identifiants_valides_seulement`, `test_les_chemins_de_la_memoire`, `test_couche_imposee_par_l_emplacement`
- **`test_passation`** (1) : `test_son_en_tete`
- **`test_prive`** (2) : `test_liste_et_recherche`, `test_un_terme_sous_ses_variantes`
- **`test_renommages`** (2) : `test_une_commande_de_l_humain_se_reconnait_sous_son_nom`, `test_l_etat_l_identifiant_l_empreinte_et_l_archivage`
- **`test_reponse_avant_le_lot`** (1) : `test_le_parent_de_l_ajout_suit_un_renommage`
- **`test_revue_de_cap`** (1) : `test_sans_revue_au_journal_tous_les_lots_clos_comptent`
- **`test_skills`** (3) : `test_l_installeur_les_pose_et_la_politique_les_protege`, `test_dans_les_deux_langues_ils_passent_leurs_controles`, `test_chaque_skill_du_produit_laisse_sa_marge_sous_son_plafond`
- **`test_suite_du_projet`** (1) : `test_la_ci_posee_ecrit_le_rendu_markdown_dans_le_resume_de_son_execution`

## Où regarder

- [La décision qui dit ce qui part et ce qui reste](https://github.com/theodubus/memory/blob/c9b06af090afcb11cddac48a62530527df651640/memory/decisions/ADR-0178-le-socle-n-a-plus-de-memoire-privee-il-garde-les-t.md) : son point 3 dit ce que la recherche juge encore.

## Options

- **`valider`** (recommandée). Effort pour toi : aucun autre. Risque : un nom privé écrit dans un message d'un dépôt
  privé n'est plus signalé. Réversible : l'historique garde tout.
- **`refuser`**. Effort : dire à l'agent laquelle garder, ou les deux ; il la rend, et te repose le reste. Risque : dans
  Alarme, il serait arrêté chaque fois qu'il nomme un client dans un message privé. Réversible.

## Conséquences

- **Si tu valides**, avec l'autre demande : l'agent fusionne le retrait, puis commence la copie publique d'Alarme.
- **Si tu refuses**, même en validant l'autre : rien n'est fusionné tant que tu n'as pas dit quelle protection garder.
- **Sans réponse** : rien n'est fusionné, et la copie publique attend.

## Recommandation

Valider. Vérifié : les tests qui restent passent, comme l'essai de chaque contrôle sur un projet fabriqué. Supposé :
qu'un dépôt privé reste privé ; rendu public un jour, ses anciens messages le seraient aussi, sans relecture.

## Réponses possibles

- `valider` — les deux protections partent, ces tests avec elles, et la CI perd son étape
- `refuser` — l'agent garde celle que tu lui diras
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit
