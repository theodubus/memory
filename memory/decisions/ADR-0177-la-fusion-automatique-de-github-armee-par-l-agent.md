<!-- socle: couche=decisions zone=publique -->
# ADR-0177 — La fusion automatique de GitHub, armée par l'agent sous les conditions de la fusion directe, la tête de la pull request lue par le hook

> statut : acceptée · date : 2026-12-23 · validation : D-0367@01df7fb4 · source : T-0377@3af7c788, B-0516@25ce45a6, D-0363@f883188e, ADR-0126@5547db05, ADR-0098@3081a5ed, ADR-0124@2dc00192 · lu : decisions@cf96c57f

## Contexte

En session cloud programmée, le mode automatique de Claude Code refuse parfois la fusion directe
que la politique permet à l'agent, et personne n'est là pour répondre (B-0516@25ce45a6). Sa règle
excepte la fusion automatique d'un dépôt protégé : l'agent la demande, et GitHub fusionne quand les
contrôles exigés sont verts. Théo en accepte l'essai (D-0363@f883188e).

ADR-0126@5547db05 la refusait : elle « fusionnerait plus tard une tête que l'agent ne fixe pas ». La
route de la session cloud, `repos/<propriétaire>/<dépôt>/pulls/<n>/ccr/auto_merge`, ne prend en
effet aucun commit de tête.

## Décision

ADR-0126@5547db05 est amendée sur la fusion automatique. Sous une politique qui permet la fusion :

1. **Armer** (`gh api -X PUT` sur cette route) passe quand le dépôt est celui de l'origine, en toutes
   lettres ; quand le seul champ donné, s'il y en a un, est `merge_method` ; et quand la tête de la
   pull request est le commit de tête du projet, que ce clone a poussé. Cette tête, le hook la lit
   lui-même par l'API, en dernier, une fois le reste vérifié. Si GitHub ne la donne pas, il refuse.
2. **Désarmer** (`-X DELETE` sur la même route) ne demande que le dépôt de l'origine : l'agent qui a
   déjà un commit de plus doit pouvoir désarmer avant de le pousser, et désarmer ne fusionne rien.
3. `gh pr merge --auto`, l'outil `mcp__github__enable_pr_auto_merge` et toute autre écriture par
   l'API restent refusés comme avant. La fusion directe reste.
4. **Dans ce dépôt, pendant l'essai**, ADR-0124@2dc00192 est amendée : une fusion armée n'attend pas
   le travail sous Python 3.11, que l'ensemble de règles de `main` n'exige pas, et que GitHub ne
   connaît donc pas. Son verdict se lit après la fusion, comme celui sous 3.14, et un échec devient un
   correctif ; connu avant la fusion, il fait désarmer. Une fusion qui publie une version reste
   directe, le travail sous 3.11 attendu. Exiger ce travail dans les règles de `main` lèverait
   l'exception : un réglage de Théo, à lui proposer si l'essai marche.

Le modèle de menace est dans B-0516, sa section de ce nom.

Écarté : exiger le commit de tête dans la commande, que l'agent recopierait sans que GitHub le
vérifie ; refuser `git push` sur une branche armée, qui demanderait GitHub à chaque push : le skill
dit de désarmer avant.

## Conséquences

Le hook appelle le réseau pour cette commande seule, cinq secondes au plus ; il ne le faisait pour
aucune. Après l'armement, un commit poussé sur la branche part avec la fusion si la CI exigée le
juge vert : c'est le risque que D-0367@01df7fb4 a dit à Théo.

GitHub n'arme que si un contrôle exigé manque encore : sans protection de branche, ou dans un dépôt
privé d'un compte gratuit, l'agent garde la fusion directe. Se défait en retirant
`fusion_automatique_par_l_api` de `engine/socle/hooks.py`, avec ses tests.
