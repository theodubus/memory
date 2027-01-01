<!-- socle: couche=backlog zone=publique -->
# L-0144 — Lot JA-0006 — les tests paramétrés gardés comme les autres, et la 0.8.0 qui le dit

> statut : fait · origine : J-2027-01-01-F · après : T-0443, T-0444, T-0445 · lu : backlog@67bdf743 · utilisation-début : 26 % @ 2027-01-01T17:30:00Z, 86 % @ 2027-01-03T20:00:00Z · ref : ce commit · utilisation-fin : 19 % @ 2027-01-01T22:30:00Z, 92 % @ 2027-01-03T20:00:00Z

Les deux suggestions de code de la revue de cap 31 (D-0400@73f3cd2f). T-0443 et T-0444 touchent la même lecture des tests, celle de `tests.attendus`, et ses adaptateurs ; T-0445 écrit la règle que la
version de ce lot applique la première, la 0.8.0. Un garde-fou change : sa revue est adversariale (`socle-review`).

## Revues

### Passe 1 — 2027-01-01

Commits : 763e9529, 658b27de, relus en correctifs avant leur intégration

- Bloquant : du JSX pris pour une expression régulière, un test simple mal lu
- Bloquant : un test renommé ou déplacé avec son annotation refusé comme supprimé
- Bloquant : un test paramétré supprimé qui passe, sa table en constante et un autre de même corps
- Bloquant : un type TypeScript sur plusieurs lignes qui cache le test
- Bloquant : une assertion écrite dans la table qui ne compte pas
- Ouvre : rien

### Passe 2 — 2027-01-01

Commits : 658b27de..911b8841

- Bloquant : un test paramétré renommé refusé comme supprimé quand prettier met son nom à la ligne
- Bloquant : une constante de table qui nomme une aide, ou typée par une flèche, qui n'affirme rien
- Ouvre : rien
