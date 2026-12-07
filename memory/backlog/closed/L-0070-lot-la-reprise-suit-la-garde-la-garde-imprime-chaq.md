<!-- socle: couche=backlog zone=publique -->
# L-0070 — Lot — la reprise suit la garde : la garde imprime chaque étape, les gabarits la suivent sans socle-handoff, la fin de tour avertit d'une passation rendue caduque

> statut : fait · origine : J-2026-12-07-B · lu : backlog@84986278 · après : T-0267, T-0268, T-0269 · utilisation-début : 1 % @ 2026-12-07T13:20:00Z, 0 % @ 2026-12-14T02:00:00Z · ref : ce commit · utilisation-fin : 46 % @ 2026-12-07T13:20:00Z, 6 % @ 2026-12-14T02:00:00Z

La reprise d'une passation (B-0402, B-0412) : la garde acceptée,
`cmd_handoff` (`engine/socle/cli.py`, `engine/socle/handoff.py`),
imprime chaque étape de la reprise, numérotée (T-0267, D-0269) ; la
section du socle des gabarits `AGENTS.md` et `AGENTS.en.md`, et ceux de
`socle-handoff` et `socle-resume`, la suivent sans charger le skill
(T-0268, D-0265, D-0273) ; la fin de tour (`engine/socle/hooks.py`)
avertit quand un commit poussé laisse caduque une passation en attente
(T-0269, D-0268). Une seule valeur attendue change, celle que D-0269
autorise ; une autre qui changerait arrête la tâche, sa demande posée.

## Revues

### Passe 1 — 2026-12-07

Commits : b20ff83e..1f200112
- Bloquant : le gabarit de socle-resume, sans « à son premier tour », dispensait une session réveillée par sa passation de lister ses réveils après un compactage (corrigé)
- Ouvre : rien
