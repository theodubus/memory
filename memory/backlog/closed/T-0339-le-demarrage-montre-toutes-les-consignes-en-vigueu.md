<!-- socle: couche=backlog zone=publique -->
# T-0339 — Le démarrage montre toutes les consignes en vigueur, les faits puis les décisions cédant leur place d'abord

> statut : fait · origine : J-2026-12-21-AT · besoin : B-0489 · ref : D-0344@c128ce55, ce commit · lu : backlog@ad9d223d

Un commit dans `engine/socle/state.py` (`borner`) : la place qui manque aux
consignes se prend sur les faits, puis sur les décisions, avant d'en couper
une ; l'état dérivé et le chantier actif gardent leur part. La ligne
`!! coupé` dit toujours ce qui manque. La note de version, française et
anglaise.

Le test `test_quand_tout_depasse_chaque_partie_garde_sa_part` y change ce
qu'il attend, validé par Théo (D-0344@c128ce55).

## Fait quand

- [x] Un test : des consignes au-delà de leur part, toutes montrées, les faits puis les décisions coupés à leur place, la borne tenue ; sans dépassement, rien ne change
