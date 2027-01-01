<!-- socle: couche=backlog zone=publique -->
# T-0445 — Les notes de version et l'ADR disent que le deuxième chiffre monte quand une version répare un contrôle muet

> statut : fait · origine : J-2027-01-01-F · besoin : B-0568 · lu : backlog@67bdf743 · ref : J-2027-01-01-I

L'en-tête de `engine/socle/CHANGES.md` et de sa version anglaise dit quand le deuxième chiffre monte : y ajouter les deux cas de B-0568. Une ADR complète ADR-0164@11f56b39. Rien dans `delegate-lot`, à 9 998
octets sur 10 000 : il renvoie déjà à la règle. Puis la version du lot sort en 0.8.0, T-0443 et T-0444 réparant un contrôle muet.

## Fait quand

- [x] l'en-tête des notes dit les deux cas, dans les deux langues, et l'ADR la raison
- [x] la version du lot est la 0.8.0, et l'état d'un projet en 0.7.5 la dit à l'humain
