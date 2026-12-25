<!-- socle: couche=backlog zone=publique -->
# T-0409 — `socle show --index decisions` et `socle new adr` tiennent sous ce que Claude Code montre en entier, et disent où lire le reste

> statut : fait · origine : J-2026-12-24-AF · besoin : B-0539 · lu : backlog@3fcfcbbe · ref : ce commit

Un commit : la décision de la voie d'abord, puis `lignes_index` (`engine/socle/memory.py`) et `_texte_index`
(`engine/socle/cli.py`), leurs tests, `engine/socle/FORMAT.md`, une note de version dans les deux langues. L'empreinte de l'index ne
change pas pour les entrées déjà écrites.

## Fait quand

- [x] Avec 400 décisions aux titres longs, chaque sortie de l'index tient sous la borne ; elle la passait avant
- [x] Ce qui manque se dit, et la commande donnée le rend
- [x] Une empreinte `lu : decisions@…` écrite avant le changement passe encore
