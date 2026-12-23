<!-- socle: couche=backlog zone=publique -->
# T-0377 — Essayer la fusion automatique de GitHub sur ce dépôt, le hook la laissant passer à l'agent

> statut : ouvert · origine : J-2026-12-23-Z · besoin : B-0516 · ref : D-0363 · lu : backlog@18713293

La voie est dans B-0516, l'accord de Théo dans D-0363. Le hook laisse passer, sous une politique
qui permet la fusion, la demande de fusion automatique de la pull request de l'agent, et sa
désarmée, dans la forme de la session cloud
(`gh api -X PUT repos/<dépôt>/pulls/<n>/ccr/auto_merge`) : même dépôt, mêmes conditions que la
fusion directe. Le skill `socle-batch` dit quand l'armer (lot relu, clos, rien en attente) et de la
désarmer si une demande se pose ensuite. La fusion directe reste, là où GitHub n'offre pas
l'automatique : un dépôt privé d'un compte gratuit.

L'essai se fait sur la prochaine pull request à fusionner, la case « Allow auto-merge » cochée par
Théo. La 205 n'en est pas une tant que l'étude de la mémoire privée (T-0376) n'est pas tranchée,
sauf si Théo laisse sortir ce qu'elle porte.

## Fait quand

- [ ] Le hook laisse armer et désarmer la fusion automatique de la pull request de l'agent, et la refuse pour un autre dépôt ou sous une politique qui ne permet pas la fusion
- [ ] Une session réveillée sans Théo l'arme sans refus du mode automatique, et GitHub fusionne sur CI verte
- [ ] Les workflows de `main` partent après cette fusion, la distribution comprise
