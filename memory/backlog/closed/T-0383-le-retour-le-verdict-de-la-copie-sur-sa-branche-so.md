<!-- socle: couche=backlog zone=publique -->
# T-0383 — Le retour : le verdict de la copie sur sa branche, `socle public-copy result`, l'état et le hook avant push qui s'en servent

> statut : fait · origine : J-2026-12-23-AO · besoin : B-0518 · lu : backlog@55b05945 · ref : ce commit

`socle public-copy result` rend le verdict des deux moitiés, et la fin du journal d'un échec. L'état et le
hook avant push s'en servent.

## Fait quand

- [x] Verte seulement si les deux moitiés le sont ; rouge avec la fin du journal ; en cours ; pas partie, avec la date du retour des minutes
- [x] `--wait` attend la fin, sous une borne
- [x] La ligne CI de l'état dit les deux moitiés
- [x] Le hook avant push d'un projet à copie dit d'attendre par cette commande ; les autres projets n'en voient rien
