<!-- socle: couche=backlog zone=publique -->
# B-0406 — Sans le serveur GitHub de l'agent, il ne peut plus fusionner sa pull request : le hook refuse gh api PUT et gh pr merge, même quand la politique permet la fusion

> statut : fait · origine : J-2026-11-30-B · lu : backlog@4b933ff8 · ref : D-0259, T-0247 · priorité : haute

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

Le 30 novembre, Théo le fait corriger pendant la pause du socle, dans
une session neuve, avant que chess en ouvre une (D-0259) : le lot de
B-0406, puis la mise à jour de chess.

Toucher au refus change un garde-fou : la spécification porte son modèle
de menace (une fusion par `gh api` vers une autre branche que celle de
l'agent, une autre pull request que la sienne, une CI pas verte).

Pas d'issue côté compte : l'intégration GitHub de claude.ai (« Built-in
integration · By Anthropic ») est active sur le compte de l'atelier, et
la session du 30 novembre n'en reçoit aucun outil (la liste de ses
connecteurs est vide, aucun outil ne porte « github ») ; elle sert l'accès
aux dépôts, par lequel `gh api` pousse et ouvre les pull requests. La
session de chess ouverte avant le changement garde ses outils ; ses
sessions neuves les perdront très probablement. Un serveur GitHub ajouté
à part (un `.mcp.json` et un jeton) rendrait un outil de fusion, mais le
hook ne reconnaît les outils irréversibles que sous le préfixe exact
`mcp__github__` (`IRREVERSIBLES_OUTILS`, comparé par `re.fullmatch`) : un
serveur dont les outils portent un autre préfixe échapperait à tous ces
refus, fusion comprise, même sous une politique qui ne la permet pas.

## Satisfait quand

- [x] Dans une session sans le serveur GitHub, sous une politique qui permet
  la fusion, l'agent fusionne sa propre pull request à CI verte ; sous une
  politique qui ne la permet pas, il est refusé comme aujourd'hui.
