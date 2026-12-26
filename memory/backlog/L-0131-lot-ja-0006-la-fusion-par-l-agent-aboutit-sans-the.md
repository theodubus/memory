<!-- socle: couche=backlog zone=publique -->
# L-0131 — Lot JA-0006 — la fusion par l'agent aboutit sans Théo : la tête poussée malgré un commit d'avance, puis le feu vert du hook, CI verte

> statut : ouvert · origine : J-2026-12-26-C · après : T-0416, T-0415 · lu : backlog@6a03d256

Les deux tâches que Théo vient d'autoriser (D-0385, D-0386), dans la même fonction du hook, `fusion_par_l_api`
(`engine/socle/hooks.py`), et ses tests (`tests/test_garde.py`). T-0416 d'abord, quelques lignes ; T-0415 ensuite, avec son modèle de
menace avant son code. Le lot change le hook : revue adversariale, qui vérifie que rien ne casse et ne cherche pas de contournement
(ADR-0098, `delegate-lot`).
