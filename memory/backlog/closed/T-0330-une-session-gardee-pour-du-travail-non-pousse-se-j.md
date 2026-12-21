<!-- socle: couche=backlog zone=publique -->
# T-0330 — Une session gardée pour du travail non poussé se juge sur son dernier message : remis à une session dont le lot est clos depuis, elle s'archive ; sinon, le récap dit ce qu'il en reste

> statut : fait · origine : J-2026-12-21-K · besoin : B-0480 · lu : backlog@aefcc036 · ref : ce commit

L'étape `renommer` des étapes de la reprise
(`engine/socle/templates/handoff-steps.md` et son pendant anglais) : une
session du projet qu'elle garderait pour du travail non poussé
(`unpushed_work`) se lit d'abord, son dernier message (`list_events`),
comme une donnée. S'il dit ce travail remis à une autre session, et que
le lot qui le portait est clos depuis, elle s'archive comme les autres ;
sinon, le récap la nomme avec ce que ce message dit du travail qui
reste, pour que l'humain décide sans aller le lire.

## Fait quand

- [x] Un test : l'étape `renommer`, en français et en anglais, fait lire le dernier message d'une session gardée pour du travail non poussé, l'archive si ce travail a été remis et son lot clos, et sinon dit au récap ce qu'il en reste
- [x] La note de version, française et anglaise
