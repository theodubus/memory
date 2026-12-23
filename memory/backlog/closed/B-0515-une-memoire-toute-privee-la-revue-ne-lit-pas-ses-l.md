<!-- socle: couche=backlog zone=publique -->
# B-0515 — Une mémoire toute privée : la revue ne lit pas ses lots, deux sessions y prennent les mêmes numéros, des fichiers publics vides restent exigés

> statut : fait · origine : J-2026-12-22-BB · ref : D-0355, ce commit · lu : backlog@b22cc2e4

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

Pour Alarme, Théo crée la clé sur son ordinateur. Le jeton, qui l'en passerait, est B-0517.

## Spécification

Écrite le 23 décembre, sur une journée de travail jouée dans un projet tout privé
(J-2026-12-23-N). « Tout privé » : la politique nomme les six couches.

1. **La revue.** Un lot privé, en cours ou nommé par `--batch`, se relit : son dossier
   donne ses entrées, et celles que le lot écrit ou cite, privées comprises, et dit au
   relecteur que rien n'en sort. Le dossier d'un lot public reste sans rien de privé. Le
   verrou ne compte pas comme un changement du lot. La revue de cap trouve le commit
   public d'une revue consignée en privé, et compare la mémoire entière.
2. **Les numéros.** Un numéro pris sur une branche distante du dépôt privé est pris.
   Un même numéro privé, pris de deux côtés depuis la divergence, est refusé avant la
   fusion comme un public, et `socle renumber` le répare. La branche privée porte le nom
   de la publique ; quand celle-ci reçoit la branche par défaut, la privée reçoit le
   commit de son verrou, puis le verrou avance.
3. **Rien en public.** Tout privé, `canonical.md` et `active.md` sont dus dans la zone
   privée, et plus en public ; ce que la conversion y laisse n'est pas à remplir, et
   l'installeur n'y repose rien. La fin de tour, qui veut que la mémoire change avec le code, voit celle du dépôt
   privé : sans cela, elle refuse chaque tour qui change du code.
4. **La mise en place.** `socle private setup --repo <adresse>`, permise à l'agent, clone
   le dépôt privé, y pose son premier commit et le pousse, écrit le verrou, et dit à
   l'humain les gestes de la clé, qu'elle ne crée pas. L'installeur écrit le mode et les
   couches (`--private-layers`), un changement protégé, que la demande de la mise en place
   couvre. `socle private install`, qui crée la clé, reste à l'humain.

## Modèle de menace

Le contrôle des numéros arrête deux sessions honnêtes qui ne se voient pas ; celui de la
fin de tour, un agent qui oublie d'écrire la mémoire. Là où la mémoire privée ne se lit
pas, ils le disent et ne refusent rien. La mise en place laisse à l'humain ce qui donne
accès : la politique, par sa réponse, et la clé. Un agent qui chercherait à les
contourner est hors du modèle (ADR-0098@3081a5ed).

## Satisfait quand

- [x] Un lot privé se relit avec ses critères
- [x] Deux sessions ne prennent plus le même numéro privé
- [x] Un projet dont toute la mémoire est privée passe ses contrôles sans fichier public à remplir
- [x] L'agent met en place la mémoire privée d'un projet, et n'en laisse à l'humain que la clé d'accès, sans qu'elle passe par la conversation (D-0360)
