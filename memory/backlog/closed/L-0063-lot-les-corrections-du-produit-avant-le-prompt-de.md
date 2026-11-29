<!-- socle: couche=backlog zone=publique -->
# L-0063 — Lot — les corrections du produit avant le prompt de chess (B-0397, B-0398, B-0399)

> statut : fait · origine : J-2026-11-29-V · après : L-0062, T-0240, T-0241, T-0242 · lu : backlog@e779f132 · utilisation-début : 1 %, 11 % · ref : ce commit · utilisation-fin : 39 %, 16 %

Le cinquième des lots de JA-0006 que Théo fait mener avant la pause
(D-0247), le premier depuis la revue de cap 14 : les corrections du
produit qu'elle a fait retenir (D-0254, D-0255), puis l'échec au hasard
de la CI vu sur la pull request #126 (B-0399), avant le prompt de la mise
à jour de chess, qui recevra ce qu'elles changent (C-0024@68f54ebf).

- T-0240 (B-0397) : la fin de tour juge ce qui suit la ligne de titre de
  la feuille de route (`engine/socle/roadmap.py`,
  `engine/socle/hooks.py`), son défaut injecté dans
  `engine/socle/selftest.py` ; le gabarit de `socle-batch`.
- T-0241 (B-0398) : le gabarit de `socle-request`.
- T-0242 (B-0399) : les dépôts modèles des tests de l'atelier.

Les deux premières changent ce qu'un projet reçoit : leurs notes de
version, française et anglaise, et les copies protégées des deux skills
remises par l'installeur en mode amont. T-0240 change un contrôle de fin
de tour, un garde-fou : revue adversariale (`socle-review`). La question
d'intention de B-0397, le refus qui n'arrive qu'après l'affichage, est
posée à Théo à l'annonce du lot.

## Revues

### Passe 1 — 2026-11-29

Commits : fb11616b..5742651e

- Ouvre : rien
