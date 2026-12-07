<!-- socle: couche=backlog zone=publique -->
# B-0412 — Une passation en attente n'empêche pas de pousser des commits qui la rendent caduque sans la réécrire, et la reprise suivante est refusée

> statut : fait · origine : J-2026-11-30-V · lu : backlog@b1285485 · ref : B-0400@a163f694, ADR-0098@3081a5ed, ce commit

Relevé par chess, non bloquant (J-2026-11-30-V). Le skill
`socle-handoff` dit qu'une passation se commite et se pousse en dernier,
et qu'un commit nécessaire après elle la réécrit ; rien ne le refuse.
Le 30 novembre chez chess, une mise à jour du socle poussée après une
passation l'a rendue caduque, et la garde de la session suivante l'a
refusée : une reprise perdue, et un geste de Théo.

La conception n'est pas tranchée. Chess propose que le hook avant envoi
refuse un push qui touche la mémoire quand une passation attend et que
le commit ne la réécrit pas : un changement du hook, qu'ADR-0098 ne
rouvre que sur une preuve. Moins coûteux : un rappel, dans « Et
maintenant » de l'installeur, dans l'état, ou dans le prompt de mise à
jour de l'atelier quand une passation attend. Voisin de B-0400 et
B-0402, sur la passation.

## Satisfait quand

- [x] Une session qui pousse sur une branche où une passation attend, sans la réécrire, en est avertie avant que la reprise suivante soit refusée
