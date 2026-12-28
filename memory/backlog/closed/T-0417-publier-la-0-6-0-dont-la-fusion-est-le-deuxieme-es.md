<!-- socle: couche=backlog zone=publique -->
# T-0417 — Publier la 0.6.0, dont la fusion est le deuxième essai du feu vert du hook

> statut : fait · origine : J-2026-12-26-H · besoin : B-0544 · lu : backlog@928f8a66 · ref : J-2026-12-26-J

Décidée avec Théo (J-2026-12-26-D) : les conditions de D-0353 sont remplies, et les projets n'ont le feu vert qu'à une version. Un commit,
selon `delegate-lot` (« Publier une version ») : le numéro de `engine/socle/__init__.py` et des deux README, « À venir » et
« Unreleased » remplacés par le titre de la version dans les deux fichiers de notes. Sa pull request est à elle seule. La fusion part par la
commande exacte du guide, une fois tous les contrôles verts, Python 3.14 compris ; dans une session où Théo n'a rien écrit, elle vaut
deuxième essai de B-0544.

## Fait quand

- [x] L'étiquette `v0.6.0` est dans le dépôt public, et les trois workflows de `main` sont verts
- [x] Le journal dit qui a autorisé la fusion, le hook ou le juge de Claude Code (`source` de la décision, dans la transcription)
