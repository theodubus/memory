<!-- socle: couche=backlog zone=publique -->
# T-0346 — Le hook avant push lit les garde-fous du commit qui part

> statut : ouvert · origine : J-2026-12-22-P · besoin : B-0496 · lu : backlog@54260f02

`git_pre_push` et `plage_poussee` (`engine/socle/hooks.py`) construisent leur
contexte sur le projet de l'arbre : ses garde-fous se lisent au commit jugé.
Le hook avant commit, qui juge l'index, se vérifie au passage. La note de
version, française et anglaise.

## Fait quand

- [ ] un test : des garde-fous assouplis dans l'arbre, non commités, ne font pas refuser le push d'un commit sain
- [ ] un test : un commit qui assouplit sans demande est refusé au push, même si l'arbre l'a défait
- [ ] une mise à jour du moteur pas encore commitée (ADR-0115) passe comme avant
