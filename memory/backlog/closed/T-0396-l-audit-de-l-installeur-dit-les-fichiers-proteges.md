<!-- socle: couche=backlog zone=publique -->
# T-0396 — L'audit de l'installeur dit les fichiers protégés de la mise à jour en une ligne ; le skill dit où écrire la demande

> statut : fait · origine : J-2026-12-24-J · besoin : B-0528 · lu : backlog@b0141062 · ref : ce commit

Dans `cmd_check` (`engine/socle/cli.py`), `--short` regroupe comme la fin de tour ; dans le skill `socle-update`, l'étape de la
demande dit de l'écrire par l'outil d'édition, au chemin que la commande imprime.

## Fait quand

- [x] Un test : après une mise à jour, l'audit de l'installeur dit les fichiers protégés en une ligne, avec leur nombre et la
      commande qui les liste ; sans `--short`, `socle check` les liste toujours un par un
- [x] Le skill `socle-update`, dans les deux langues, dit par quoi écrire la demande
