<!-- socle: couche=backlog zone=publique -->
# T-0303 — socle session-title nomme une session hors lot, et socle-update le fait faire

> statut : fait · origine : J-2026-12-16-B · besoin : B-0454 · lu : backlog@f9be8081 · ref : ce commit

Un commit. `socle session-title` prend une valeur de `--batch` qui nomme une session sans lot ; le skill `socle-update` fait nommer la session de la mise à jour ainsi, dans les deux langues. La copie protégée de ce dépôt suit ; une note de version.

## Fait quand

- [x] Un test calcule, par `socle session-title` hors lot, un nom sans lot quand un lot est en cours, et lit dans `socle-update`, en français et en anglais, la commande qui nomme la session sans lot
