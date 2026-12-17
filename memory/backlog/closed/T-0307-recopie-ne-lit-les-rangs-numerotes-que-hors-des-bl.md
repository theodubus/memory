<!-- socle: couche=backlog zone=publique -->
# T-0307 — recopie ne lit les rangs numérotés que hors des blocs de code

> statut : fait · origine : J-2026-12-16-E · besoin : B-0458 · lu : backlog@61369264 · ref : ce commit

Un commit. `roadmap.recopie` ne lit les lignes de rang numérotées que
hors des blocs de code (`memoire.lignes_hors_code`) ; une note de
version.

## Fait quand

- [x] Un test voit `recopie` laisser passer trois étapes nommées sur des rangs numérotés dans un bloc de code, et les refuser hors du bloc
