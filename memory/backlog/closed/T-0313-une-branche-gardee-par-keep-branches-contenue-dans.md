<!-- socle: couche=backlog zone=publique -->
# T-0313 — Une branche gardée par keep_branches, contenue dans la branche par défaut, dont aucun commit ne touche les chemins tiers, revient à l'humain comme supprimable

> statut : fait · origine : J-2026-12-16-K · ref : D-0303, ce commit · besoin : B-0463 · lu : backlog@93b57827

Un commit, sur la décision de Théo (D-0303), l'option (a) de B-0463 :
l'état signale à l'humain une branche que `[human] keep_branches` garde,
quand la branche par défaut la contient (par ses commits, ou par son
contenu comme `branches_au_contenu_dans_le_defaut`) et qu'aucun de ses
commits ne touche un chemin de `[thirdparty] paths` ; une branche gardée
qui en touche un reste tue. `engine/socle/human.py`, ses tests, la
documentation de `keep_branches` ; une note de version.

## Fait quand

- [x] Un test voit l'état signaler une branche gardée, contenue dans la branche par défaut, qui ne touche aucun chemin tiers, et taire une branche gardée contenue qui en touche un
