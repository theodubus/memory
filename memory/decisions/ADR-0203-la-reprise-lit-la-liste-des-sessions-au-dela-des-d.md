<!-- socle: couche=decisions zone=publique -->
# ADR-0203 — La reprise lit la liste des sessions au-delà des dix premières, jusqu'à une session du projet archivée et créée depuis plus de deux jours (amende ADR-0158 et ADR-0159)

> statut : acceptée · date : 2026-12-28 · source : B-0552@f65b87d3, T-0425@3bcc3b00, T-0297@7eceb0a5, ADR-0158@2da80654, ADR-0159@04d400ba, J-2026-12-28-H@0dbf80bf · lu : decisions@a0a66d34

## Contexte

La reprise archive les sessions finies du projet que sa chaîne n'atteint pas, parmi les dix dernières du compte, tous projets mêlés
(ADR-0158@2da80654) ; une session ouverte sans passation fait de même (ADR-0159@04d400ba). Dix sessions passent en un jour ou deux : le
28 décembre, une session finie le 25 restait dans la liste de Théo, et rien ne l'en aurait plus sortie (B-0552@f65b87d3).

Mesuré le 28 décembre : environ 900 caractères par session listée, et trente sessions en quatre jours. La limite était de cent avant
T-0297@7eceb0a5, qui l'a réduite pour ce que chaque reprise y dépensait.

## Décision

La première page garde ses dix sessions. La suite se lit par pages de vingt, jusqu'à la première session du projet à la fois archivée et créée
depuis plus de deux jours : une reprise est passée là. Quatre pages de plus au plus, pour un compte où aucune session du projet n'a jamais
été archivée ; la reprise dit alors que ce nombre l'a arrêtée. L'étape `renommer` et le rappel le disent, dans les deux langues.

La borne suit le projet, pas le calendrier : après une semaine de pause, la reprise lit une semaine. Les deux jours laissent aux reprises
suivantes le temps de rattraper une session que l'une a manquée.

Écartées :

- faire dire à la session finie, dans la mémoire, qu'elle est à archiver : celle qu'une limite coupe, ou qui n'a rien écrit, ne le dirait pas,
  et plus rien ne se pousse après la passation ;
- lire les sessions dans les commits (`Claude-Session`) : celles qui n'ont rien commité y manquent, et chacune coûterait un `get_session`
  pour savoir si elle est archivée ;
- revenir à cent sessions à chaque reprise.

## Conséquences

Une reprise ordinaire lit une ou deux pages de plus, environ 5 000 à 10 000 jetons ; une reprise après une pause, jusqu'à quatre. Une session du
projet reste hors de portée si une autre du projet, plus récente, est archivée depuis plus de deux jours : une session longue menée à côté, par
exemple. Se défait
en retirant la phrase du gabarit des étapes et du rappel, dans les deux langues.
