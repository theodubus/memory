<!-- socle: couche=backlog zone=publique -->
# T-0391 — Le workflow posé ne se lance au push que sur la branche par défaut ; une pull request le lance une fois par push

> statut : ouvert · origine : J-2026-12-24-D · besoin : B-0524 · lu : backlog@ffac9497

La spécification de B-0524, dans le gabarit `engine/socle/templates/socle.yml`, sa traduction et `ignorer_aux_envois`
(`engine/socle/installer.py`), puis le workflow de l'atelier et `python-versions.yml`.

Un test change de valeur attendue : `test_la_ci_posee_ecarte_les_branches_jetables_des_envois`
(`tests/test_branches_jetables.py`) attend `branches-ignore: ["proto/**"]` sous `push:` ; il attendrait `branches: ["main"]`.
La question est posée à Théo le 24 décembre : rien ne s'écrit avant sa réponse.

## Fait quand

- [ ] Un test : le workflow posé ne se lance au push que sur la branche par défaut du projet, quel que soit son nom, et sur une étiquette
- [ ] Un test : celui d'un projet à copie publique se lance toujours à chaque push
- [ ] Vu ici, sur une pull request : un push, une seule exécution de « Socle »
