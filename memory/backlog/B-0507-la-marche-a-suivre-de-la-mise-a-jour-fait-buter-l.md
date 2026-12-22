<!-- socle: couche=backlog zone=publique -->
# B-0507 — La marche à suivre de la mise à jour fait buter l'agent : une ligne « !! coupé » ordinaire tenue pour une faute, les notes lues par un script que le hook refuse

> statut : ouvert · origine : J-2026-12-22-AL · lu : backlog@19e780c6

Vu chez chess à sa mise à jour du 22 décembre
(`docs/fabrication/chess/mise-a-jour-2026-12-22-soir.md`). Le skill
`socle-update` demande un état sans ligne « !! coupé » ; celui de chess en
imprimait déjà une avant, à cause du nombre de ses tâches prêtes, et rien n'y
est perdu. Il renvoie aussi au fichier des notes de version sans dire par quoi
le lire : l'agent a pris un script en ligne, que le hook refuse.

## Satisfait quand

- [ ] Une mise à jour d'un projet dont l'état se coupe d'ordinaire n'y voit pas une faute, et lit les notes sans refus du hook
