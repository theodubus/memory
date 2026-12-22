<!-- socle: couche=backlog zone=publique -->
# T-0343 — L'étape `renommer` de la reprise archive aussi les sessions finies que l'étape de la chaîne a laissées, `blocked` ou `review_ready`

> statut : fait · origine : J-2026-12-22-D · besoin : B-0492 · ref : ADR-0158, ce commit · lu : backlog@5abda950

Le texte de l'étape `renommer`, dans `engine/socle/templates/handoff-steps.md`
et sa traduction : le balayage qui archive nomme aussi les sessions que
l'étape de la chaîne a laissées parce que leur `status_bucket` n'est pas
`completed`, celle qui attendait une réponse de l'humain comprise. Les
phrases que lisent les tests existants restent, sans valeur attendue
changée. Le guide et la note de version, français et anglais.

## Fait quand

- [x] Un test lit dans l'étape `renommer`, en français et en anglais, les sessions `blocked` et `review_ready` que la chaîne a laissées ; il échoue sur le gabarit d'avant
