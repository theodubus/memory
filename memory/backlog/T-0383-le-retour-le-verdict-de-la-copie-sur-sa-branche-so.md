<!-- socle: couche=backlog zone=publique -->
# T-0383 — Le retour : le verdict de la copie sur sa branche, `socle public-copy result`, l'état et le skill socle-batch qui s'en servent

> statut : ouvert · origine : J-2026-12-23-AO · besoin : B-0518 · lu : backlog@55b05945

`socle public-copy result` rend le verdict des deux moitiés, et la fin du journal d'un échec. L'état et le
skill `socle-batch` s'en servent.

## Fait quand

- [ ] Verte seulement si les deux moitiés le sont ; rouge avec la fin du journal ; en cours ; pas partie, avec la date du retour des minutes
- [ ] `--wait` attend la fin, sous une borne
- [ ] La ligne CI de l'état dit les deux moitiés
- [ ] `socle-batch` dit d'attendre par cette commande dans un projet à copie
