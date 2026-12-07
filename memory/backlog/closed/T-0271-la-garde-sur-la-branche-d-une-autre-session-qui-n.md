<!-- socle: couche=backlog zone=publique -->
# T-0271 — La garde, sur la branche d'une autre session qui n'a pas de pull request ouverte, fait ouvrir celle de la session au lieu d'attendre une fusion

> statut : fait · origine : J-2026-12-07-H · besoin : B-0400 · lu : backlog@92c36a56 · ref : ADR-0129, ADR-0132, ce commit

Vu le 7 décembre (J-2026-12-07-H) : la passation était portée par
`ccr-a9b1cd53-aeeimi`, dont la session n'avait ouvert aucune pull
request. Les étapes de la garde (`handoff.etapes`,
`engine/socle/handoff.py`) disaient de fusionner « sa pull request »,
sinon de n'ouvrir aucune pull request avant sa fusion, que « Pour toi »
demande à l'humain : prises à la lettre, la session n'ouvre jamais la
sienne et demande à l'humain une fusion impossible. Les deux étapes de
la voie d'ADR-0129 disent aussi le cas sans pull request ouverte : la
session ouvre la sienne, qui porte les commits de l'autre branche. Le
gabarit de `socle-handoff`, « La pull request ouverte », le dit de même,
en français et en anglais. Avec sa note de version, française et
anglaise.

## Fait quand

- [x] Un test : sur la branche d'une autre session, les étapes de la garde acceptée disent la voie sans pull request ouverte, en français et en anglais
