<!-- socle: couche=decisions zone=publique -->
# ADR-0169 — À une révision du dépôt public, la mémoire privée est celle du commit que son verrou désigne, et une validation privée couvre ce que couvrirait la même en public

> statut : remplacée · date : 2026-12-23 · source : B-0512@a290a7c8, D-0355@8029a756, ADR-0014@a636bd4d, D-0189@95adb0f5, ADR-0116@7b8efddd · lu : decisions@92df7b32 · remplacée-par : ADR-0178

## Contexte

Le moteur ne lisait la mémoire privée qu'à son état présent ; à une révision,
presque toutes ses lectures ne rendaient que la mémoire publique (B-0512@a290a7c8).
D'où des citations privées rejugées à chaque contrôle, un index privé à
l'empreinte du texte vide, et un trou : une validation privée déjà fusionnée
passait pour ajoutée par la plage, et couvrait de nouveau un assouplissement. Le
hook avant push, qui juge un commit, n'en voyait à l'inverse aucune.

ADR-0014@a636bd4d disait qu'une validation privée en mode compagnon ne couvre
pas un changement protégé du dépôt public. Le code ne l'a jamais appliqué : la
CI les acceptait. Et Alarme met toute sa mémoire en privé, demandes comprises
(D-0355@8029a756) : sans elles, aucune mise à jour du socle n'y passerait.

## Décision

1. **Une seule lecture** : la zone privée d'un commit public est celle du commit
   privé que son verrou désigne, ou ce que le filtre déchiffre
   (`private.zone_a`). La mémoire de la base la porte, comme celle de l'arbre.
2. **Une validation privée vaut une validation publique**, ni plus ni moins :
   ajoutée dans la plage ou sur la branche, elle couvre ; déjà fusionnée, il lui
   faut une tâche ouverte qui la cite, et que ce qu'elle nomme n'ait pas bougé
   (D-0189@95adb0f5). La phrase d'ADR-0014@a636bd4d ne vaut plus. Une réponse
   privée modifiée ou supprimée est refusée, comme une publique.
3. **Une citation privée** se juge contre la zone privée de la base et de chaque
   commit de la plage. L'index que l'on cite compte les entrées privées
   (ADR-0116@7b8efddd). Un fichier public peut aussi citer l'index public seul : une
   session sans accès au privé n'en voit pas d'autre.
4. **Illisible, elle ne prouve rien dans un sens ni dans l'autre** : dépôt privé
   non cloné, commit du verrou absent, clé manquante. Une citation privée n'est
   pas jugée, ce qui se dit ; aucune validation privée ne compte, et le refus dit
   pourquoi. Un verrou présent mais vide est illisible, pas une zone neuve.
5. **En CI, un constat public ne nomme pas une entrée privée** : il dit « (entrée
   privée) » là où il nommerait la validation qui le couvre.

Écarté : lire aussi la zone privée à la tête jugée, quand c'est un commit. Les
hooks git jugeraient alors le privé comme la fin de tour, plus tôt ; aucun besoin
ne le demande, et la fin de tour et la CI le font déjà.

## Conséquences

Une CI sans la clé, celle d'un fork, refuse un changement que seule une
validation privée couvre : elle ne peut pas la lire. Un dépôt privé dont
l'historique est réécrit par un push forcé perd les commits que d'anciens verrous
désignent : c'est à l'humain de le refuser sur GitHub.

Une empreinte d'index citée sous l'ancien moteur, dans un projet à mémoire
privée, sur une branche pas encore fusionnée à la mise à jour, est à relire :
aucun projet n'est dans ce cas.

Se défait en rendant `Contexte.memoire_base` et `requests.toutes` à la seule
mémoire publique.
