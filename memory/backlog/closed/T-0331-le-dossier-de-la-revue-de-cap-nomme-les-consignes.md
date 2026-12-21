<!-- socle: couche=backlog zone=publique -->
# T-0331 — Le dossier de la revue de cap nomme les consignes en vigueur parmi les sources du but

> statut : fait · origine : J-2026-12-21-X · besoin : B-0481 · lu : backlog@c7cb5ce7 · ref : J-2026-12-21-Y

Un commit. `sources_du_but` (`engine/socle/direction.py`) ajoute, quand
le projet a des consignes en vigueur, le fichier des consignes : la parole
de l'humain mot pour mot, où il dit souvent le but. Un test, la note de
version en français et en anglais, le message traduit.

## Fait quand

- [x] Un test pose une consigne en vigueur et trouve le fichier des consignes parmi les sources du but ; sans consigne en vigueur, il n'y est pas
