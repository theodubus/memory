<!-- socle: couche=backlog zone=publique -->
# T-0391 — Le workflow posé ne se lance au push que sur la branche par défaut ; une pull request le lance une fois par push

> statut : fait · origine : J-2026-12-24-D · besoin : B-0524 · lu : backlog@ffac9497 · ref : ce commit

La spécification de B-0524, dans le gabarit `engine/socle/templates/socle.yml`, sa traduction et `ignorer_aux_envois`
(`engine/socle/installer.py`), puis le workflow de l'atelier et `python-versions.yml`.

Un test change de valeur attendue : `test_la_ci_posee_ecarte_les_branches_jetables_des_envois`
(`tests/test_branches_jetables.py`) attend `branches-ignore: ["proto/**"]` sous `push:` ; il attendrait `branches: ["main"]`.
Théo l'accepte le 24 décembre, pour ce test et cette valeur (D-0376).

## Fait quand

- [x] Un test : le workflow posé ne se lance au push que sur la branche par défaut du projet, quel que soit son nom, et sur une étiquette
- [x] Un test : celui d'un projet à copie publique se lance toujours à chaque push

Le voir ici, sur une pull request, passe à T-0397 : le workflow de ce dépôt est protégé, et attend l'accord de Théo.
