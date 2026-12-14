<!-- socle: couche=backlog zone=publique -->
# T-0281 — Le hook avant push saute les étapes de l'adaptateur sur une plage de mémoire seule, et le dit

> statut : fait · origine : J-2026-12-14-A · besoin : B-0433 · lu : backlog@929a2f7e · ref : ce commit

Dans `git_pre_push` (`engine/socle/hooks.py`), quand chaque commit de la plage qui part ne change que des fichiers de la mémoire, les étapes de l'adaptateur ne se lancent pas, et le hook le dit en une ligne ; les contrôles du socle se jugent comme avant. Le modèle de menace est celui de B-0433.

## Fait quand

- [x] Un test pousse une plage de mémoire seule : les étapes de l'adaptateur ne tournent pas, la sortie le dit, et un contrôle du socle en échec refuse encore le push
- [x] Un test pousse une plage qui change un fichier hors de la mémoire : les étapes tournent comme avant
