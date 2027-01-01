<!-- socle: couche=backlog zone=publique -->
# L-0142 — Lot JA-0006 — quatre défauts vus dans 3D-chess et Alarme : le correctif retiré, la session d'avant laissée ouverte, la copie publique redite, le test pris pour une branche

> statut : fait · origine : J-2027-01-01-A · après : T-0438, T-0439, T-0440, T-0441 · lu : backlog@118634db · utilisation-début : 3 % @ 2027-01-01T17:30:00Z, 83 % @ 2027-01-03T20:00:00Z · ref : ce commit · utilisation-fin : 10 % @ 2027-01-01T17:30:00Z, 84 % @ 2027-01-03T20:00:00Z

Quatre défauts vus par deux projets équipés, sans fichier commun : ce qui les réunit est la version qui les corrige. La description de la pull request dit `Closes #251`, `Closes #252` et
`Closes #253`. T-0440 et T-0441 touchent les hooks : leur preuve d'usage est dans B-0565 et B-0529 (ADR-0098@3081a5ed).

## Revues

### Passe 1 — 2027-01-01

Commits : 56a21bc7..ae2e58c1
- Bloquant : « ma branche supprime `test_x` » refusait toujours le récap ; un verbe entre « branche » et le nom valait un adjectif.
- Ouvre : rien
