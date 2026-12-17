<!-- socle: couche=backlog zone=publique -->
# T-0309 — socle handoff write --scheduled prend une heure de départ que l'humain demande, que la passation, la garde et le nom de la session suivante portent

> statut : fait · origine : J-2026-12-16-E · besoin : B-0460 · lu : backlog@61369264 · ref : ce commit

Un commit. `socle handoff write --scheduled` prend `--start <heure>`
(ISO en UTC, ou secondes depuis 1970), que la passation écrit comme son
départ sans le calculer, et que la garde imprime avec le nom de la
session ; une heure passée est refusée. Le skill `socle-handoff` le dit,
dans les deux langues ; l'aide ; une note de version.

## Fait quand

- [x] Un test écrit une passation programmée avec `--start`, voit la garde imprimer cette heure et le nom de la session à cette heure, et refuser une heure passée
