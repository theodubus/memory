<!-- socle: couche=backlog zone=publique -->
# L-0074 — Lot — les textes que l'agent lit changent sans validation en mode amont, puis les phrases et le seuil qui en profitent

> statut : fait · origine : J-2026-12-07-AB · lu : backlog@76ffc13b · après : T-0275, T-0273, T-0276, T-0274 · utilisation-début : 5 % @ 2026-12-07T23:30:00Z, 21 % @ 2026-12-14T02:00:00Z · ref : J-2026-12-07-AH · utilisation-fin : 71 % @ 2026-12-07T23:30:00Z, 29 % @ 2026-12-14T02:00:00Z

Le lot de B-0428 : en mode amont, un test qui ne perd que des phrases
du gabarit d'`AGENTS.md` ou du guide passe `tests.attendus` sans
validation, et les étapes de la reprise sortent du code vers un gabarit
texte (T-0275, `engine/socle/checks_tests.py`, `engine/socle/handoff.py`,
`tests/test_passation.py`). Puis ce qui en profite, dans les mêmes
textes et leurs tests : la phrase de la passation reprise du gabarit
d'`AGENTS.md` (T-0273), le seuil de 150 000 jetons du skill
`socle-batch` et du guide (T-0276), la section du socle de l'`AGENTS.md`
de ce dépôt reposée par l'installeur (T-0274).

## Revues

### Passe 1 — 2026-12-07

Commits : 7fdaeaf8..bba62480

- Bloquant : l'étape choisie par la garde changeait sans validation (aide `attendre`, constantes d'étape)
- Bloquant : la source de C, dans `socle-batch`, ambiguë (jetons, transcription d'un sous-agent)
- Bloquant : la puce sur `/compact` renvoyait au seuil retiré
- Ouvre : B-0430, T-0277
