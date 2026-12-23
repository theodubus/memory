<!-- socle: couche=backlog zone=publique -->
# T-0366 — Une validation privée à une révision se lit au commit que le verrou désigne

> statut : fait · origine : J-2026-12-22-BB · besoin : B-0512 · lu : backlog@b22cc2e4 · ref : ce commit

Le point 1 de la spécification de B-0512 pour les demandes, d'abord : c'est le trou.
`toutes` (`engine/socle/requests.py`) ne liste que les fichiers publics dès qu'elle
reçoit une révision ; `validations_ajoutees` et `validations` en dépendent, et le
hook avant push avec elles.

## Fait quand

- [x] Un test : une validation privée déjà à la base ne compte plus parmi celles que la plage ajoute
- [x] Un test : le hook avant push accepte un fichier protégé que l'humain a validé en privé dans la plage
- [x] Un défaut injecté à l'auto-test : un garde-fou assoupli sous une vieille validation privée est refusé, son témoin sain passe
