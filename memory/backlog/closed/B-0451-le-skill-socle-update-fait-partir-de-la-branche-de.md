<!-- socle: couche=backlog zone=publique -->
# B-0451 — Le skill socle-update fait partir de la branche de la pull request ouverte sans dire le cas d'une pull request d'une autre session, où l'agent cloud ne peut pas pousser

> statut : fait · origine : J-2026-12-16-A · ref : B-0450@946502bc, ADR-0143@9262ddf2, ce commit · lu : backlog@b7cad888

Relevé à la mise à jour de turtle_survival, le 16 décembre
(J-2026-12-16-A). L'étape 1 du skill `socle-update` fait partir « sur la
branche de la pull request ouverte s'il y en a une (une seule ouverte à
la fois) » ; le prompt qu'il remplace disait « ta pull request ». Dans
turtle_survival, la pull request ouverte était celle d'une autre
session, pour un lot inachevé : l'agent cloud ne pousse que sur la
branche de sa session, et l'`AGENTS.md` du projet lui fait demander à
l'humain ce qu'une session neuve fait de la pull request d'une autre.
L'agent s'est arrêté pour demander, avec trois options, après avoir
éprouvé la mise à jour dans un worktree : un aller-retour avec l'humain
que le skill pouvait prévoir.

La mise à jour ne touche que les fichiers du socle ; un lot du projet en
cours, les siens. Le skill dit le cas : la pull request de la session
elle-même, ou celle d'une autre, où la question à l'humain se pose
d'emblée, avec l'option d'une pull request de plus, pour la seule mise à
jour, depuis la branche par défaut.

## Satisfait quand

- [x] Le skill `socle-update` dit, dans les deux langues, de partir de la pull request ouverte de la session elle-même, et, devant celle d'une autre session, de poser d'emblée la question à l'humain avec l'option d'une pull request pour la seule mise à jour depuis la branche par défaut
