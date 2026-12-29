<!-- socle: couche=backlog zone=publique -->
# T-0429 — Le défaut du plafond de la semaine passe à 80 %, un réglage existant gardé

> statut : ouvert · origine : J-2026-12-29-G · besoin : B-0556 · lu : backlog@be10455c

Un commit : `PLAFONDS` de `engine/socle/handoff.py`, les deux modèles de la politique, le skill `socle-handoff` dans les deux langues et sa copie d'ici, le guide, la
référence, `FORMAT.md`, l'architecture, la note de version.

Neuf tests affirment 75 %, relevés le 29 décembre par un essai dans un clone jetable, et un dixième perd son cas limite ; leurs valeurs ne changent qu'avec
l'accord de Théo, demandé dans la conversation (J-2026-12-29-G).

## Fait quand

- [ ] un test : sans réglage, une semaine à 75 % et un lot de 5 points partent tout de suite, 76 % attend la remise à zéro
- [ ] un test : une politique qui dit 75 garde 75
