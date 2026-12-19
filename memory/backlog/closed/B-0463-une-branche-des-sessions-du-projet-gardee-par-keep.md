<!-- socle: couche=backlog zone=publique -->
# B-0463 — Une branche des sessions du projet, gardée par keep_branches parce que son nom a le préfixe de celles d'un autre agent, n'est jamais dite à supprimer, même contenue

> statut : fait · origine : J-2026-12-16-E · ref : B-0445, T-0313, D-0303 · lu : backlog@61369264

Le constat 6 de chess (J-2026-12-14-A, repris le 16 décembre, J-2026-12-16-E) : la
politique de chess garde `ccr-*` (`[human] keep_branches`), le préfixe
des sessions dédiées à `ui/`, celles d'un autre agent, par une décision
de Théo ; des sessions de chess elles-mêmes ont poussé sur des branches
de ce préfixe (`ccr-17cadabb-gmmbhq`, `ccr-5f6205e9-xuhqxj` : mémoire,
`tools/`, `.github/`, rien sous `ui/`), contenues dans la branche par
défaut, que l'état ne dit jamais à supprimer
(`human.branches_a_supprimer` saute toute branche gardée). Théo, mot
pour mot : « Et le fait de pas avoir dit les branches a supprimer,
defaut du socle ? ». Écarté par B-0445 le 14 décembre, avant
C-0036@1dd1e2aa, une branche gardée exprès (de version, par exemple)
devant aussi être signalée.

Théo a choisi (a) (D-0303), sa tâche est T-0313. Les options posées : (a) dire quand même une branche gardée que la branche par défaut
contient et dont aucun commit ne touche les chemins tiers (`[thirdparty]
paths`) ; (b) qu'une entrée de `keep_branches` porte aussi une condition
sur les chemins touchés ; (c) dire toute branche gardée contenue, sur
une ligne à part.

## Satisfait quand

- [x] Une branche d'une session du projet, contenue dans la branche par défaut, revient à l'humain comme supprimable même quand son nom a le préfixe d'une branche gardée ; une branche que l'humain garde exprès ne revient pas (T-0313)
