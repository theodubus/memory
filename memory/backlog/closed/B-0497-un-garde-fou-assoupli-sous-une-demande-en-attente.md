<!-- socle: couche=backlog zone=publique -->
# B-0497 — Un garde-fou assoupli sous une demande en attente ne se pousse pas, alors qu'un fichier protégé le peut : l'humain répond sans le lire dans la pull request

> statut : fait · origine : J-2026-12-22-P · ref : D-0071@9b06b40c, J-2026-12-22-M@f7e5ae45, ce commit · lu : backlog@54260f02

Vu chez JustCook le 22 décembre : quatre skills de la mise à jour
dépassaient le plafond du projet. Sans la clé relevée, `memoire.budgets` les
refuse ; avec elle, `cliquet.garde-fous` refuse le push jusqu'à la réponse.
Quatre fichiers et la clé sont donc restés dans le conteneur de l'agent, et
Théo a répondu sans les voir dans la pull request. Pour un fichier protégé
dans le même cas, il a déjà choisi l'inverse (D-0071@9b06b40c) : sa demande
poussée, le fichier part, et la CI reste rouge jusqu'à la réponse.

## Modèle de menace

Ce que la règle arrête ne change pas : aucun assouplissement n'entre dans la
branche par défaut sans demande validée. La CI le refuse toujours, et le
hook ne le laisse partir que si la branche par défaut exige cette CI avant
toute fusion. Laissé passer : un assouplissement que cite une demande
poussée, visible dans la pull request, le temps de la réponse.

## Satisfait quand

- [x] l'humain lit dans la pull request le garde-fou assoupli que sa réponse approuve, avant de répondre
- [x] rien d'assoupli ne fusionne sans sa réponse
