<!-- socle: couche=backlog zone=publique -->
# B-0528 — À la mise à jour, l'installeur noie ses étapes sous une ligne par fichier protégé

> statut : fait · origine : J-2026-12-24-J · lu : backlog@b0141062 · ref : ce commit

Vu chez chess à sa mise à jour du 24 décembre (`docs/fabrication/chess/mise-a-jour-2026-12-24.md`). Mesuré ici sur une mise à
jour rejouée, de la 0.3.0 à la tête : l'audit de l'installeur pèse 16 377 des 25 469 octets de sa sortie, une longue ligne
par fichier protégé, 69. Avec quelques notes imprimées en entier, la sortie passe les 30 000 caractères au-delà desquels
Claude Code n'en montre plus que le début : les étapes « Et maintenant », à la fin, n'y sont plus. Le rapport sait déjà les
dire en une ligne, à la fin d'un tour (ADR-0077@1b7b9292) ; `socle check --short`, que lance l'installeur, ne le fait pas.

Au même moment, chez chess et chez turtle_survival, le hook a refusé l'écriture de la demande vers un chemin retrouvé par
`ls`. Le refus est voulu ; une phrase du skill l'évite, la commande qui crée la demande imprimant son chemin.

Fermé sous D-0391 : chess et turtle_survival sont passés par une version où l'audit de l'installeur raccourci, la 0.5.0, puis en 0.6.0, et aucune de leurs issues
ne redit cette gêne (J-2026-12-28-C).

## Satisfait quand

- [x] Une mise à jour montre à l'agent ses étapes sans une ligne par fichier protégé, et sa demande s'écrit sans refus du hook
