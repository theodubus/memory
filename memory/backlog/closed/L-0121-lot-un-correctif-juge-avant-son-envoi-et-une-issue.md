<!-- socle: couche=backlog zone=publique -->
# L-0121 — Lot — un correctif jugé avant son envoi, et une issue une fois poussé

> statut : fait · origine : J-2026-12-23-AP · après : T-0385 · lu : backlog@55b05945 · utilisation-début : 18 % @ 2026-12-23T23:30:00Z, 87 % @ 2026-12-28T14:00:00Z · ref : ce commit · utilisation-fin : 32 % @ 2026-12-23T23:30:00Z, 89 % @ 2026-12-28T14:00:00Z

T-0385 seule, sur le retour de JustCook. Il change un garde-fou et le hook avant push : une revue adversariale
le juge. Aucune version ne sort pour lui : JustCook n'est pas arrêté (J-2026-12-23-AP, D-0353).

## Revues

### Passe 1 — 2026-12-23

Commits : 52ce455d..54956564
- Bloquant : un correctif dont le test ne finit pas sur le parent fait planter le contrôle en CI, et aucune demande ne l'admet
- Bloquant : l'avertissement « l'outil de test manque ici » reste dans le rapport, et le push accepté n'en dit rien
- Ouvre : rien
