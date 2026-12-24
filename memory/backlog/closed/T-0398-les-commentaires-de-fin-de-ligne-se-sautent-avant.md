<!-- socle: couche=backlog zone=publique -->
# T-0398 — Les commentaires de fin de ligne se sautent avant de chercher les chaînes et les commentaires de bloc

> statut : fait · origine : J-2026-12-24-S · besoin : B-0530 · lu : backlog@83221dcb · ref : ce commit

La première passe de `sans_commentaires` saute les commentaires de fin de ligne en entier, comme les chaînes ; la seconde les
retire, comme avant. Pour tous les adaptateurs, sans rien changer à leurs réglages.

## Fait quand

- [x] L'exemple d'Alarme, rejoué par `tests.code-teste` sur un projet, ne refuse plus rien ; il refusait avant
- [x] En Python, en JavaScript et en Rust, une apostrophe, un guillemet ou une ouverture de bloc dans un commentaire de fin de ligne ne cache plus de code
- [x] Une fonction que seul un commentaire cite reste refusée
