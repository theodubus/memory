<!-- socle: couche=backlog zone=publique -->
# B-0394 — Les appels que le socle fait faire sans utilité claire, sur une séance mesurée, ne sont ni repérés ni retirés

> statut : bloqué · origine : J-2026-11-28-F · ref : D-0248, D-0249 · priorité : basse · lu : backlog@702d9347

Le critère 5 de l'état satisfaisant (JA-0006, D-0249) : la part des
appels que le socle fait faire ne grossit pas ; 37 % sur la séance de
chess du 28 novembre, 36 appels du socle et 8 réveils sur 120
(`docs/fabrication/chess/cout-et-frictions-2026-11-28.md`). Théo retient
ce seuil, avec une réserve (D-0248) : « enfin peut-être voir s'il y a
des appels pas si utiles dont on pourrait se passer, sinon ce seuil est
bien ».

Le relevé de chess compte ces appels par nature, sans dire lesquels :
le prochain relevé que demande le prompt de mise à jour les liste un par
un, avec la commande et ce qu'elle a servi, pour qu'on voie ceux dont
on peut se passer.

Le 29 novembre, T-0243 fait faire cette liste au relevé d'après du
prompt (L-0064, J-2026-11-29-AC). Le besoin attend le relevé que chess
rendra sur sa première séance ordinaire après la mise à jour : bloqué
jusque-là, il se juge alors sur ses deux critères.

## Satisfait quand

- [ ] les appels que le socle a fait faire sur une séance ordinaire mesurée sont listés un par un, avec ce que chacun a servi
- [ ] ceux dont on peut se passer sont retirés, ou la liste dit pourquoi aucun ne l'est
