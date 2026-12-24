<!-- socle: couche=backlog zone=publique -->
# B-0531 — Un projet ne peut pas choisir la version d'Ubuntu de sa CI : les workflows du socle tournent sur ubuntu-latest, passé à la 26.04

> statut : fait · origine : J-2026-12-24-S · lu : backlog@83221dcb · ref : D-0381

Vu chez Alarme en 0.3.3 (`docs/fabrication/alarme/mise-a-jour-2026-12-24.md`, défaut 2) ; vérifié ici : `ubuntu-latest` donne
Ubuntu 26.04.1 dans une CI de l'atelier du 24 décembre. Les workflows du socle (la CI, sa moitié privée, la copie publique, le
balayage de mutation) y tournent tous, dans des fichiers protégés que l'installeur récrit : un projet dont les outils dépendent
de cette version ne la choisit par aucune voie permise. Alarme a fixé les versions de ses outils à la place.

## Satisfait quand

- [x] Un projet choisit la machine de sa CI par un réglage que la mise à jour garde, et chaque workflow du socle la prend
- [x] Un projet qui ne choisit rien garde ses workflows à l'identique
