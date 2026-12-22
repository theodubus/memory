<!-- socle: couche=backlog zone=publique -->
# B-0515 — Une mémoire toute privée : la revue ne lit pas ses lots, deux sessions y prennent les mêmes numéros, des fichiers publics vides restent exigés

> statut : ouvert · origine : J-2026-12-22-BB · ref : D-0355 · lu : backlog@b22cc2e4

Points 6, 7, 10 et 12 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`.
Le premier est rejoué pour la revue (J-2026-12-22-BB), les autres viennent de la
répétition d'Alarme :

- `socle review` ne trouve pas un lot privé, et son dossier ne porte pas les tâches
  privées : la revue n'a pas de critères ; `socle direction` y a planté ;
- deux sessions prennent les mêmes numéros privés, les branches du dépôt privé
  n'étant pas lues, et aucune règle ne dit quelle branche privée suit quelle branche
  publique ;
- la mise en place demande à l'humain un ordinateur, alors que seule la clé de
  déploiement lui revient ;
- `memory/canonical.md` et `memory/active.md` restent exigés en public quand toute la
  mémoire est privée, et leur gabarit fait échouer `docs.copie`.

Aucun n'arrête Alarme : ils suivent B-0512, B-0513 et B-0514.

## Satisfait quand

- [ ] Un lot privé se relit avec ses critères
- [ ] Deux sessions ne prennent plus le même numéro privé
- [ ] Un projet dont toute la mémoire est privée passe ses contrôles sans fichier public à remplir
