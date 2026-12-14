<!-- socle: couche=backlog zone=publique -->
# T-0282 — Une branche refusée ne revient qu'une fois à l'humain, et sa raison perd la ligne de négociation de git

> statut : fait · origine : J-2026-12-14-A · besoin : B-0436 · lu : backlog@929a2f7e · ref : ce commit

La voie choisie : la section du socle d'`AGENTS.md` exempte de son besoin `pour : humain` ce que l'état calcule lui-même (une branche à supprimer), qui n'a alors qu'une ligne ; plus simple que d'apparier un besoin et une branche, et l'agent n'écrit plus un besoin inutile. `raison_du_refus` (`engine/socle/branches.py`) écarte la ligne de négociation de git (`--negotiate-only`). La copie de la section dans ce dépôt se remet par l'installeur en mode amont.

## Fait quand

- [x] La section du socle dit que ce que l'état calcule lui-même ne s'écrit pas en besoin `pour : humain`
- [x] Un test donne à `raison_du_refus` une sortie avec la ligne de négociation : la raison ne la porte plus, et garde la ligne du refus
