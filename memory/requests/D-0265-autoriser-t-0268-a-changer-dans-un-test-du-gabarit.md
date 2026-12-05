<!-- socle: couche=demandes zone=publique -->
# D-0265 — Autoriser T-0268 à changer, dans un test du gabarit d'AGENTS.md, la phrase de la reprise : le skill socle-handoff ne s'y charge plus, la garde imprimant les étapes

> date : 2026-12-05

## Décision demandée

Autoriser T-0268 à changer la valeur attendue `reprise` du test `test_les_instructions_et_le_guide_le_disent` (`tests/test_skills.py`), en français et en anglais : la phrase du gabarit d'`AGENTS.md` qui dit quoi faire sur une demande de reprendre.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un agent de code travaille seul sur un projet : sa mémoire, ses contrôles, ses procédures (les skills), et la section qu'il écrit dans le fichier d'instructions `AGENTS.md` d'un projet installé, comme chess.

**Le chantier.** Le 5 décembre, tu as fait reprendre le socle sur seize retours de chess et trois de turtle_survival, rangés dans le jalon des corrections ; le lot en cours, la passation et les réveils, traite les retours sur la reprise d'une session par la suivante. Chess y a mesuré un coût fixe : à chaque reprise, l'agent charge le skill `socle-handoff` entier, alors que la commande de garde, `socle handoff check`, imprime déjà presque tout ce qu'il y apprend.

**La question.** T-0268 fait suivre à la session neuve les étapes que la garde imprime (une autre tâche du même lot les lui fait toutes imprimer), sans charger le skill, réservé au refus de la garde et à l'écriture d'une passation. Il faut pour cela changer la phrase du gabarit d'`AGENTS.md` qu'un test affirme mot pour mot. Une décision du 25 novembre laisse l'agent changer sans toi un test qui ne suit que le texte d'un skill ; le gabarit d'`AGENTS.md` n'est pas un skill : la politique exige ta validation.

La valeur change ainsi, en français :

- avant : « Un premier message qui demande de reprendre ou de continuer, quelle qu'en soit la forme (« reprends »), cherche d'abord la passation : le skill `socle-handoff`. »
- après : « Un premier message qui demande de reprendre ou de continuer, quelle qu'en soit la forme (« reprends »), cherche d'abord la passation : `git fetch --prune origin`, puis `python3 .socle/socle handoff check`, dont il suit les étapes ; le skill `socle-handoff` se charge sur un refus de la garde, ou pour écrire une passation. »

En anglais, la même phrase traduite, dans la même valeur du même test. Aucune autre valeur attendue ne change ; le test garde ses autres assertions.

## Éléments cités

- T-0268@da704db1 — la tâche qui fait reprendre sans le skill, et qui a besoin de cette autorisation.
- B-0402@1bd16486 — le besoin, venu de chess : la reprise paie des appels que la garde rend inutiles.
- ADR-0110@5263f8fb — la décision du 25 novembre qui laisse changer sans validation un test qui ne suit que le texte d'un skill.

## Où regarder

- [engine/socle/templates/AGENTS.md](https://github.com/theodubus/memory/blob/9a2cdf7d8066d5b5fd861f096859339b460c4b6c/engine/socle/templates/AGENTS.md) : la phrase d'aujourd'hui, lignes 17 à 19, dans « Au démarrage, et après chaque compactage ».
- [tests/test_skills.py](https://github.com/theodubus/memory/blob/9a2cdf7d8066d5b5fd861f096859339b460c4b6c/tests/test_skills.py) : le test `test_les_instructions_et_le_guide_le_disent`, sa valeur `reprise`.

## Options

- **Valider** : T-0268 change la phrase et la valeur, dans ce lot. Effort : une phrase et un test, dans les deux langues. Risque : faible ; si la garde imprimait mal une étape, la session neuve suivrait une étape fausse, ce que les tests de la garde couvrent. Réversible : la phrase se remet.
- **Refuser** : le gabarit garde la phrase ; T-0268 ne change que le skill `socle-resume`, et la session neuve charge toujours `socle-handoff` à chaque reprise. B-0402 reste ouvert sur son second critère.

## Conséquences

- Si tu valides : T-0268 se fait dans ce lot ; chaque reprise d'un projet installé économise le chargement du skill, environ 2 500 mots.
- Si tu refuses : T-0268 ne fait que sa part des réveils ; le besoin garde son second critère ouvert.
- Sans réponse : T-0268 attend et passe au lot suivant ; le reste du lot se livre sans elle.

## Recommandation

Valider. Vérifié : la garde imprime déjà le placement, le premier commit et la chaîne (`cmd_handoff`, `engine/socle/cli.py`) ; le skill n'apprend en plus à la session neuve que `socle prune-branches` et la pull request, qu'une autre tâche du lot fait imprimer. Supposé : l'agent suit les étapes imprimées aussi bien que celles du skill ; la prochaine reprise de chess le montrera.

## Réponses possibles

- `valider` — T-0268 change la phrase du gabarit d'`AGENTS.md` et la valeur `reprise` du test `test_les_instructions_et_le_guide_le_disent`, dans les deux langues, dans ce lot.
- `refuser` — la phrase et le test restent ; T-0268 ne change que les réveils.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
