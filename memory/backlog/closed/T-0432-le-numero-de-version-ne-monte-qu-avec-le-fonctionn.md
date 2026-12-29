<!-- socle: couche=backlog zone=publique -->
# T-0432 — Le numéro de version ne monte qu'avec « Le fonctionnement » relu, et la page d'accueil se relit à chaque version

> statut : fait · origine : J-2026-12-29-K · besoin : B-0558 · lu : backlog@118634db · ref : ce commit

La suggestion 2 (D-0398) : dans les garde-fous d'ici, un `[[docmap]]` lie `engine/socle/__init__.py`, qui ne porte que le numéro, à
`engine/socle/HOW-IT-WORKS.md` ; relu sans rien changer, le commit le dit par `Dispense-doc:`. La page d'accueil change déjà à chaque version, par son numéro : une ligne de
`delegate-lot` la fait relire.

## Fait quand

- [x] `docs.correspondance` refuse la plage qui monte le numéro sans toucher au fonctionnement, et passe sur celle qui le change (relevé au journal)
