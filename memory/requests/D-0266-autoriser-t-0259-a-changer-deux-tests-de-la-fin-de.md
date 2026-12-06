<!-- socle: couche=demandes zone=publique -->
# D-0266 — Autoriser T-0259 à changer deux tests de la fin de tour : un message qui nomme trois jalons en prose ne recopie plus la feuille de route ; seule sa forme, en rangs numérotés ou en comptes, la recopie

> date : 2026-12-06

## Décision demandée

Autoriser T-0259 à changer, dans `tests/test_suite_du_projet.py`, les tests `test_trois_etapes_nommees_sont_recopiees_le_prochain_jalon_seul_ne_l_est_pas` et `test_trois_etapes_nommees_sont_refusees_un_recap_qui_ne_nomme_que_le_prochain_jalon_passe` : leurs messages en prose passent désormais, et chacun prend un nom qui dit la règle nouvelle.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un agent de code travaille seul sur un projet, comme chess : sa mémoire, son backlog, ses contrôles, et les hooks qui jugent chaque fin de tour de l'agent.

**Le chantier.** Le 5 décembre, tu as fait reprendre le socle sur les retours de chess et de turtle_survival, rangés dans le jalon des corrections. Le 28 novembre, tu avais voulu que la feuille de route, la suite du projet que calcule `socle roadmap`, arrive à l'humain telle que la commande la calcule, jamais recopiée à la main : la fin de tour refuse depuis un dernier message qui la redonne sous une autre forme.

**La question.** Chess a vu ce refus tomber à tort deux fois de suite, le 3 décembre : une réponse qui recommandait un ordre de jalons à te faire valider a été refusée comme une recopie, et l'agent a dû coller la sortie dans un message à part, sans rien apporter. T-0259 resserre la règle, et deux tests affirment l'ancienne.

Aujourd'hui, sans la ligne de titre de la sortie, un message est jugé recopie s'il a une ligne qui porte un compte d'avancement (`[1/4]`) et un identifiant du backlog, ou s'il nomme, n'importe où, au moins trois des étapes que la sortie numérote sous « Ensuite », des jalons en pratique. Après T-0259, la seconde voie ne compte que les étapes nommées sur des lignes de rang numérotées (`1. …`, `2. …`), la forme de la sortie ; un message qui les cite en prose passe. Les comptes d'avancement ne changent pas.

Les valeurs qui changent ; J1 à J4 y désignent les identifiants des jalons fictifs de la maquette des tests :

- Dans `test_trois_etapes_nommees_sont_recopiees_le_prochain_jalon_seul_ne_l_est_pas`, les messages « Ensuite : J1, puis J2, J3 et J4. » et « J2 J3 J4 » rendaient une recopie des étapes nommées ; ils n'en rendent plus. Le même texte en trois lignes numérotées (« 1. J1 », « 2. J2 », « 3. J3 ») reste une recopie de ces trois étapes. Le test devient `test_trois_etapes_en_rangs_numerotes_sont_recopiees_en_prose_non`.
- Dans `test_trois_etapes_nommees_sont_refusees_un_recap_qui_ne_nomme_que_le_prochain_jalon_passe`, le récap « Ensuite : J1, puis J2 et J3. » était refusé, la raison nommant « (les étapes J1, J2, J3) » ; il passe. Le même récap en lignes numérotées reste refusé, avec la même raison. Le test devient `test_trois_etapes_en_rangs_numerotes_sont_refusees_en_prose_elles_passent`.

Aucun autre test ne change ; la feuille de chess recopiée par ses comptes reste refusée.

## Éléments cités

- T-0259@70eff147 — la tâche qui resserre la règle de la recopie, et qui a besoin de cette autorisation.
- B-0421@0969740a — le besoin, venu de chess : un message qui discute l'ordre des jalons est refusé à tort.
- JA-0006@d265a50a — le jalon des corrections ; son critère 3 veut qu'aucun refus à tort ne revienne d'une séance à l'autre.

## Où regarder

- [tests/test_suite_du_projet.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/tests/test_suite_du_projet.py) : les deux tests, vers les lignes 798 et 958.
- [engine/socle/roadmap.py](https://github.com/theodubus/memory/blob/c82506ab21aae43c4b95f100ea7ad0f4fe07a55d/engine/socle/roadmap.py) : la fonction `recopie`, vers la ligne 511, qui fait la règle d'aujourd'hui.

## Options

- **Valider** : T-0259 change la règle et les deux tests dans le prochain lot. Effort : une dizaine de lignes. Risque : une recopie en prose (« ensuite tel jalon, puis tel autre, puis un troisième ») n'est plus attrapée ; la sortie elle-même, numérotée, l'est toujours. Réversible : la règle se remet.
- **Refuser** : la règle reste ; un message qui discute l'ordre de trois jalons continue d'être refusé, et l'agent colle la sortie à part.

## Conséquences

- Si tu valides : T-0259 entre au prochain lot ; B-0421 se clôt avec elle.
- Si tu refuses : T-0259 s'abandonne, B-0421 reste ouvert sans tâche, et le refus à tort continue chez chess.
- Sans réponse : T-0259 attend ; les autres tâches du jalon avancent sans elle.

## Recommandation

Valider. Vérifié : la règle d'aujourd'hui refuse tout message qui cite trois jalons, quelle qu'en soit la forme (`recopie`) ; chess en a vu deux refus de suite le 3 décembre, sur une réponse qui recommandait un ordre de jalons (son retour 7, au journal du 5 décembre). Supposé : cette réponse ne rangeait pas les jalons en lignes numérotées, ce que le retour ne dit pas (sinon, elle serait encore refusée) ; une recopie de la feuille garde ses rangs numérotés ou ses comptes. La prochaine séance de chess le montrera.

## Réponses possibles

- `valider` — T-0259 change la règle de la recopie et les deux tests nommés, renommés comme dit plus haut, dans le prochain lot.
- `refuser` — la règle et les deux tests restent ; T-0259 s'abandonne.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
