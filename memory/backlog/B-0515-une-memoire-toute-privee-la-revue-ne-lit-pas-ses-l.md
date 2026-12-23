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

Ce besoin entre dans la 0.3.3 (J-2026-12-23-H). Depuis ADR-0173, `socle private convert`
laisse `canonical.md` et `active.md` en public avec leur seul titre, sans rien à remplir :
le troisième critère reste à prouver sur un projet neuf tout privé.

**L'agent fait toute la mise en place de la mémoire privée d'un projet, sauf la clé
d'accès**, qui reste à l'humain (D-0360). La commande `socle private install` lui est
encore refusée, et `test_le_hook_la_refuse_a_l_agent` l'affirme : changer ce test demande
une validation qui le nomme, une commande à part pour l'agent non.

Théo demande pourquoi il faut un ordinateur : la clé se crée par `ssh-keygen`. À chercher,
pas vérifié : un jeton de GitHub en lecture seule sur le seul dépôt privé, créé sur le site
et collé dans les secrets du dépôt public, ce qu'un téléphone permet.

## Satisfait quand

- [ ] Un lot privé se relit avec ses critères
- [ ] Deux sessions ne prennent plus le même numéro privé
- [ ] Un projet dont toute la mémoire est privée passe ses contrôles sans fichier public à remplir
- [ ] L'agent met en place la mémoire privée d'un projet, et n'en laisse à l'humain que la clé d'accès, sans qu'elle passe par la conversation (D-0360)
