<!-- socle: couche=backlog zone=publique -->
# T-0328 — La règle de changement de session compte l'attente de la réponse de l'humain : la passation se prépare avant de la laisser attendre

> statut : ouvert · origine : J-2026-12-21-B · besoin : B-0479 · lu : backlog@db5ea1a4

Les skills `socle-batch` (« Changer de session ») et `socle-handoff`
(« Le moment ») nomment l'attente de la réponse de l'humain : avant de
finir un tour sur elle, la passation s'écrit, sans heure de départ ; le
récap dit à l'humain de répondre dans une session neuve, où « reprends »
et sa réponse la reprennent. La copie protégée des skills de ce dépôt
suit (l'installeur en mode amont) ; la note de version le dit.

## Fait quand

- [ ] Un test : les skills socle-batch et socle-handoff, en français et en anglais, disent la passation préparée avant d'attendre la réponse de l'humain
- [ ] La note de version, française et anglaise
