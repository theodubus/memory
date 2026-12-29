<!-- socle: couche=backlog zone=publique -->
# B-0560 — La lecture des rapports de mutation additionne ceux des copies de travail : les survivants comptent double, et --record écrirait des plafonds trop hauts

> statut : fait · origine : J-2026-12-29-M · lu : backlog@118634db · ref : J-2026-12-29-N

Vu dans turtle_survival sous la 0.7.0 (issue 246, turtle_survival-B-0053) : `lire_stryker`, dans `engine/socle/mutation.py`, cherche tous les `mutation.json` sous le dépôt, ceux que
des sous-agents ont laissés dans `.claude/worktrees/` compris, et les additionne sans rien dire : 2 672 survivants au lieu de 1 336. Un `mutation-run --record` écrirait alors
des plafonds deux fois trop hauts, un garde-fou qui ne garde plus rien.

Rejoué ici sur la 0.7.2, avec un rapport et sa copie : chaque mutant compte deux fois. Les lecteurs des autres outils cherchent de même, dans tout le dépôt. En attendant :
retirer les copies de travail avant de mesurer.

## Satisfait quand

- [x] un rapport laissé dans une copie de travail ne change aucun compte, quel que soit l'outil de mutation
