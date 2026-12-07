<!-- socle: couche=backlog zone=publique -->
# T-0270 — Un jalon porte un rang que l'ordre des jalons suit sans bloquer ; deux jalons indépendants sans rang se disent rangés par leur numéro

> statut : fait · origine : J-2026-12-06-E · besoin : B-0420 · lu : backlog@cbb9505e · ref : D-0270, ce commit

Sur la décision de Théo (D-0270, option (b) avec (a)) : un champ
`rang` d'un jalon, que l'humain pose, ordonne deux jalons qu'aucun
`après` n'ordonne, sans que l'un bloque l'autre (`Graphe.dans_l_ordre`,
`engine/socle/memory.py`) ; le prochain jalon et la feuille de route le
suivent. Deux jalons ouverts qui n'attendent que le même, sans rang
entre eux, se disent rangés par leur numéro, dans l'état et la feuille
de route, comme `alertes()` le dit déjà de deux lots : l'agent demande
alors l'ordre à l'humain. `FORMAT.md` dit le champ. Avec sa note de
version, française et anglaise.

Avant son lot : si l'avertissement change une valeur attendue (la
maquette validée de la feuille de route range plusieurs jalons), une
question ou une demande nomme chaque test.

## Fait quand

- [x] Un test : deux jalons indépendants suivent leur rang ; sans rang, l'état et la feuille de route disent qu'ils sont rangés par leur numéro
