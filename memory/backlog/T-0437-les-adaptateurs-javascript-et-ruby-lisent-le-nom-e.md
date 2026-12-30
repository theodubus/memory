<!-- socle: couche=backlog zone=publique -->
# T-0437 — Les adaptateurs JavaScript et Ruby lisent le nom et la raison d'un test jusqu'au guillemet qui les ferme

> statut : ouvert · origine : J-2026-12-30-A · besoin : B-0562 · lu : backlog@118634db

`engine/socle/adapters/javascript.toml` et `engine/socle/adapters/ruby.toml` : le nom, et en JavaScript la raison, vont jusqu'au guillemet qui ouvre la chaîne, un guillemet échappé compris.

## Fait quand

- [ ] les noms de l'issue 249 se lisent entiers, sous les trois guillemets de JavaScript et les deux de Ruby
- [ ] sur le projet de l'issue, ajouter le second test n'avertit de rien
- [ ] une raison écrite après une apostrophe se lit ; un `test.skip` sans raison se refuse toujours
