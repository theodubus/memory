<!-- socle: couche=backlog zone=publique -->
# B-0406 — Sans le serveur GitHub de l'agent, il ne peut plus fusionner sa pull request : le hook refuse gh api PUT et gh pr merge, même quand la politique permet la fusion

> statut : ouvert · origine : J-2026-11-30-B · lu : backlog@4b933ff8 · réserve : vu le 30 novembre dans l'atelier et sur turtle_survival ; chess, sur un autre compte, à vérifier ; pendant la pause, Théo fusionne · trié : L-0064

La politique permet à l'agent de fusionner sa pull request (D-0092) en
retirant `merge_pull_request` de la liste `tools` de `[irreversible]` :
seul l'outil du serveur GitHub de l'agent est alors permis. Le hook
avant outil refuse toujours `gh pr merge` et `gh api` en `PUT`, `PATCH`
ou `DELETE` (`engine/socle/hooks.py`), quelle que soit la politique.

Le 30 novembre, la session de l'atelier n'avait plus ce serveur : seul
`gh api` y joignait GitHub, et le hook a refusé la fusion de la PR #131,
CI verte, comme une action irréversible. La session qui a installé le
socle sur turtle_survival le dit aussi : serveur retiré pour
l'organisation, pull request ouverte par `gh api` (J-2026-11-30-A, J-2026-11-30-B).
Depuis, chaque pull request que l'agent pourrait fusionner attend
l'humain. Chess tourne sur un autre compte : à vérifier.

Toucher au refus change un garde-fou : la spécification porte son modèle
de menace (une fusion par `gh api` vers une autre branche que celle de
l'agent, une autre pull request que la sienne, une CI pas verte).

Une issue sans toucher au socle : le connecteur GitHub de claude.ai,
connecté sur le compte, rendrait un outil de fusion à chaque session
neuve de ce compte. Le hook ne reconnaît les outils irréversibles que
sous le préfixe exact `mcp__github__` (`IRREVERSIBLES_OUTILS`, comparé
par `re.fullmatch`) : un connecteur dont les outils portent un autre
préfixe échapperait à tous ces refus, fusion comprise, même sous une
politique qui ne la permet pas. Le nom de ses outils est à relever dans
une session avant de compter sur lui.

## Satisfait quand

- [ ] Dans une session sans le serveur GitHub, sous une politique qui permet
  la fusion, l'agent fusionne sa propre pull request à CI verte ; sous une
  politique qui ne la permet pas, il est refusé comme aujourd'hui.
