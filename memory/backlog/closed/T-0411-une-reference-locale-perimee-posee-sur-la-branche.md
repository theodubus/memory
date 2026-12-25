<!-- socle: couche=backlog zone=publique -->
# T-0411 — Une référence locale périmée, posée sur la branche par défaut, ne rend plus caduque la passation fusionnée

> statut : fait · origine : J-2026-12-25-A · besoin : B-0541 · lu : backlog@1e8415b2 · ref : ce commit

Un commit : `caduque` (`engine/socle/handoff.py`) ne tient plus pour des commits poussés ceux de la branche par défaut où GitHub a
fusionné la passation, quand la référence locale de sa branche n'est qu'une copie de celle-ci. Ses tests, une note de version dans les
deux langues.

## Fait quand

- [x] La référence locale posée sur la branche par défaut, la passation fusionnée : aucune alerte, là où le commit d'avant en rend une ;
  de même quand la branche par défaut a encore avancé depuis
- [x] Un commit poussé après la passation, la pull request fusionnée ou non, se dit toujours caduc
