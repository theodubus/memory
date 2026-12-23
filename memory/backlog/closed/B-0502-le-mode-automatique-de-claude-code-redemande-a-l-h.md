<!-- socle: couche=backlog zone=publique -->
# B-0502 — Le mode automatique de Claude Code redemande à l'humain l'autorisation d'une fusion que la politique permet déjà à l'agent

> statut : fait · origine : J-2026-12-22-AH · ref : D-0347, ADR-0126@5547db05, C-0036@1dd1e2aa, ce commit · lu : backlog@ee0ed66b

Une gêne que Théo nomme lui-même (C-0036@1dd1e2aa). La politique permet à
l'agent de fusionner sa pull request, et le hook du socle laisse passer la
commande, `gh api` en `PUT` sur le chemin de la fusion (ADR-0126@5547db05) ;
le mode automatique de Claude Code la bloque quand même, et lui demande une
autorisation. Une session programmée attendrait alors sans lui. Vu une fois
le 22 décembre (J-2026-12-22-L@663a4069), écarté jusqu'au prochain blocage
(D-0347, J-2026-12-22-T@cb5c7a7b) ; revenu quatre fois dans des projets le
même jour.

La documentation de Claude Code range cette fusion parmi les blocages par
défaut de ce mode, et dit qu'une règle d'autorisation étroite y reste en
vigueur (J-2026-12-22-O@f7430f8d) : lu, jamais vu marcher.

La règle est livrée (ADR-0166). Première fusion avec elle, en session cloud et en
mode automatique, celle de la 0.3.1 : Claude Code n'a rien demandé à Théo
(J-2026-12-22-AO). Le blocage n'était pas systématique avant elle : la fusion
suivante de l'atelier, ou d'un projet qui l'a reçue, clôt le besoin si elle ne
demande rien non plus.

## Modèle de menace

La règle ne lève que la demande de Claude Code, pour la seule commande de
fusion dans le dépôt du projet. Le hook du socle juge toujours chaque
fusion : le dépôt de l'origine, la tête que ce clone a poussée, la politique
qui la permet. Un projet dont la politique ne la permet pas ne reçoit pas la
règle, et celle d'un projet qui la retire part à la mise à jour suivante. Les
réglages restent un fichier protégé : l'humain approuve la règle dans la
demande de la mise à jour.

## Satisfait quand

- [x] Dans un projet dont la politique permet la fusion par l'agent, une fusion en mode automatique ne demande plus rien à l'humain
