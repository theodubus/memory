<!-- socle: couche=backlog zone=publique -->
# L-0087 — Lot — le lien de pure forme signalé au tour suivant, sans bloquer (T-0314)

> statut : fait · origine : J-2026-12-16-W · après : T-0314, L-0086 · lu : backlog@4ab19fc3 · utilisation-début : 30 % @ 2026-12-19T22:10:00Z, 57 % @ 2026-12-20T20:00:00Z · ref : ce commit · utilisation-fin : 79 % @ 2026-12-19T22:10:00Z, 63 % @ 2026-12-20T20:00:00Z

T-0314 seule (B-0464, D-0304) : le contrôle des liens de la fin de
tour ne bloque plus, ses constats donnés à l'agent au tour suivant.
`engine/socle/hooks.py` (la fin de tour et le hook avant outil),
`engine/socle/links.py`, leurs tests, l'auto-test. Ses valeurs
attendues changées demandent une validation de Théo qui nomme chaque
test : le lot attend sa réponse avant de fusionner, et suit L-0086 pour
ne pas en retenir les tâches (J-2026-12-16-W).

## Revues

### Passe 1 — 2026-12-19

Commits : 2e698810..ba55cd08

- Bloquant : l'étage de l'auto-test recopiait la sortie des hooks dans son diagnostic, et un retour de l'ancien blocage restait attrapé
- Ouvre : rien
