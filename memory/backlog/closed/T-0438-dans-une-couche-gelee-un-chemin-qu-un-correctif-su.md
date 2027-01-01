<!-- socle: couche=backlog zone=publique -->
# T-0438 — Dans une couche gelée, un chemin qu'un correctif suivi autrefois écrivait vaut comme un fichier supprimé

> statut : fait · origine : J-2027-01-01-A · besoin : B-0563 · lu : backlog@118634db · ref : ce commit

`engine/socle/checks_memory.py` : avec `historique`, `_existe` lit aussi les fichiers qu'écrivaient les correctifs que l'historique du dépôt porte, en un seul appel de git, et seulement
quand rien d'autre n'a fait reconnaître le chemin.

## Fait quand

- [x] un test retire le correctif : la citation du journal passe, celle du chantier actif est refusée
- [x] un chemin jamais porté reste refusé, dans le journal aussi
