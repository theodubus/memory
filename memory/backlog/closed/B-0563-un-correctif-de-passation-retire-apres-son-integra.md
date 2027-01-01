<!-- socle: couche=backlog zone=publique -->
# B-0563 — Un correctif de passation retiré après son intégration fait refuser le journal qui cite un fichier qu'il contenait : le correctif reste pour toujours

> statut : fait · origine : J-2027-01-01-A · lu : backlog@118634db · ref : J-2027-01-01-B

Vu dans 3D-chess sous la 0.7.0 (issue 251, 3D-chess-B-0022). Le journal d'une session cite un fichier que seul le correctif d'une passation contenait. Tant que le correctif est suivi, le
contrôle l'accepte (B-0008@802b31c5). Une fois servi et retiré, comme le demande le rangement d'un lot, `verify --fast` refuse la citation ; le journal étant en ajout seul, elle ne se
corrige pas, et mille lignes de correctif restent dans le dépôt. Rejoué sur la 0.7.4.

Un fichier supprimé, lui, vaut toujours dans une couche gelée, parce qu'il a existé quand elle l'a cité. Un correctif suivi autrefois dit la même chose.

## Modèle de menace

Le contrôle arrête un chemin inventé ou mal écrit. Il laisse passer, dans une couche qui ne se réécrit pas, un chemin que le dépôt a porté un jour, lui-même ou dans un correctif suivi. Une
couche qui se réécrit ne gagne rien.

## Satisfait quand

- [x] un correctif de passation se retire sans que le journal qui cite un de ses fichiers soit refusé
- [x] un chemin que ni le dépôt ni aucun de ses correctifs n'a jamais porté reste refusé
