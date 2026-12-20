<!-- socle: couche=backlog zone=publique -->
# B-0461 — L'état redemande l'ordre de deux jalons que l'humain a mis au même rang pour les mener de front

> statut : fait · origine : J-2026-12-16-E · lu : backlog@61369264 · ref : T-0310

Le constat 12 de chess du 16 décembre (J-2026-12-16-E) : Théo a voulu mener de
front deux jalons de chess, ses 4 et 9, qui n'emploient pas la
même ressource, et leur a donné le même rang, 1. L'état imprime depuis, à
chaque démarrage, « jalons rangés par leur numéro : … avant …, sans `après` ni rang entre eux — en demander l'ordre à
l'humain, qui pose un rang » (`memory.lignes_ordre`, et son pendant de
`roadmap`), qu'une session pourrait lui reposer. Un rang égal que
l'humain a posé est un ordre donné : de front.

## Satisfait quand

- [x] Deux jalons auxquels l'humain a donné le même rang ne se signalent plus comme un ordre à demander, ni dans l'état ni dans la feuille de route ; deux jalons sans rang le sont toujours (T-0310)
