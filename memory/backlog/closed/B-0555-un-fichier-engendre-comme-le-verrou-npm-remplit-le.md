<!-- socle: couche=backlog zone=publique -->
# B-0555 — Un fichier engendré, comme le verrou npm, remplit le dossier de revue, et le code du lot n'y paraît pas

> statut : fait · origine : J-2026-12-29-A · lu : backlog@be10455c · ref : ce commit

Vu chez 3D-chess en 0.7.0 (issue 242, 3D-chess-B-0009), au premier lot d'un projet npm. Le dossier de revue montre le diff dans l'ordre des noms de fichiers et
le coupe à 60 000 octets (`PLAFOND_DIFF`, `engine/socle/review.py`). Rejoué ici : un verrou npm de 5 151 lignes prend toute la place ; `package.json` et `src/`
n'y sont pas, et la commande que donne le dossier les rend derrière le même verrou.

Un relecteur sans contexte qui s'en tient au dossier relit alors un lot sans son code. Tout gros fichier engendré fait de même, dans tous les langages.

## Spécification

1. Le diff se remplit fichier par fichier, du plus petit au plus gros ; un fichier est montré en entier ou pas du tout.
2. Ceux qui ne tiennent pas sont nommés, avec leur taille et la commande qui les montre un par un.
3. Aucune liste de noms de verrous : le moteur ne connaît pas les langages.
4. Quand un seul fichier dépasse à lui seul le plafond et que rien d'autre n'est à montrer, il est coupé comme aujourd'hui.

## Satisfait quand

- [x] le dossier de revue d'un lot montre son code, même quand un fichier engendré dépasse le plafond
- [x] le relecteur sait quels fichiers il n'a pas vus, et comment les lire
