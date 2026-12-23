<!-- socle: couche=decisions zone=publique -->
# ADR-0170 — Le hook avant push refuse un push public tant que le commit privé que désigne son verrou n'est pas sur le dépôt privé distant

> statut : remplacée · date : 2026-12-23 · source : B-0513@b97ad735, T-0368@be6f919d, ADR-0013@79585ee1, D-0356@35c1faea · lu : decisions@363e641f · remplacée-par : ADR-0178

## Contexte

Le verrou commité désigne un commit du dépôt privé (ADR-0013@79585ee1). Rien
n'exigeait que ce commit soit poussé : le push public passait, la CI échouait à le
récupérer, et le conteneur recyclé d'une session cloud emportait la mémoire
(B-0513@b97ad735).

## Décision

1. **Le hook avant push refuse** tant que le commit que désigne le verrou, à la tête
   de chaque branche envoyée, n'est sur aucun dépôt distant du dépôt privé, autant que
   son clone le sache ; ce qu'il ne sait pas, il le relit d'abord (`git fetch`, trente
   secondes au plus par distant, sans invite).
2. **Le refus donne la commande** : ce commit poussé sur une branche du nom de celle
   du dépôt public. Aucune règle ne l'interdit à l'agent, et elle ne touche pas la
   branche principale du dépôt privé, dont le sort attend la réponse de Théo
   (B-0513@b97ad735). Cette branche principale peut donc rester à l'installation : elle
   ne dit jamais où en est la mémoire.
3. **Un commit introuvable** des deux côtés n'enferme pas l'agent (D-0356@35c1faea) :
   `private extract` met la mémoire privée au dernier verrou de l'histoire publique
   que son dépôt a, `private lock` y remet le verrou, et l'humain l'apprend. Un dépôt
   privé qui ne répond pas n'a rien perdu : les deux commandes attendent qu'il réponde.
4. **Le verrou ne recule pas** : `private lock` refuse quand la mémoire présente est
   d'avant le dernier verrou connu. Elle suit alors le verrou, jamais l'inverse.
5. **Ce qui ne se vérifie pas ne se refuse pas** : dépôt privé non cloné, ou sans
   dépôt distant. Le hook le dit et laisse partir : un contributeur sans accès au
   privé pousse encore.

Modèle de menace : il arrête un oubli, jamais un agent ou un humain qui réécrirait
ou supprimerait la branche privée après coup.

## Conséquences

Le push public attend le privé, une commande de plus par lot. Les branches du dépôt
privé suivent celles du public, et s'y accumulent : rien ne les élague encore. Se
défait en retirant `verrou_non_pousse` du hook, et `en_retard_sur_le_verrou` de `private lock`.
