<!-- socle: couche=backlog zone=publique -->
# T-0412 — Ce dépôt marque chaque défaut reçu, et l'état d'un projet le lit : reçu, il ne se redemande plus

> statut : fait · origine : J-2026-12-26-A · besoin : B-0542 · lu : backlog@c6045062 · ref : ce commit

Un commit : le workflow de l'atelier qui pose les marques, la lecture dans `engine/socle/defects.py`, l'état et `socle defects` qui
s'en servent, leurs tests, `FORMAT.md`, une note de version dans les deux langues, ADR-0197.

## Fait quand

- [x] L'étape du workflow, jouée telle quelle contre un dépôt nu, marque chaque défaut d'une issue, une fois, et rien d'une pull request
- [x] Un défaut marqué sort de ce qui revient à l'humain et du lien ; l'état et `socle defects` donnent à l'agent la commande qui le clôt
- [x] Sans réponse, sans origine en ligne, sous un nom privé, ou coupé entre deux liens, il est redemandé comme avant
