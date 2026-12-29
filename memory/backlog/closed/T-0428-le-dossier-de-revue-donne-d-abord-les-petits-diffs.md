<!-- socle: couche=backlog zone=publique -->
# T-0428 — Le dossier de revue donne d'abord les petits diffs, et nomme les fichiers qui n'y tiennent pas

> statut : fait · origine : J-2026-12-29-A · besoin : B-0555 · lu : backlog@be10455c · ref : ce commit

La spécification de B-0555, en un commit : `engine/socle/review.py`, ses messages dans les deux langues, la référence si elle dit la coupe, la note de version.

`test_un_gros_diff_se_tronque_et_le_dit` (`tests/test_revue.py`) coupe un diff d'un seul fichier : le point 4 le garde tel quel.

## Fait quand

- [x] un test : un lot avec un verrou plus gros que le plafond montre les autres fichiers en entier, et nomme le verrou avec sa taille
- [x] un test : un lot qui tient sous le plafond donne le même dossier qu'avant, à l'ordre des fichiers près
