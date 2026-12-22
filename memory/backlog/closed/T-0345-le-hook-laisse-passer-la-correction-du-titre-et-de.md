<!-- socle: couche=backlog zone=publique -->
# T-0345 — Le hook laisse passer la correction du titre et de la description d'une pull request du dépôt, et rien d'autre par PATCH

> statut : fait · origine : J-2026-12-22-P · ref : ADR-0126@5547db05, ce commit · besoin : B-0495 · lu : backlog@54260f02

Une porte à côté de `fusion_par_l_api` (`engine/socle/hooks.py`), sur la
lecture de `gh api` qui existe déjà (`_gh_api`), et sa décision, qui précise
le point 2 d'ADR-0126@5547db05. La note de version, française et anglaise.

## Fait quand

- [x] un test : `gh api -X PATCH repos/<origine>/pulls/<n>` passe avec les seuls champs `title` et `body`, par `-f` ou `-F`, un `body` lu d'un fichier (`-F body=@…`) compris
- [x] un test : tout autre champ (`state`, `base`), aucun champ, `--input`, un autre dépôt, un autre chemin sont refusés, et le refus dit ce qui passe
- [x] un test : un terme privé dans le titre ou la description est refusé, comme à l'ouverture
