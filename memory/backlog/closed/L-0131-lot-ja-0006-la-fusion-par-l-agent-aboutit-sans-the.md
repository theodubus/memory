<!-- socle: couche=backlog zone=publique -->
# L-0131 — Lot JA-0006 — la fusion par l'agent aboutit sans Théo : la tête poussée malgré un commit d'avance, puis le feu vert du hook, CI verte

> statut : fait · origine : J-2026-12-26-C · après : T-0416, T-0415 · lu : backlog@6a03d256 · utilisation-début : 6 % @ 2026-12-26T13:10:00Z, 47 % @ 2026-12-28T14:00:00Z · ref : J-2026-12-26-H · utilisation-fin : 24 % @ 2026-12-26T13:10:00Z, 50 % @ 2026-12-28T14:00:00Z

Les deux tâches que Théo vient d'autoriser (D-0385, D-0386), dans la même fonction du hook, `fusion_par_l_api`
(`engine/socle/hooks.py`), et ses tests (`tests/test_garde.py`). T-0416 d'abord, quelques lignes ; T-0415 ensuite, avec son modèle de
menace avant son code. Le lot change le hook : revue adversariale, qui vérifie que rien ne casse et ne cherche pas de contournement
(ADR-0098, `delegate-lot`).

## Revues

### Passe 1 — 2026-12-26

Commits : 2341b6f8..564fe6eb

T-0416 seule. Aucun bloquant, sept constats écartés : une phrase trop large d'ADR-0198, corrigée ; les autres
imaginés, sans régression, ou de libellé.

- Ouvre : rien

### Passe 2 — 2026-12-26

Commits : d510d364..bd45613c

T-0415 seule. Aucun bloquant, dix constats écartés : une phrase inexacte du modèle de menace, corrigée ; l'attente de Python 3.14 sans
message de Théo, dite à Théo ; les autres imaginés, du côté sûr, ou d'avant le lot.

- Ouvre : rien
