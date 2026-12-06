<!-- socle: couche=backlog zone=publique -->
# B-0418 — Le skill socle-batch fait nommer le lot d'avant dans l'après d'un lot neuf, que close refuse alors de clore avant lui

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : L-0069

Le retour 3 de chess (J-2026-12-05-A), vu sur L-0012 formé pendant que
L-0011 attendait ses runners. Le skill `socle-batch` dit de mettre dans
l'`après :` d'un lot neuf « le lot d'avant et ses tâches » ;
`memoire.ordre`, contrôle de la clôture, refuse de clore un lot avant un
lot qu'il attend : le lot formé d'avance ne se clôt pas sans réécrire
son `après`.

## Satisfait quand

- [x] Le skill ne fait plus nommer dans l'`après` d'un lot neuf un lot qu'il n'a pas à attendre
