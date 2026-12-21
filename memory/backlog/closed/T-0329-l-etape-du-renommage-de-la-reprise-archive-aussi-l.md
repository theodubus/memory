<!-- socle: couche=backlog zone=publique -->
# T-0329 — L'étape du renommage de la reprise archive aussi les sessions finies du projet qu'elle passe à ✅ ou trouve déjà à ✅, aux conditions de la chaîne

> statut : fait · origine : J-2026-12-21-F · besoin : B-0480 · lu : backlog@6066685d · ref : ce commit

L'étape `renommer` de `engine/socle/templates/handoff-steps.md`, et son
pendant anglais : parmi les sessions du projet qu'elle balaie, celles
qui ne travaillent pas, à ✅ ou qu'elle y passe, s'archivent
(`archive_session`), sans travail non poussé (`unpushed_work`) ni tâche
programmée qui les vise ; le récap nomme celles qu'elle a archivées, et
celles qu'elle garde pour du travail non poussé. La session elle-même ne
s'archive jamais.

## Fait quand

- [x] Un test : l'étape `renommer`, en français et en anglais, dit archiver les sessions finies du projet, aux conditions de la chaîne, et nommer au récap celles gardées pour du travail non poussé
- [x] La note de version, française et anglaise
