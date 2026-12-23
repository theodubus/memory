<!-- socle: couche=backlog zone=publique -->
# T-0363 — socle ci ne joue l'auto-test que si le moteur a changé, ou sur la branche par défaut

> statut : fait · origine : J-2026-12-22-AS · besoin : B-0508 · lu : backlog@d61984f4 · ref : ce commit

Les points 1 à 3 de la spécification de B-0508. Le choix est dans `cmd_ci`
(`engine/socle/cli.py`), où `--no-selftest` existe déjà ; la branche par défaut se
lit dans l'environnement de GitHub, comme le fait `engine/socle/private.py`. Le
workflow dit aujourd'hui en tête que la CI joue toujours l'auto-test : son
gabarit, le guide et l'architecture changent avec lui.

## Fait quand

- [x] Un test : un projet dont le moteur n'a pas changé depuis la base ne joue pas l'auto-test, et la sortie le dit
- [x] Un test : le moteur, le verrou ou le workflow changé, la branche par défaut, une étiquette, aucune base ou le mode amont le jouent
