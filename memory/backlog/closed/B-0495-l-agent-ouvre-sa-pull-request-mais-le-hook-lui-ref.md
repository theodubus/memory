<!-- socle: couche=backlog zone=publique -->
# B-0495 — L'agent ouvre sa pull request, mais le hook lui refuse d'en corriger ensuite le titre et la description

> statut : fait · origine : J-2026-12-22-P · ref : ADR-0098@3081a5ed, ADR-0126@5547db05, J-2026-12-22-M@f7e5ae45, ce commit · lu : backlog@54260f02

Vu chez JustCook le 22 décembre, et rapporté par Théo (J-2026-12-22-M@f7e5ae45),
la preuve qu'ADR-0098@3081a5ed demande : la description de sa pull request 12
disait encore d'attendre une réponse déjà donnée, et l'agent n'a pas pu la
corriger. Une session cloud n'a que `gh api`, dont le hook refuse tout
`PATCH`, alors qu'il laisse ouvrir la pull request, avec le même titre et la
même description. Rejoué ici : `gh api -X PATCH` sur la pull request est
refusé, `gh pr edit` passe, que la session cloud n'a pas.

## Modèle de menace

Le même `PATCH` peut fermer une pull request, la rouvrir ou changer sa
branche de base : ces champs restent refusés, comme tout autre chemin, un
autre dépôt que l'origine du clone, et un corps lu d'un fichier entier
(`--input`), dont le hook ne voit pas les champs. Un terme privé dans le
texte reste refusé comme à l'ouverture. Laissé passer : corriger la
description de la pull request d'une autre session du même dépôt, que le
hook ne sait pas distinguer ; GitHub en garde l'historique, et rien ne se
perd.

## Satisfait quand

- [x] un agent en session cloud corrige lui-même le titre et la description de la pull request qu'il a ouverte
- [x] fermer une pull request ou changer sa base par la même commande revient toujours à l'humain
