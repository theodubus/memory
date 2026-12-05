<!-- socle: couche=backlog zone=publique -->
# T-0253 — prepare-commit-msg ne prend pour commentaires que le bas d'un message édité, jamais les lignes d'un message donné

> statut : fait · origine : J-2026-12-05-A · besoin : B-0414 · lu : backlog@c68c35ac · ref : ce commit

`_ecrire_les_trailers` ne lève que le bloc final des lignes en `#`, et
aucun quand la source vaut `message`.

## Fait quand

- [x] `test_les_lignes_en_diese_d_un_message_donne_restent_du_corps` (`tests/test_hooks.py`) échoue sur le commit parent et passe
