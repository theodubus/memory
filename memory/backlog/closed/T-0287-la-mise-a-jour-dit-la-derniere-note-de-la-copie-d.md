<!-- socle: couche=backlog zone=publique -->
# T-0287 — La mise à jour dit la dernière note de la copie d'avant et de la nouvelle ; l'état, celle de la copie en place

> statut : fait · origine : J-2026-12-08-E · besoin : B-0435 · lu : backlog@3158898b · ref : ce commit

Un commit : la ligne « mise à jour : moteur … → … » de l'installeur
porte, à côté de chaque version, la dernière note de version de la copie
(la copie d'avant lue au dernier commit, comme `notes_deja_lues` ; la
nouvelle dans son `CHANGES.md`) ; `socle state` dit, dans un projet dont
la copie a des notes, la dernière de la copie en place. Sa note de
version, française et anglaise.

## Fait quand

- [x] Un test : une mise à jour entre deux copies de même version dit leurs deux dernières notes, différentes ; une copie d'avant sans notes le dit sans en inventer
- [x] Un test : l'état d'un projet installé nomme la dernière note de sa copie ; la ligne « mise à jour : moteur amont » reste en mode amont
