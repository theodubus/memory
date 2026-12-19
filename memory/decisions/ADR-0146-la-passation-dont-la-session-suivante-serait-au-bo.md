<!-- socle: couche=decisions zone=publique -->
# ADR-0146 — La passation dont la session suivante serait au bout de la lignée de la plateforme ne la programme pas : le prompt à copier la remplace

> statut : acceptée · date : 2026-12-19 · source : B-0467@5ffaa743, T-0315@2fd86010 · lu : decisions@80a11eed

## Contexte

Chaque session que crée `create_session` est un cran de plus dans la
lignée de la plateforme, que `get_session` donne (`lineage` : `depth`,
`limit`). Au bout, la plateforme refuse `create_session`,
`create_trigger` et `send_later` : chez chess, la session à 8 sur 8 ne
pouvait ni reprendre seule après une limite d'usage ni passer la main,
et rien ne l'avait dit plus tôt (B-0467@5ffaa743, constat 21 de chess).
La borne de la chaîne ne protège pas : un message de l'humain la remet
à 0, pas la lignée. Le moteur ne lit pas la lignée : seul l'outil de
l'agent la donne.

Chess propose deux voies : prévenir l'humain une session à l'avance que
la suivante n'aura aucun réveil, puis la programmer ; ou ne pas la
programmer.

## Décision

Ne pas la programmer. La troisième borne du skill `socle-handoff`, le
refus de la plateforme, s'étend à la session qu'elle créerait au bout de
sa lignée (`depth` + 1 = `limit`) : rien ne se programme, le récap dit
de demander la reprise, et la session neuve que l'humain ouvre repart à
0. La session au bout de la lignée travaillerait sans filet : une limite
d'usage la couperait sans retour, et sa fin reviendrait de toute façon à
l'humain ; le prompt à copier lui demande le même geste une session plus
tôt, sans ce risque.

## Conséquences

Une chaîne de passations s'arrête une session avant le bout de la
lignée, en le disant. Le moteur ne change pas. Se défait en retirant la
borne du gabarit du skill, en français et en anglais.
