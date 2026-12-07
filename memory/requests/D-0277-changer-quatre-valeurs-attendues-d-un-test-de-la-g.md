<!-- socle: couche=demandes zone=publique -->
# D-0277 — Changer quatre valeurs attendues d'un test de la garde, pour que la reprise sur la branche d'une autre session sans pull request ouverte ouvre la sienne (T-0271)

> date : 2026-12-07

## Décision demandée

Autoriser le changement des quatre valeurs attendues du test `test_sur_la_branche_d_une_autre_session_la_voie_d_adr_0129` (`tests/test_passation.py`), qui affirment le texte d'avant des étapes de la reprise, pour le texte qui dit aussi la voie sans pull request ouverte.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique et que reçoivent tes projets, chess et turtle_survival : la mémoire de l'agent, ses contrôles, et la passation d'une session de Claude Code à la suivante.

**Le chantier.** Le jalon en cours corrige ce que la mise à jour de chess a montré. Le 7 décembre, la reprise a trouvé sa passation sur la branche d'une session qui n'avait ouvert aucune pull request ; les étapes imprimées disaient d'attendre la fusion de « sa pull request », que tu aurais dû faire, et qui n'existait pas.

**La question.** Corriger ces étapes change leur texte, qu'un test affirme mot pour mot. Changer une valeur attendue d'un test demande ta validation : c'est la règle de la politique d'autonomie qui empêche l'agent d'affaiblir un test pour le faire passer.

La passation est la note qu'une session laisse à la suivante, avant de s'arrêter : la session d'avant ne travaille plus ensuite. La garde est la commande `socle handoff check` : elle vérifie que la passation est à jour, puis imprime les étapes numérotées que la session neuve suit. En session cloud, une session ne pousse que sur sa propre branche. Quand la passation est sur la branche d'une autre session, la règle décidée le 5 décembre dit : la session neuve « part » sa branche de l'autre (la crée à partir d'elle), et n'ouvre sa pull request qu'après la fusion de celle de l'autre, pour n'en garder qu'une ouverte. Elle ne disait rien du cas où l'autre branche n'a pas de pull request : rien n'est alors à fusionner, et la session neuve doit ouvrir la sienne, qui porte aussi les commits de l'autre branche ; ils sont relus avec elle, avant sa fusion.

Quelques termes du texte à approuver. « Pour toi » est la ligne de fin de chaque message de l'agent qui liste ce que tu as à faire. La politique est le réglage, que toi seul changes, de ce que l'agent peut faire seul : par défaut, c'est toi qui fusionnes les pull requests ; une autre permet à l'agent de fusionner la sienne. « L'outil GitHub de la session » est l'accès à GitHub que la session cloud a, ou n'a pas. `python3 .socle/socle prune-branches` supprime les branches de l'agent déjà fusionnées. Dans le test, `travail` est la branche fictive de la session d'avant, et `origin/travail` sa copie sur le dépôt distant.

Le test reste aussi strict : il compare toujours le texte entier des étapes. Un test nouveau, à côté, vérifie la voie sans pull request ouverte en français et en anglais. Le code du socle (le moteur), le skill `socle-handoff` (la procédure de passation que lit l'agent), le test et les notes de version sont prêts dans l'arbre de travail ; rien du test changé n'est commité avant ta réponse.

Le lot en cours, trois corrections livrées ensemble dans une pull request, porte aussi deux tâches déjà commitées et poussées : `socle new journal` garde assez de place pour l'entrée remplie (T-0244), et le contrôle des copies ne refuse plus le texte exact d'une consigne rangée au journal (T-0251).

## Éléments cités

- T-0271@8b163eb7 — la tâche : les étapes de la garde disent la voie sans pull request ouverte, en français et en anglais.
- B-0400@a163f694 — le besoin : une passation sur la branche d'une autre session n'avait pas de voie dans le skill de passation.
- ADR-0129@c3827e0e — la décision du 5 décembre : sur la branche d'une autre session, fusionner d'abord si la politique le permet, sinon attendre la fusion par l'humain.
- ADR-0132@51fd3441 — la décision qui fait dire à la garde, selon la branche courante, de qui est la pull request.
- T-0244@0de4731d — l'autre tâche du lot : `socle new journal` garde 8 000 octets de place pour l'entrée remplie.
- T-0251@67382262 — l'autre tâche du lot : le contrôle des copies ignore, au journal, le texte exact d'une consigne rangée.

## Où regarder

- Le test, à la ligne 826 : [tests/test_passation.py](https://github.com/theodubus/memory/blob/c6f022032d91010072c893f9335a281d073aedfc/tests/test_passation.py). Vérifier que ses quatre valeurs sont celles de la liste ci-dessous, « Avant ».
- Les étapes, aux lignes 902 à 916 : [engine/socle/handoff.py](https://github.com/theodubus/memory/blob/c6f022032d91010072c893f9335a281d073aedfc/engine/socle/handoff.py).

Les quatre valeurs, sur la branche `travail` du test :

1. Politique par défaut, étape 1. Avant : « travail est la branche d'une autre session, où celle-ci ne pousse pas : partir la branche de la session de origin/travail, sans ouvrir de pull request avant la fusion de celle de travail, que « Pour toi » demande à l'humain, avec son lien. » Après : « travail est la branche d'une autre session, où celle-ci ne pousse pas : partir la branche de la session de origin/travail. Si travail a une pull request ouverte, n'en ouvrir aucune avant sa fusion, que « Pour toi » demande à l'humain, avec son lien ; sinon, ouvrir celle de la session, qui porte aussi les commits de travail. »
2. Politique par défaut, étape 3. Avant : « Puis `python3 .socle/socle prune-branches`, après la fusion de la pull request de travail. » Après : « Puis `python3 .socle/socle prune-branches`, après la fusion de la pull request qui porte les commits de travail. »
3. Politique qui permet la fusion par l'agent, étape 2. Avant : « Partir la branche de la session de origin/travail, sans ouvrir de pull request avant la fusion de celle de travail, que « Pour toi » demande à l'humain, avec son lien. » Après : « Partir la branche de la session de origin/travail. Si travail a une pull request ouverte, n'en ouvrir aucune avant sa fusion, que « Pour toi » demande à l'humain, avec son lien ; sinon, ouvrir celle de la session, qui porte aussi les commits de travail. »
4. Même politique, étape 4 : la même phrase de `prune-branches` qu'au point 2.

L'étape 1 de cette politique, « fusionner d'abord sa pull request si l'outil GitHub de la session le peut, sinon l'étape suivante », ne change pas : sans pull request, rien ne se fusionne, et la session passe à l'étape 2.

## Options

1. **Valider.** Les quatre valeurs changent ; le lot se livre avec T-0271. Effort : un commit. Risque : faible, le texte d'avant reste dit pour le cas avec pull request ouverte. Réversible : rendre l'ancien texte, par une demande.
2. **Refuser.** T-0271 reste ouverte ; le lot se livre sans elle. Une reprise sur une branche sans pull request continue de demander une fusion impossible : l'humain doit le voir et le dire. Réversible.
3. **La garde interroge aussi GitHub.** En plus de l'option 1, la garde demanderait à GitHub si l'autre branche a une pull request ouverte, et n'imprimerait que la voie qui s'applique. Sans réponse de GitHub, elle imprimerait le texte à deux voies de l'option 1 : les tests, qui tournent sans GitHub, le voient, et les quatre valeurs changent de même. Effort : une requête réseau dans la garde, sa lecture et ses tests, dans un lot suivant. Risque : la garde, aujourd'hui locale, dépend du réseau. Gain : la session n'a plus à vérifier elle-même, en un appel, dans un cas vu une fois. Réversible.

## Conséquences

Si tu valides : l'agent commite le changement du test avec le moteur, le skill et le test nouveau, puis livre le lot. Si tu refuses : T-0271 sort du lot, qui se livre avec les deux autres tâches. Sans réponse : le lot attend, ses deux autres tâches commitées et poussées.

## Recommandation

Valider : l'option 3 ajoute une dépendance au réseau pour épargner un appel à la session, dans un cas vu une fois ; elle s'ajoute plus tard si une session se trompe de voie. Vérifié : avec le texte nouveau, les six tests des étapes passent, et le test nouveau échoue sur le moteur d'avant. Supposé : une session neuve qui lit les deux voies choisit la bonne en regardant si l'autre branche a une pull request ouverte, ce que l'outil GitHub de sa session lui dit ; sans lui, elle te le demande, comme aujourd'hui.

## Réponses possibles

- `valider` — les quatre valeurs du test `test_sur_la_branche_d_une_autre_session_la_voie_d_adr_0129` changent comme ci-dessus ; T-0271 se livre dans le lot.
- `refuser` — le test ne change pas ; T-0271 sort du lot et reste ouverte.
- `interroger-github` — l'option 3 : les quatre valeurs du test `test_sur_la_branche_d_une_autre_session_la_voie_d_adr_0129` changent comme pour `valider`, T-0271 se livre dans le lot, et une tâche nouvelle ajoute la requête à GitHub dans un lot suivant.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
