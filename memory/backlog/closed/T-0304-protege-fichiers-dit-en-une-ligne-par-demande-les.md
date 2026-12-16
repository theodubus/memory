<!-- socle: couche=backlog zone=publique -->
# T-0304 — protege.fichiers dit en une ligne par demande les fichiers protégés en attente

> statut : fait · origine : J-2026-12-16-B · besoin : B-0455 · lu : backlog@f9be8081 · ref : ce commit

Un commit. `protege.fichiers` dit en une ligne, par demande en attente, ses fichiers en attente, leur nombre et la demande, au lieu d'une ligne par fichier ; un autre refus reste lisible. Une valeur attendue d'un test qui lit ces lignes, s'il en change, se fait valider par Théo avant le commit ; une note de version.

## Fait quand

- [x] Un test, sur quarante fichiers protégés en attente d'une même demande et une autre faute, voit `protege.fichiers` dire en une ligne les fichiers en attente, leur nombre et la demande, et dire l'autre faute
