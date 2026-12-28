<!-- socle: couche=demandes zone=publique -->
# D-0394 — Valider les quatre textes français de la documentation, et les 21 tests qui les suivent

> date : 2026-12-28

## Décision demandée

Valides-tu les quatre textes français de la documentation du socle, le fait que 21 tests lisent désormais la référence au lieu du guide, et l'extension à ces textes d'une règle acceptée le 7 décembre ?

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : une mémoire et des contrôles automatiques, posés dans un projet de code, pour qu'un agent d'IA le mène dans la durée. Tu t'en sers dans tes projets, dont chess, et il est public.

**Le chantier.** Le 28 décembre, tu as demandé que la documentation dise mieux ce qu'est le socle et comment il fonctionne, puis validé un plan en quatre documents, en voulant « tout dire », chaque information à sa place. Les quatre sont écrits. Restent, après ta réponse, leur traduction en anglais, puis la version suivante du socle, qui publiera le tout ; d'ici là, rien de public ne change. Rien ne presse.

**La question.** Tu as demandé à relire ces textes avant leur fusion. Et 21 tests, des programmes qui vérifient entre autres que la documentation dit bien certaines règles, cherchaient dans le guide des phrases qui sont maintenant dans la référence : changer ce qu'un test vérifie demande ton accord.

Les quatre documents (les trois premiers se lisent en une demi-heure environ ; tu peux n'en lire qu'un et le dire) :

- **la page d'accueil**, `engine/README.md` (environ 1 150 mots) : ce qu'est le socle, ce qu'on y gagne, pour qui, toutes les fonctionnalités, l'installation ;
- **le guide**, `HELP.md` (environ 3 000 mots, tables comprises) : ce que tu fais et ce que tu dis à l'agent, rangé par ce que tu veux obtenir. Il en faisait 1 250 quand tu l'as validé en octobre, et 11 600 avant ce travail, chaque tâche y ayant ajouté sa règle ; le plan en visait 2 500 ;
- **le fonctionnement**, `HOW-IT-WORKS.md` (environ 2 800 mots, nouveau) : comment ça marche, et pour chaque protection, ce qu'elle arrête et ce qu'elle laisse passer ;
- **la référence**, `REFERENCE.md` (environ 12 400 mots, nouveau) : le détail de l'ancien guide, rangé par thème. Elle se consulte, elle ne se lit pas d'un bout à l'autre.

L'ancien guide comptait 80 paragraphes. Chacun a été suivi jusqu'à sa nouvelle place, et une table la donne. Puis un agent qui ne connaissait rien du projet a lu les trois premiers documents : il a su dire ce qu'est l'outil, comment s'en servir et jusqu'où s'y fier, et a fait corriger ce qui se contredisait. La référence, elle, n'a pas eu ce lecteur : seul son contenu a été comparé à l'ancien guide.

**Les tests.** Dans ces 21 tests, seul le nom du fichier lu change, de `HELP.md` (le guide) à `REFERENCE.md` ; les phrases qu'ils attendent sont les mêmes, au mot près. La plupart lisent aussi le guide anglais ; à la traduction, cette partie changera de la même façon, et ta réponse vaut pour elle. Accepter les textes sans ces tests ne se peut pas : ils échoueraient. Leurs noms, qui disent encore « le guide », ne changent pas. Les voici, par fichier, pour que ta réponse les couvre :

- `tests/test_attente_de_la_ci.py` : `test_le_skill_des_lots_attend_la_ci_du_commit_pousse_par_son_sha`
- `tests/test_consignes.py` : `test_la_parole_de_l_humain_se_range_selon_sa_nature`, `test_le_guide_et_les_skills_disent_ou_va_une_consigne_et_comment_elle_se_leve`, `test_une_parole_bornee_a_la_session_n_est_pas_une_consigne`
- `tests/test_contexte_de_la_session.py` : `test_ce_qui_en_sort_se_dit_ailleurs`
- `tests/test_copie_publique.py` : `test_de_la_liste_au_premier_push`, `test_les_deux_guides_disent_les_memes_commandes`
- `tests/test_garde.py` : `test_le_guide_dit_l_option_et_ses_conditions_et_agents_md_y_renvoie`
- `tests/test_installeur.py` : `test_elle_couvre_la_commande_du_guide_et_elle_seule`
- `tests/test_revue.py` : `test_le_guide_dit_les_lettres_des_entrees_importees_et_comment_citer_les_anciennes`, `test_le_guide_dit_qu_une_telle_case_se_verifie_par_ce_qu_elle_produit`, `test_le_guide_garde_le_modele_de_menace_du_hook`
- `tests/test_skills.py` : `test_chaque_passage_sorti_se_lit_au_guide_et_plus_dans_son_texte`, `test_l_attente_a_heure_bornee_et_le_reveil_d_un_travail_interrompu`, `test_l_autre_mode_pour_cette_fois_ne_change_pas_le_mode`, `test_la_passation_s_ecrit_avant_toute_fusion_et_le_guide_le_dit`, `test_le_guide_fait_lire_le_skill_dans_le_clone`, `test_les_instructions_et_le_guide_le_disent`, `test_les_instructions_et_le_guide_les_disent`, `test_les_reveils_d_une_session_archivee_se_disent_a_l_humain`, `test_les_reveils_restent_d_un_tour_a_l_autre`

**Une règle à étendre.** Le 7 décembre, tu as accepté que, dans ce dépôt seulement, un test qui affirme une phrase du guide se change sans te le demander, quand l'agent a récrit cette phrase. Cet accord ne couvre ni les 21 tests, qui gardent leur phrase et changent de fichier, ni la suite : les phrases sont maintenant dans la référence, qu'il ne nomme pas. Je propose de l'étendre à la référence et au fonctionnement.

- *Un exemple* : un test vérifie que la référence dit « deux lots au plus sans message de votre part ». Si l'agent récrit cette phrase, il change le test avec elle, sans demande.
- *Ce qui reste sous ton accord*, comme aujourd'hui : une phrase que le socle affiche lui-même, et les formats que tu as validés (celui de la mémoire, celui des demandes, les notes de version).
- *Le risque*, celui que tu avais accepté pour le guide : l'agent pourrait affaiblir une règle que tu as décidée, ou une limite que dit le fonctionnement. Aucun contrôle ne le verrait, seulement la relecture du lot, par l'agent ou par un autre, et la tienne.

## Éléments cités

- B-0547@87c0cd05 — le besoin : la documentation que lit l'humain ne dit plus ce qu'est le socle ni comment on s'en sert
- T-0418@a1e0eb9a — la tâche en cours : écrire les quatre textes français et te les soumettre
- T-0422@cfe650b3 — la tâche suivante : l'anglais, les skills qui citent le guide, et la règle étendue si tu valides
- D-0388@3618b659 — ta réponse du 28 décembre, qui valide le plan et demande de tout dire
- D-0281@5a8e9022 — ta réponse du 7 décembre : un test qui ne perd qu'une phrase du guide se change sans ton accord

## Où regarder

- [La page d'accueil](https://github.com/theodubus/memory/blob/9e7cfa568852b0e0d803810b35877bc40dc70122/engine/README.md) : te donne-t-elle envie, et dit-elle vrai ?
- [Le guide](https://github.com/theodubus/memory/blob/9e7cfa568852b0e0d803810b35877bc40dc70122/engine/socle/HELP.md) : y trouves-tu tes gestes habituels, et le ton te va-t-il ?
- [Le fonctionnement](https://github.com/theodubus/memory/blob/9e7cfa568852b0e0d803810b35877bc40dc70122/engine/socle/HOW-IT-WORKS.md) : les limites sont-elles dites assez franchement ?
- [La référence](https://github.com/theodubus/memory/blob/9e7cfa568852b0e0d803810b35877bc40dc70122/engine/socle/REFERENCE.md) : à survoler seulement ; un titre que tu ne comprends pas est un défaut
- [Le relevé](https://github.com/theodubus/memory/blob/9e7cfa568852b0e0d803810b35877bc40dc70122/docs/fabrication/releve-du-guide.md) : si tu veux savoir où est passé un paragraphe

## Options

1. **Valider les textes, les 21 tests et la règle étendue** (recommandé). Effort : la lecture, puis plus rien. Risque : faible, un texte se corrige à tout moment. Réversible.
2. **Demander des corrections.** Effort : me dire lesquelles, en vrac : avec `valider`, je les fais avant la fusion et te donne le lien de ce qui a changé ; avec `refuser`, je reprends le texte et te le soumets de nouveau. Risque : la version suivante attend, sans gêne pour tes projets. Réversible.
3. **Valider sans étendre la règle.** Effort : l'écrire avec `valider` (« valider, sauf la règle »). Risque : une demande de plus chaque fois qu'une phrase de la référence testée change. Réversible.

## Conséquences

- Si tu valides : la pull request se fusionne, puis l'anglais se fait ; la version suivante publie le tout.
- Si tu refuses : rien ne se fusionne, l'ancien guide reste en place, et je reprends les textes selon ce que tu dis.
- Sans réponse : la pull request reste ouverte. Ses vérifications automatiques restent rouges, exprès : un contrôle refuse un test changé tant que tu ne l'as pas accepté. La version suivante attend.

## Recommandation

`valider`, avec tes corrections s'il y en a.

- **Vérifié** : les 80 paragraphes de l'ancien guide ont leur place ; les 21 tests passent sur la référence sans qu'une phrase attendue ait changé ; les quatre schémas (un sur la page d'accueil, trois dans le fonctionnement) s'affichent ; les affirmations nouvelles ont été comparées au code, et cinq corrigées.
- **Supposé** : que la longueur du guide te convient, et que la référence se comprend, qu'aucun lecteur neuf n'a lue.

## Réponses possibles

Dans la conversation, ici ou dans une session neuve :

- `valider` — les quatre textes, les 21 tests et la règle étendue ; un commentaire peut corriger ou retirer un point
- `refuser` — rien ne change, les textes sont à reprendre
- `contexte-insuffisant` — la demande ne se comprend pas, à réécrire
