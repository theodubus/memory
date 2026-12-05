<!-- socle: couche=backlog zone=publique -->
# B-0413 — Le dossier de revue dit changé, et cite en texte, un fichier binaire sujet d'une décision de séance que le lot ne touche pas

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 1 de turtle_survival, vu à deux revues de suite (J-2026-12-05-A).
`socle review` lisait le sujet d'une décision de séance dans l'arbre par
`read_text`, qui traduit les fins de ligne `
`, et sa version d'avant le
lot par `git show`, qui ne les traduit pas : un GIF identique à l'octet
se disait changé, cité en texte, sa taille comptée en caractères de
remplacement (575 133 octets annoncés pour 316 207). Vérifié dans
`contenus_approuves` (`engine/socle/review.py`).

## Satisfait quand

- [x] Un sujet identique à l'octet ne se dit pas changé par le lot
- [x] Un sujet binaire ne se cite pas en texte : le dossier donne son chemin et sa taille réelle
