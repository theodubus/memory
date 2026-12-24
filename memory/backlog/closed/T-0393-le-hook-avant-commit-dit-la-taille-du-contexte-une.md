<!-- socle: couche=backlog zone=publique -->
# T-0393 — Le hook avant commit dit la taille du contexte une fois le seuil passé, et socle-batch confie à un sous-agent une tâche qui regarde beaucoup d'images

> statut : fait · origine : J-2026-12-24-D · besoin : B-0526 · lu : backlog@ffac9497 · ref : ce commit

La spécification de B-0526, dans le hook avant commit et le skill `socle-batch`, en français et en anglais.

## Fait quand

- [x] Un test : au-delà du seuil, un commit d'agent réussit et dit la taille du contexte ; en deçà, ou sans transcription, il ne dit rien
- [x] Mesuré ici : le temps que la lecture ajoute à un commit, sur la transcription d'une session longue
