<!-- socle: couche=backlog zone=publique -->
# L-0107 — Lot — les corrections du compte rendu de JustCook : ce que le hook et le push refusent à tort

> statut : fait · origine : J-2026-12-22-P · après : T-0345, T-0346, T-0347 · lu : backlog@54260f02 · utilisation-début : 39 % @ 2026-12-22T17:00:00Z, 63 % @ 2026-12-27T20:00:00Z · ref : ce commit · utilisation-fin : 82 % @ 2026-12-22T17:00:00Z, 69 % @ 2026-12-27T20:00:00Z

Trois refus à tort vus chez JustCook le même jour, dans le hook de l'agent,
le hook avant push et le contrôle des garde-fous (`engine/socle/hooks.py`,
`engine/socle/checks_ratchet.py`). chess et turtle_survival se mettent à
jour après lui, pour les recevoir en une fois.

## Revues

### Passe 1 — 2026-12-22

Commits : 35fae25e..1dcf8508
- Bloquant : un langage ajouté dans l'arbre fait refuser la demande seule, l'adaptateur de l'arbre jugeant avec les garde-fous du commit
- Ouvre : rien
