<!-- socle: couche=backlog zone=publique -->
# B-0468 — Sous une politique qui permet la fusion à l'agent, la reprise renvoie à l'humain la fusion de la pull request ouverte de la session d'avant

> statut : fait · origine : J-2026-12-19-J · lu : backlog@380ac451 · ref : T-0316, ADR-0145

Le constat 22 de chess (`docs/fabrication/chess/retours-2026-12-19.md`),
vu en usage réel le 17 décembre, et que Théo a relevé lui-même chez
chess, « plusieurs fois » : une gêne qu'il nomme (C-0036@1dd1e2aa). La
politique de chess permet la fusion à l'agent, par une de ses décisions ; la pull
request 405 de chess est pourtant restée ouverte, verte, jusqu'à lui.

Vérifié dans le moteur : quand la passation est sur la branche d'une
autre session, la garde imprime d'abord « si l'outil GitHub de la
session le peut, fusionner d'abord sa pull request », puis, si sa branche a une
pull request ouverte, « n'en ouvrir aucune avant sa
fusion, que « Pour toi » demande à l'humain » (`autre-branche-fusion`
et `partir-de-la-reference`, `engine/socle/templates/handoff-steps.md`).
En session cloud, le seul outil est `gh api`, et le hook avant outil
n'y laisse fusionner que la pull request dont la tête est le commit de
tête du clone, poussé par lui (`fusion_par_l_api`,
`engine/socle/hooks.py`) : « le commit de tête n'est pas un de ceux que
ce clone a poussés ». La première étape ne se fait donc jamais, et la
seconde renvoie la fusion à l'humain.

Le contournement de chess : ouvrir la pull request de la session, qui
porte tous les commits de l'autre, et la fusionner ; GitHub tient alors
l'autre pour fusionnée. Chess propose que la garde le prescrive quand la
politique permet la fusion à l'agent et que la branche de la session
contient celle de l'autre. Une autre voie à peser : la branche de la
session partie de la tête de l'autre et poussée telle quelle, avant tout
commit, le clone a poussé ce commit, et le hook laisse fusionner la pull
request de l'autre. Le choix se fait dans le lot qui le prend, par une
ADR, avec les conditions de la fusion par l'agent du skill
`socle-batch` (CI verte sur la tête, revue du lot faite, aucune demande
en attente) ; le hook ne s'assouplit pas.

## Satisfait quand

- [x] Sous une politique qui permet la fusion à l'agent, une reprise sur la branche d'une autre session dont la pull request est ouverte mène cette pull request à la fusion sans renvoyer le geste à l'humain, aux conditions de la fusion par l'agent (T-0316, ADR-0145)
- [x] Sous une politique qui ne la permet pas, la fusion revient toujours à l'humain (T-0316)
