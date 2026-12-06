<!-- socle: couche=demandes zone=publique -->
# D-0269 — Autoriser T-0267 à changer la valeur attendue d'un test de la garde de la passation : la garde acceptée imprime chaque étape de la reprise, numérotée

> date : 2026-12-06

## Décision demandée

Autoriser T-0267 à changer, dans `tests/test_passation.py`, la valeur attendue du test `test_la_commande_ecrit_la_passation_puis_la_trouve_et_juge_sa_garde` : la sortie de la garde acceptée, dont la dernière ligne devient une liste numérotée des étapes de la reprise.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un agent de code travaille seul sur un projet, comme chess. Quand une session s'arrête, elle écrit une passation dans la mémoire ; la session suivante la trouve par la commande `socle handoff check`, la garde, qui l'accepte ou la refuse.

**Le chantier.** Le 5 décembre, tu as fait reprendre le socle sur les retours de chess, dont celui-ci : à chaque reprise, l'agent charge tout le skill `socle-handoff` pour apprendre ce que la garde imprime presque déjà. Tu viens de valider que la reprise suive la garde sans charger le skill (la demande de T-0268, aujourd'hui). Il faut donc que la garde imprime toutes les étapes.

**La question.** Un test fige mot pour mot les quatre lignes que la garde imprime quand elle accepte une passation ; une étape de plus change sa valeur attendue, ce qui exige ta validation.

Aujourd'hui, acceptée, la garde imprime : la passation trouvée ; « passation acceptée : se placer sur origin/travail (sa tête) » ; ce qui attend ; puis une ligne « Premier commit : retirer memory/handoff.md, puis le pousser aussitôt. Chaîne : 1 si la session est réveillée par la tâche programmée, 0 si l'humain a demandé la reprise. »

Après T-0267, dans ce test, les trois premières lignes restent, et la dernière devient :

- « Étapes de la reprise : »
- « 1. La pull request ouverte de travail devient celle de la session, qui y travaille. »
- « 2. Premier commit : retirer memory/handoff.md, puis le pousser aussitôt. »
- « 3. Puis `python3 .socle/socle prune-branches`. »
- « 4. Chaîne : 1 si la session est réveillée par la tâche programmée, 0 si l'humain a demandé la reprise. »

Selon le cas, l'étape 1 dit autre chose : la passation déjà fusionnée, la branche de la session repart de la branche par défaut ; portée par la branche d'une autre session, sa pull request se fusionne d'abord si la politique le permet, sinon la session part de cette branche et n'ouvre sa pull request qu'après la fusion de l'autre. S'y ajoutent, quand elles s'appliquent, l'alerte d'une tête locale en retard sur la passation, et les remises à zéro encore à venir que porte une passation programmée, pour les réveils de reprise. Ces cas-là ont leurs tests nouveaux, sans valeur attendue d'avant.

Le test anglais de la garde ne change pas : la phrase « First commit: remove memory/handoff.md, then push it at once. » qu'il cherche reste dans l'étape 2.

## Éléments cités

- T-0267@3671e750 — la tâche qui fait imprimer à la garde chaque étape de la reprise, et qui a besoin de cette autorisation.
- T-0268@da704db1 — la tâche qui fait reprendre en suivant la garde, sans charger le skill `socle-handoff`.
- B-0402@1bd16486 — le besoin, venu de chess : la reprise paie des appels que la garde rend inutiles.
- D-0265@c1e77bec — ta validation d'aujourd'hui : la reprise suit la garde, sans charger le skill `socle-handoff`.

## Où regarder

- [tests/test_passation.py](https://github.com/theodubus/memory/blob/32404486d1a40ccc445ae48a6f7291b3597058b0/tests/test_passation.py) : le test nommé, vers la ligne 655, et sa liste de lignes attendues.
- [engine/socle/cli.py](https://github.com/theodubus/memory/blob/32404486d1a40ccc445ae48a6f7291b3597058b0/engine/socle/cli.py) : la fonction `cmd_handoff`, vers la ligne 935, qui imprime la garde.

## Options

- **Valider** : T-0267 se fait au prochain lot, avec T-0268. Effort : une cinquantaine de lignes et leurs tests. Risque : une étape mal imprimée égarerait la session neuve ; les tests de chaque cas la vérifient. Réversible : la sortie se remet.
- **Refuser** : la garde garde ses quatre lignes ; la session neuve n'y trouve ni `prune-branches` ni la pull request, et T-0268 ne peut pas se passer du skill.

## Conséquences

- Si tu valides : T-0267 et T-0268 entrent au prochain lot ; B-0402 se clôt avec elles.
- Si tu refuses : T-0267 s'abandonne ; T-0268 garde le chargement du skill sur une passation portée par une autre branche.
- Sans réponse : T-0267 attend ; T-0268 attend avec elle.

## Recommandation

Valider. Vérifié : la garde n'imprime aujourd'hui ni `prune-branches` ni ce que devient la pull request (`cmd_handoff`) ; seul ce test fige sa sortie acceptée en entier. Supposé : l'agent suit une liste numérotée aussi bien que le skill ; la prochaine reprise de chess le montrera.

## Réponses possibles

- `valider` — T-0267 change la sortie de la garde acceptée et la valeur attendue du test nommé, dans le prochain lot.
- `refuser` — la sortie et le test restent ; T-0267 s'abandonne.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
