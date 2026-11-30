<!-- socle: couche=backlog zone=publique -->
# T-0247 — Sous une politique qui permet la fusion, le hook laisse passer gh api PUT sur la fusion de la pull request dont la tête est le commit local poussé par ce clone

> statut : fait · origine : J-2026-11-30-C · besoin : B-0406 · lu : backlog@f02c51dd · ref : D-0259, ce commit

Sous une politique dont la liste `[irreversible] tools` ne refuse pas
`mcp__github__merge_pull_request` (ADR-0103), le hook de l'agent laisse
passer une seule forme de `gh api` en `PUT` : la fusion d'une pull
request, `repos/<propriétaire>/<dépôt>/pulls/<n>/merge`, le dépôt étant
celui de l'origine (ou `{owner}/{repo}`, dans le projet), avec un champ
`sha` égal au commit local de tête, que ce clone a poussé. GitHub refuse
la fusion d'une pull request dont la tête n'est pas ce `sha` : seule
passe celle du travail de l'agent. Tout autre `PUT`, `PATCH` ou
`DELETE`, `gh pr merge` et la fusion sous la politique par défaut restent
refusés ; le refus dit la condition qui manque. Une décision le fixe, avec
son modèle de menace ; le guide, le skill `socle-batch` et la note de
version, française et anglaise, le disent.

## Fait quand

- [x] un test fait passer, sous une politique qui permet la fusion, `gh api -X PUT repos/<o>/<r>/pulls/1/merge -f sha=<tête poussée>`, et refuser la même commande sous la politique par défaut
- [x] un test refuse, sous une politique qui permet la fusion, la fusion sans `sha`, avec un `sha` qui n'est pas la tête, avec une tête que ce clone n'a pas poussée, vers un autre dépôt, avec `--input`, et un autre `PUT` que la fusion
- [x] l'auto-test injecte la fusion d'une autre tête sous une politique qui la permet, et un témoin sain y fait passer celle de la tête poussée
