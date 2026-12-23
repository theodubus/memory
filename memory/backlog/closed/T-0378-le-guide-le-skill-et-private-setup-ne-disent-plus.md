<!-- socle: couche=backlog zone=publique -->
# T-0378 — Le guide, le skill et private setup ne disent plus d'attacher le dépôt privé à une session cloud

> statut : fait · origine : J-2026-12-23-X · besoin : B-0513 · lu : backlog@c9b887a8 · ref : ce commit

La revue de cap 26 l'a trouvé : le guide, le skill `socle-private-memory` et `private setup`
disent d'attacher le dépôt privé à chaque session cloud, ce qui en éteint les hooks. Ce conseil
se corrige quelle que soit la réponse à D-0366 : ce mode sert sur un ordinateur. Les messages de
l'état et du démarrage, qui disent la même chose, suivent.

## Fait quand

- [x] Le guide, le skill et `private setup`, en français et en anglais, disent que ce mode ne sert pas en session cloud, et pourquoi
- [x] Plus aucun message n'y fait attacher le dépôt privé ; un test le montre
