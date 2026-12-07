<!-- socle: couche=backlog zone=publique -->
# T-0244 — socle new journal garde 8 000 octets de marge pour l'entrée remplie, au lieu de 2 000

> statut : fait · origine : J-2026-11-29-AF · besoin : B-0401 · lu : backlog@4c9c2114 · ref : ce commit

La marge que `socle new journal` réserve à l'entrée remplie passe de
2 000 à 8 000 octets, le budget d'une entrée du backlog : un fichier du
journal passe au suivant à un dixième de son budget de la fin, au lieu
de refuser l'entrée une fois remplie. Avec sa note de version, française
et anglaise.

## Fait quand

- [x] un test place une entrée dans un fichier à moins de 8 000 octets de son budget et la voit ouvrir le fichier suivant, et la voit rester dans le courant au-delà
