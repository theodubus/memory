<!-- socle: couche=backlog zone=publique -->
# T-0342 — `socle prune-branches` et l'état laissent la branche d'une pull request que l'origine montre et qui n'est pas fusionnée

> statut : fait · origine : J-2026-12-22-A · besoin : B-0491 · ref : ADR-0157, ce commit · lu : backlog@6a3dfe0a

Le choix : ADR-0157. L'origine montre la tête de chaque pull request
(`refs/pull/<n>/head`), sans dire si elle est ouverte ; mais une tête qui
est celle d'une branche que la branche par défaut ne contient pas n'est
pas fusionnée. `branches.elaguer` laisse cette branche, en nommant la pull
request ; `human.a_faire` ne la donne ni à l'agent ni à l'humain. Une
branche que la branche par défaut contient se supprime comme avant.

Un défaut injecté et son témoin sain dans `engine/socle/selftest.py` ; la
spécification `docs/fabrication/branches-de-l-agent-specification.md`, le
guide et la note de version, français et anglais. Le lot change
`engine/` : `MOTEUR_DE_CHESS` avance au moteur que chess a reçu (B-0368).

## Fait quand

- [x] Un test : la branche contenue dans la branche de travail, dont la tête est celle d'une pull request de l'origine, reste, la commande nomme la pull request, et l'état ne la donne à personne
- [x] Un test : la même branche, une fois dans la branche par défaut, par une fusion ou par squash, se supprime
- [x] `tests/test_mise_a_jour_rejouee.py` passe avec `MOTEUR_DE_CHESS` au moteur de chess du 22 décembre
