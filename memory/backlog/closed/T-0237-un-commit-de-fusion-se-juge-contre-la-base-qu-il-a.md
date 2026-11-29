<!-- socle: couche=backlog zone=publique -->
# T-0237 — Un commit de fusion se juge contre la base qu'il aura une fois fait

> statut : fait · origine : J-2026-11-29-H · besoin : B-0387 · ref : ADR-0121, ce commit · lu : backlog@8e87c317

Le point 4 d'ADR-0121 : quand `MERGE_HEAD` existe, le jugement de
l'index par les hooks git part de `git merge-base <branche par défaut>
HEAD <MERGE_HEAD…>`. Mesuré sur un clone jetable : une branche partie
d'un `main` ancien qui fusionne le `main` actuel est refusée à tort
(`memoire.lectures`) contre la base d'avant la fusion.

## Fait quand

- [x] un test montre un commit de fusion d'agent de `git merge` jugé par prepare-commit-msg, et refusé quand la fusion apporte un défaut de la branche
- [x] un test montre la fusion de la branche par défaut avancée dans une branche partie de plus tôt acceptée, là où la base d'avant la fusion la refusait
