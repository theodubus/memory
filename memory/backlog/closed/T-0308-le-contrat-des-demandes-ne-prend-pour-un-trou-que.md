<!-- socle: couche=backlog zone=publique -->
# T-0308 — Le contrat des demandes ne prend pour un trou que le texte entre chevrons du squelette, ni un identifiant d'exemple pour un identifiant à décrire

> statut : fait · origine : J-2026-12-16-E · besoin : B-0459 · lu : backlog@61369264 · ref : ce commit

Un commit. Dans `engine/socle/requests.py`, le contrat ne prend pour
un trou que le texte entre chevrons que porte le squelette de la demande
(celui de `socle new request`, et celui des questions), et ne prend pas
un identifiant d'exemple (`L-NNNN`) pour un identifiant à décrire ; une
note de version.

## Fait quand

- [x] Un test voit le contrat accepter « <le lot en cours> » et `L-NNNN` dans une demande remplie, et refuser une section qui garde un trou de son squelette
