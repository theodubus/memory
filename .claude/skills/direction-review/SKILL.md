---
name: direction-review
description: Ce qui s'ajoute dans ce dépôt au skill du produit socle-direction-review, la revue de cap : le but du socle, les données de l'atelier, le rythme de Théo. À utiliser dans ce dépôt quand l'état dit la revue de cap due, à la clôture d'un jalon, ou quand Théo la demande, avant d'annoncer le lot suivant, avec le skill socle-direction-review.
---

# La revue de cap dans ce dépôt

La procédure est celle du produit, le skill `socle-direction-review`, et
son dossier, `python3 .socle/socle direction`. Ce skill ne dit que ce qui
s'y ajoute ici. Ses raisons : D-0145, B-0310, J-2026-11-20-D,
J-2026-11-20-E ; sa forme générique : B-0466, D-0323.

## Quand

L'état la dit due tous les cinq lots clos (C-0039@0ef785d3, le rythme par défaut
de `[direction_review] every_batches`), et elle se tient aussi à la
clôture d'un jalon, ou quand Théo la demande. Le compte part de la revue
21, tenue à la clôture de L-0089 (J-2026-12-20-L), que J-2026-12-20-AP
consigne avec `revue-de-cap : L-0089`.

## Ce qui s'ajoute à sa consigne

En tête : « Tu fais la revue de cap du dépôt memory, qui fabrique le
socle. AGENTS.md s'applique ; tu n'écris rien dans le dépôt. » Puis :

- **Le but** : `docs/fabrication/but-et-tri.md` (D-0167), la mesure de
  tout le reste ; puis le cadrage, `memory/archives/cadrage-2026-10-10.md`,
  et le chantier actif, ses consignes et ses prochaines étapes.
- **Le fond** : la revue juge aussi le fond et suggère sur le fond, pas
  seulement la direction (C-0038@f34b7bc2).
- **L'effort**, par dossier : `engine/socle/`, `tests/`, `memory/`,
  `docs/` ; la convergence compte aussi les entrées ouvertes par une revue
  (J-2026-11-24-C).
- **Les coûts** : les paragraphes « Coût » des entrées du journal qui
  closent ou relisent un lot, et `docs/fabrication/consommation.md`.
- **Le hook de l'agent** : sur lui, seule une preuve vue en session vaut
  (ADR-0098).
- **Interdits**, en plus : lire ou ajouter un autre dépôt (C-0011@2c259378).

## Qui

Le modèle du relecteur est celui que dit le chantier actif ; sur celui de
la session, le sous-agent se lance sans `model` (B-0251).

## Ce que l'orchestrateur en fait, en plus

L'entrée du journal s'intitule « Revue de cap n », numérotée à la suite
des précédentes ; le coût en points de chaque fenêtre se lit par
`list_events`. Le journal tient le compte des revues dont Théo a retenu
quelque chose. Ce qu'il retient entre au backlog s'il passe les trois
tests de `docs/fabrication/but-et-tri.md`.
