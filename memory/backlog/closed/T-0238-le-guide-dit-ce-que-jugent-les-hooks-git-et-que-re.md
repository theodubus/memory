<!-- socle: couche=backlog zone=publique -->
# T-0238 — Le guide dit ce que jugent les hooks git, et que rebase et am se jugent au push

> statut : fait · origine : J-2026-11-29-H · besoin : B-0387 · ref : ADR-0121, ce commit · lu : backlog@8e87c317

Le point 5 d'ADR-0121 : le guide (`engine/socle/HELP.md` et sa version
anglaise) dit quel hook juge le commit de chaque commande, et que ceux
de `git rebase` sans conflit et de `git am` se jugent au push. Les notes
de version du lot, française et anglaise (ADR-0078).

## Fait quand

- [x] le guide, dans ses deux langues, dit que prepare-commit-msg juge le commit d'agent que le hook avant commit n'a pas vu, et que `git rebase` sans conflit et `git am` se jugent au push et en CI
- [x] un test montre le hook avant envoi refuser un défaut porté par un commit qu'aucun hook du commit n'a jugé
- [x] les notes de version du lot, française et anglaise, disent ce qui change pour un projet installé
