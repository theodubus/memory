<!-- socle: couche=backlog zone=publique -->
# T-0435 — La lecture des rapports de mutation ignore les copies de travail du dépôt, quel que soit l'outil

> statut : ouvert · origine : J-2026-12-29-M · besoin : B-0560 · lu : backlog@118634db

Une seule recherche des rapports pour tous les lecteurs de `engine/socle/mutation.py`, qui n'entre pas dans une copie de travail placée sous le dépôt.

## Fait quand

- [ ] un test par outil : un rapport, puis le même dans une copie de travail, donnent les mêmes comptes
