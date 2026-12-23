<!-- socle: couche=backlog zone=publique -->
# L-0122 — Lot — la passation ne se bloque plus sur la session qui l'a écrite : archivée même en attente, ses propres commits reconnus

> statut : fait · origine : J-2026-12-23-AX · après : T-0387, T-0388 · lu : backlog@379560fd · utilisation-début : 21 % @ 2026-12-24T03:30:00Z, 3 % @ 2026-12-28T14:00:00Z · ref : ce commit · utilisation-fin : 39 % @ 2026-12-24T03:30:00Z, 5 % @ 2026-12-28T14:00:00Z

Les deux défauts de la passation que Théo a vus avant la 0.3.3 (D-0373) : la session qui a passé la main reste dans sa
liste, et la garde refuse une passation saine. Les deux tiennent dans la garde et ses étapes, `engine/socle/handoff.py` et
`engine/socle/templates/handoff-steps.md`, avec le skill `socle-handoff`, et se relisent ensemble. L'agent les relit
lui-même : moins de 150 lignes attendues.
