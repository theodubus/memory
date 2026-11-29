<!-- socle: couche=backlog zone=publique -->
# L-0062 — Lot — la CI de l'atelier sous Python 3.11 et 3.14 (B-0396)

> statut : fait · origine : J-2026-11-29-N · après : L-0061, T-0239 · lu : backlog@6ce41f5c · utilisation-début : 58 %, 8 % · ref : ce commit · utilisation-fin : 76 %, 10 %

Le quatrième des lots de JA-0006 que Théo fait mener avant la pause
(D-0247), le troisième depuis la revue de cap 13 : B-0396, sur la
condition de Théo (D-0252), par la voie qu'ADR-0123 décide, un workflow
de l'atelier hors du gabarit. Une tâche, T-0239 : le workflow, son test
(`tests/test_versions_de_python.py`) et l'architecture.
Il ajoute à la CI de l'atelier, un format que d'autres parties lisent :
revue adversariale (`socle-review`).

## Revues

### Passe 1 — 2026-11-29

Commits : a86b205c..8e46c369

- Ouvre : rien
