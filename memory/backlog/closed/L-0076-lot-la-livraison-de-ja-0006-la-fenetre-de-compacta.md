<!-- socle: couche=backlog zone=publique -->
# L-0076 — Lot — la livraison de JA-0006 : la fenêtre de compactage posée par l'installeur, un sous-agent arrêté relancé, les deux prompts de mise à jour

> statut : fait · origine : J-2026-12-07-AR · lu : backlog@87433f7b · après : T-0265, T-0278, T-0279 · utilisation-début : 57 % @ 2026-12-08T01:50:00Z, 17 % @ 2026-12-14T14:00:00Z · ref : ce commit · utilisation-fin : 16 % @ 2026-12-08T06:50:00Z, 25 % @ 2026-12-14T14:00:00Z

Le lot qui livre JA-0006 (D-0284) : ce que chess et turtle_survival
reçoivent avec leur mise à jour, puis les deux prompts qui la font.
L'installeur pose la fenêtre de compactage entière de chaque modèle à
1M dans les réglages de Claude Code du projet, et n'écrit plus ces
réglages à contenu égal (T-0265, `engine/socle/installer.py`) ; le
skill `socle-batch` dit de relancer sans demander un sous-agent qu'une
interruption de l'humain a arrêté (T-0278, ses gabarits) ; chacun avec
ses tests et sa note de version. Puis les deux prompts de mise à jour
récrits depuis 2026-11-30-d et donnés à Théo (T-0279,
`docs/fabrication/`).

## Revues

### Passe 1 — 2026-12-07

Commits : a4582ac7..b66e67bd + arbre de travail cb2dec0cff31

- Ouvre : rien
