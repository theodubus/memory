<!-- socle: couche=backlog zone=publique -->
# T-0418 — La page d'accueil et le guide récrits pour l'humain, le détail rangé dans une référence, selon le plan que Théo valide

> statut : ouvert · origine : J-2026-12-28-A · besoin : B-0547 · ref : D-0388 · lu : backlog@8a978cb4

Les quatre textes du plan de B-0547, en français : la page d'accueil, le guide, le fonctionnement et la référence. Chaque affirmation se vérifie
contre le moteur en l'écrivant, jamais recopiée du guide actuel sans l'être ; les schémas se regardent rendus. Les textes vont ensuite à
Théo, par leurs liens, dans une demande qui nomme aussi les tests dont la phrase change de fichier.

## Où elle en est

Les quatre textes existent en premier jet, dans `docs/fabrication/passation-documentation/`, chacun sous son nom final suivi de `.txt` :
`README.md` va sous `engine/`, `HELP.md` (le guide), le fonctionnement (HOW-IT-WORKS) et la référence (REFERENCE) sous `engine/socle/`.
Essayés à leur place le 28 décembre : contrôles verts, aucun lien ni ancre morts. Ce dossier se retire en les posant, après la fusion de
la 232 : aucune correction n'attend leur validation (J-2026-12-28-D).

Reste, dans l'ordre :

1. Reporter dans la référence ce que L-0134 aura changé au guide, et corriger dans les quatre textes les phrases que ses tâches rendent fausses.
   Dire aussi dans le guide ce que l'humain fait d'une revue de cap : retenir ou écarter ses suggestions, en demander une quand il veut. Théo l'a
   demandé (J-2026-12-28-L) ; les trois autres textes la mentionnent déjà.
2. L'inventaire, paragraphe par paragraphe du guide d'avant, dans un relevé sous `docs/fabrication/` ; ce qui manque se replace. À dessein, la
   question d'intention et « vous n'avez pas à le lui dire » d'un défaut reçu sont dans le guide.
3. Vérifier contre le moteur les phrases neuves de la page d'accueil et du fonctionnement. Douteuse : « laisse la documentation dériver »,
   le moteur ne tenant que la mémoire et les documents déclarés (`[[docmap]]`).
4. Regarder les quatre schémas rendus ; puis le lecteur sans contexte, sur les trois premiers textes, et ses dix questions.
5. La demande à Théo, qui nomme les 21 tests ci-dessous : ils lisent la référence au lieu du guide, leurs phrases inchangées. Y proposer que
   la référence et le fonctionnement rejoignent les textes que suit le juge des phrases (`TEXTES_DE_L_AGENT`), sans quoi chaque règle
   déplacée redemanderait sa validation (D-0281, ADR-0136). L'anglais des mêmes tests suit sous la même demande (T-0422).

Les 21 tests, par fichier :

- `tests/test_attente_de_la_ci.py` : `test_le_skill_des_lots_attend_la_ci_du_commit_pousse_par_son_sha`
- `tests/test_consignes.py` : `test_la_parole_de_l_humain_se_range_selon_sa_nature`,
  `test_le_guide_et_les_skills_disent_ou_va_une_consigne_et_comment_elle_se_leve`, `test_une_parole_bornee_a_la_session_n_est_pas_une_consigne`
- `tests/test_contexte_de_la_session.py` : `test_ce_qui_en_sort_se_dit_ailleurs`
- `tests/test_copie_publique.py` : `test_de_la_liste_au_premier_push`, `test_les_deux_guides_disent_les_memes_commandes`
- `tests/test_garde.py` : `test_le_guide_dit_l_option_et_ses_conditions_et_agents_md_y_renvoie`
- `tests/test_installeur.py` : `test_elle_couvre_la_commande_du_guide_et_elle_seule`
- `tests/test_revue.py` : `test_le_guide_dit_les_lettres_des_entrees_importees_et_comment_citer_les_anciennes`,
  `test_le_guide_dit_qu_une_telle_case_se_verifie_par_ce_qu_elle_produit`, `test_le_guide_garde_le_modele_de_menace_du_hook`
- `tests/test_skills.py` : `test_chaque_passage_sorti_se_lit_au_guide_et_plus_dans_son_texte`,
  `test_l_attente_a_heure_bornee_et_le_reveil_d_un_travail_interrompu`, `test_l_autre_mode_pour_cette_fois_ne_change_pas_le_mode`,
  `test_la_passation_s_ecrit_avant_toute_fusion_et_le_guide_le_dit`, `test_le_guide_fait_lire_le_skill_dans_le_clone`,
  `test_les_instructions_et_le_guide_le_disent`, `test_les_instructions_et_le_guide_les_disent`,
  `test_les_reveils_d_une_session_archivee_se_disent_a_l_humain`, `test_les_reveils_restent_d_un_tour_a_l_autre`

## Fait quand

- [ ] chaque paragraphe du guide d'avant a sa place dans l'un des quatre textes, relevé par relevé
- [ ] chaque fonctionnalité de l'inventaire a sa ligne sur la page d'accueil, et son lien
- [ ] chaque protection que dit le fonctionnement a sa limite à côté d'elle
- [ ] la lecture d'un lecteur sans contexte est au journal, avec ce qu'elle a fait corriger
- [ ] la demande est poussée, et répondue
