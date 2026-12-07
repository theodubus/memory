<!-- socle: couche=backlog zone=publique -->
# T-0251 — docs.copie ignore les lignes citées d'une consigne rangée au journal, comme dans les consignes

> statut : fait · origine : J-2026-11-30-R · besoin : B-0411 · lu : backlog@5646fa13 · ref : D-0262, ce commit

`docs.copie` ignore les lignes citées (`>`) d'une consigne rangée au
journal par `socle archive`, comme il le fait déjà dans le fichier des
consignes (ADR-0112) ; le reste de l'entrée se juge comme avant. Avec
sa note de version, française et anglaise.

## Fait quand

- [x] un test range une consigne levée dont la source est une entrée du journal qui cite son texte exact, de plus de 200 caractères, et `docs.copie` ne refuse pas le rangement
- [x] un test garde refusé, au journal, un paragraphe non cité recopié d'un autre fichier
