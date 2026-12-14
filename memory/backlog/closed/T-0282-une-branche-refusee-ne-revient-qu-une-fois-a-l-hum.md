<!-- socle: couche=backlog zone=publique -->
# T-0282 — Une branche refusée ne revient qu'une fois à l'humain, et sa raison perd la ligne de négociation de git

> statut : fait · origine : J-2026-12-14-A · besoin : B-0436 · lu : backlog@929a2f7e · ref : ce commit

La voie choisie : la ligne que `prune-branches` imprime pour une branche refusée dit qu'aucun besoin `pour : humain` n'est à écrire, l'état la donnant déjà à l'humain ; plus simple que d'apparier un besoin et une branche, et l'agent le lit au moment du refus. La section du socle d'`AGENTS.md`, d'abord visée, n'a pas la marge de 600 octets que `tests/test_skills.py` exige. `raison_du_refus` (`engine/socle/branches.py`) écarte la ligne de négociation de git (`--negotiate-only`).

## Fait quand

- [x] Un test : la ligne d'une branche refusée dit qu'aucun besoin `pour : humain` n'est à écrire
- [x] Un test donne à `raison_du_refus` une sortie avec la ligne de négociation : la raison ne la porte plus, et garde la ligne du refus
