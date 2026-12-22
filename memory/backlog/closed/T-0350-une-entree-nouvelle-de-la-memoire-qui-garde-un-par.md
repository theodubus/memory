<!-- socle: couche=backlog zone=publique -->
# T-0350 — Une entrée nouvelle de la mémoire qui garde un paragraphe du gabarit de socle new est refusée au commit

> statut : fait · origine : J-2026-12-22-X · besoin : B-0475 · lu : backlog@9b0fbe6d · ref : ce commit

Le contrôle, son défaut injecté et son témoin sain
(`engine/socle/selftest.py`), son ADR, la note de version dans les deux
langues. Les deux entrées vides du journal, déjà dans la base et en ajout
seul, ne doivent pas faire échouer le dépôt.

## Fait quand

- [x] une entrée nouvelle, de chaque type, laissée telle que `socle new` l'écrit, est refusée au commit, dans les deux langues
- [x] une entrée d'avant la base, ou qui cite le gabarit dans une phrase, passe
