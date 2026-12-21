<!-- socle: couche=backlog zone=publique -->
# T-0337 — Le chemin d'un fichier protégé que l'humain a commité sur une branche à lui, écrit dans le skill socle-request et rejoué par un test

> statut : fait · origine : J-2026-12-21-AG · besoin : B-0483 · lu : backlog@837280e2 · après : T-0336 · ref : ce commit

Un commit. Le skill `socle-request` (gabarit français et anglais, copie
remise en mode amont) dit le chemin, dans cet ordre, sur la branche de
l'agent, jamais dans une copie détachée : la demande posée par
`--protected --from origin/<sa branche>`, commitée et poussée ; la
réponse de l'humain consignée dans la conversation, commitée et
poussée ; puis `git merge --no-edit origin/<sa branche>`. Un test rejoue
ce chemin dans un dépôt d'essai, hooks git compris : la fusion passe le
hook avant commit et `protege.fichiers`, sans fichier restauré ni ligne
écrite à la main. Ce qu'il montre bloqué se corrige dans la tâche s'il
ne touche pas le hook de l'agent ; sinon un besoin, sur cette preuve
(ADR-0098). Note de version, française et anglaise.

## Fait quand

- [x] Un test rejoue le chemin du skill sur un fichier protégé que l'humain a commité sur une branche à lui : la demande, la réponse consignée, puis la fusion, que le hook avant commit et `protege.fichiers` laissent passer
