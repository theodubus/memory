<!-- socle: couche=demandes zone=publique -->
# D-0267 — Autoriser T-0261 à changer cinq tests : la tâche prête dit son besoin, dans l'état et sous Maintenant dans la feuille de route

> date : 2026-12-06

## Décision demandée

Autoriser T-0261 à changer les valeurs attendues de cinq tests, nommés plus bas, où une tâche prête s'affiche sans son besoin : dans l'état, la ligne « tâche prête » ajoute son besoin ; dans la feuille de route, sous « Maintenant », une ligne « besoin : » précède la tâche prête.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un agent de code travaille seul sur un projet, comme chess : sa mémoire, son backlog de besoins et de tâches, et deux vues calculées, l'état que lit l'agent au démarrage et la feuille de route que lit l'humain.

**Le chantier.** Le 5 décembre, tu as fait reprendre le socle sur les retours de chess et de turtle_survival, rangés dans le jalon des corrections. Un besoin y dit le but, une tâche le travail qui le sert ; une tâche est prête quand rien de ce qu'elle attend n'est ouvert.

**La question.** Le 4 décembre, tu as relevé chez chess une tâche prête montrée par son seul titre, sans le besoin qu'elle sert, quand une autre tâche du même besoin était prête aussi : on voit une tâche sans savoir à quoi elle sert. T-0261 ajoute le besoin et le nombre des autres prêtes ; cinq tests affirment l'affichage d'aujourd'hui.

Le format nouveau, le même en anglais (`need` pour `besoin`) :

- Dans l'état, « tâche prête : T — titre » devient « tâche prête : T — titre (besoin B) », et « tâche prête : T — titre (priorité haute) » devient « tâche prête : T — titre (besoin B, priorité haute) ». Une tâche sans besoin ouvert garde sa ligne.
- Dans la feuille de route, sous « Maintenant », sans lot en cours, la ligne « prête : titre (T) » devient deux lignes, comme pour un lot en cours : « besoin : titre (B) », puis, en retrait, « prête : titre (T) » ; puis, s'il y en a, « et 2 autres », les autres tâches prêtes de ce besoin.

Les tests, et ce qui y change :

- `test_ordre_donne_les_prets_le_prochain_jalon_et_ce_qui_lui_reste` (`tests/test_ordre.py`) : ses deux lignes « tâche prête » prennent leur besoin.
- `test_les_prets_se_rangent_par_priorite_et_les_basses_restent_a_part` (`tests/test_ordre.py`) : ses deux lignes « tâche prête » prennent leur besoin, l'une avant sa priorité haute.
- `test_les_messages_de_l_etat_disent_besoin_tache_lot_et_jalon_jamais_sujet` (`tests/test_structure.py`) : sa ligne « tâche prête », en français et en anglais, prend son besoin avant sa priorité haute.
- `test_les_listes_de_l_etat_derive_sont_plafonnees_et_ses_lignes_bornees` (`tests/test_demarrage.py`) : sa première ligne « tâche prête » prend son besoin avant sa priorité haute.
- `test_sans_lot_en_cours_la_premiere_tache_prete_sinon_rien_en_cours` (`tests/test_suite_du_projet.py`) : sous « Maintenant », dans le texte et dans le Markdown, la ligne « prête » devient les deux lignes « besoin » et « prête ».

Aucune autre valeur ne change : les tests qui cherchent le début d'une ligne « tâche prête » la trouvent encore.

## Éléments cités

- T-0261@657e20d1 — la tâche qui ajoute le besoin à la tâche prête, et qui a besoin de cette autorisation.
- B-0423@eea9b669 — le besoin, venu de chess : la tâche prête s'affiche sans son besoin ni les autres prêtes de ce besoin.

## Où regarder

- [tests/test_ordre.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/tests/test_ordre.py), [tests/test_structure.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/tests/test_structure.py), [tests/test_demarrage.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/tests/test_demarrage.py) et [tests/test_suite_du_projet.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/tests/test_suite_du_projet.py) : les cinq tests nommés, leurs lignes « tâche prête » et « prête ».
- [engine/socle/memory.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/engine/socle/memory.py) : la fonction `lignes_ordre`, qui écrit la ligne de l'état ; [engine/socle/roadmap.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/engine/socle/roadmap.py) : la fonction `texte`, qui écrit « Maintenant ».

## Options

- **Valider** : T-0261 se fait au lot qui la prend, avec ces cinq tests et sa note de version. Effort : une trentaine de lignes. Risque : la ligne de l'état s'allonge d'une quinzaine de caractères, sous sa borne ; la feuille, d'une ligne. Réversible : l'affichage se remet.
- **Refuser** : l'affichage reste ; B-0423 reste ouvert sans tâche.

## Conséquences

- Si tu valides : T-0261 entre au prochain lot qui touche l'état et la feuille ; B-0423 se clôt avec elle.
- Si tu refuses : T-0261 s'abandonne, et la tâche prête reste montrée sans son besoin.
- Sans réponse : T-0261 attend ; les autres tâches du jalon avancent sans elle.

## Recommandation

Valider. Vérifié : la ligne de l'état et la feuille n'affichent aujourd'hui que la tâche (`lignes_ordre`, `texte`) ; les cinq tests sont les seuls à en affirmer la forme exacte. Supposé : le besoin suffit à dire à quoi sert la tâche, sans son titre dans l'état ; la feuille, elle, donne son titre.

## Réponses possibles

- `valider` — T-0261 change l'affichage et les cinq tests nommés, dans le lot qui la prend.
- `refuser` — l'affichage et les cinq tests restent ; T-0261 s'abandonne.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
