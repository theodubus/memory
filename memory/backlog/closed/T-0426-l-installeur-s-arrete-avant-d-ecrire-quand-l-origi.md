<!-- socle: couche=backlog zone=publique -->
# T-0426 — L'installeur s'arrête avant d'écrire quand l'origine est vide et que la branche courante n'est pas la future branche par défaut

> statut : fait · origine : J-2026-12-29-A · besoin : B-0553 · lu : backlog@be10455c · ref : ce commit

La spécification de B-0553, en un commit : le refus dans `engine/socle/installer.py`, ses messages dans les deux langues, la page d'accueil, le guide et la
référence, la note de version.

`test_un_depot_sans_commit_prend_sa_premiere_branche` (`tests/test_envois_juges.py`) affirme la règle d'ADR-0190 sur un projet sans origine : il ne change
pas. Une phrase ajoutée à la page d'accueil reste sous la taille que borne `tests/test_documentation.py`.

## Fait quand

- [x] un test : une origine vide et une branche de travail, l'installeur rend 2, dit le geste, et n'a rien écrit
- [x] un test : une origine vide et la branche `main`, l'installation passe et la CI est jugée au push sur `main`
- [x] la page d'accueil et le guide disent les deux cas, le dépôt vide et le dépôt sans code
