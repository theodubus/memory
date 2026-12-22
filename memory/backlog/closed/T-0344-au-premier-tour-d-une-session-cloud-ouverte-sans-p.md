<!-- socle: couche=backlog zone=publique -->
# T-0344 — Au premier tour d'une session cloud ouverte sans passation, les sessions terminées du projet s'archivent

> statut : fait · origine : J-2026-12-22-F · besoin : B-0493 · lu : backlog@61a84312 · ref : ce commit

La règle de B-0493 : en session cloud, au premier tour qui agit, quand
aucune passation n'est reprise, l'agent archive les sessions du projet que
la plateforme dit `completed`, sans travail non poussé, qu'aucune tâche
programmée ne vise ; une session `blocked` ou `review_ready` reste, et le
récap nomme ce qu'il a archivé. Le texte de l'étape `renommer`
(`engine/socle/templates/handoff-steps.md`) dit déjà comment les trouver.

L'ADR décide d'abord si cette règle du premier tour suffit, ou s'il faut
aussi combler les deux manques de B-0493 : une session finie qui renvoie
l'humain vers une session neuve laisse une passation, et une session neuve
cherche la passation en attente quel que soit son premier message.

Où le dire se décide par la même ADR, avant le code. `socle-resume` est à deux
octets de sa marge, et la sortie du démarrage à sa borne. Une voie sans
octet de skill : `socle session-title running`, que tout premier tour
lance déjà pour nommer la session, l'imprime sur sa sortie d'erreur ; à
vérifier, une session qui reprend une passation ne la reçoit pas en
double. Aucun test existant connu n'affirme le contraire. Le guide et la
note de version, français et anglais.

## Fait quand

- [x] Un test : au premier tour d'une session sans passation, la règle s'imprime, en français et en anglais, avec le dépôt et son adresse
- [x] Un test : une session qui reprend une passation ne la reçoit pas en plus des étapes de la garde
