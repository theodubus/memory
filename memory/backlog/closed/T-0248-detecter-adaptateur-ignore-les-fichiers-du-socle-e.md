<!-- socle: couche=backlog zone=publique -->
# T-0248 — detecter_adaptateur ignore les fichiers du socle et de .claude, comme _fichiers_du_projet

> statut : fait · origine : J-2026-11-30-I · besoin : B-0408 · lu : backlog@5646fa13 · ref : ce commit

`detecter_adaptateur` (`engine/socle/installer.py`) juge les fichiers du
projet par `_fichiers_du_projet`, qui écarte `.socle/` et `.claude/`,
au lieu de `outils.fichiers_courants`. Avec sa note de version,
française et anglaise.

## Fait quand

- [x] un test met à jour un projet sans manifeste reconnu, dont seul `.socle/` porte des fichiers Python, et n'y voit ni détecter ni poser d'adaptateur Python ; un projet qui a ses propres fichiers Python le garde détecté
- [x] un test met à jour un projet dont le verrou garde dans `[installed]` la ligne d'un adaptateur Python retiré à la main, comme chez turtle_survival : la ligne s'en va, l'adaptateur ne revient pas, et la note de version dit que le verrou, protégé, change dans la demande de la mise à jour (D-0261)
