<!-- socle: couche=backlog zone=publique -->
# T-0306 — La règle de la chaîne compte un message de l'humain relayé, ou écrit dans la session d'avant depuis sa passation

> statut : fait · origine : J-2026-12-16-E · besoin : B-0457 · lu : backlog@61369264 · ref : ce commit

Un commit. La règle de la chaîne, dans le gabarit du skill
`socle-handoff` et dans l'étape « chaine » de
`engine/socle/templates/handoff-steps.md`, en français et en anglais :
0 aussi quand un message de l'humain est arrivé relayé, mot pour mot, par
une autre session, ou qu'il a écrit dans la session d'avant depuis
l'heure de sa passation. La copie protégée de ce dépôt suit ; une note
de version.

## Fait quand

- [x] Un test lit, dans le skill posé et dans l'étape de la garde, en français et en anglais, le message relayé et celui de la session d'avant, qui remettent la chaîne à 0
