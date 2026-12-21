<!-- socle: couche=backlog zone=publique -->
# B-0485 — Chaque commit poussé après une passation programmée la fait récrire, l'utilisation des deux fenêtres relue, quand seul ce qui attend change

> statut : fait · origine : J-2026-12-21-X · ref : B-0479, ce commit · lu : backlog@ec8caed0

Vu en usage réel le 21 décembre (le constat 28 de chess,
`docs/fabrication/chess/mise-a-jour-2026-12-21.md`). Le skill
`socle-handoff` veut la passation en dernier commit : « un commit
nécessaire après, avant la fusion, réécrit la passation (`write`) dans ce
même commit ». Programmée, elle s'écrit avec `--usage`, l'utilisation des
deux fenêtres et leurs remises à zéro, à relire chaque fois. Chez chess,
la session du 21 décembre après-midi l'a récrite trois fois en
continuant de répondre à Théo, chaque fois pour une ligne de « Ce qui
attend ». Depuis B-0479, chaque tour qui finit en attendant l'humain
prépare sa passation : le cas revient plus souvent.

## Satisfait quand

- [x] Une passation dont seul « ce qui attend » change se récrit sans relire l'utilisation des fenêtres, son départ et son utilisation gardés tant qu'ils valent
