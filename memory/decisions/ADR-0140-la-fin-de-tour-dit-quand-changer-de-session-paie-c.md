<!-- socle: couche=decisions zone=publique -->
# ADR-0140 — La fin de tour dit quand changer de session paie, ce qu'une session neuve relirait déduit du contexte

> statut : acceptée · date : 2026-12-15 · source : B-0439@88460050, T-0294@4e512a67, J-2026-12-15-C@6c37ab00, L-0080@654848db · lu : decisions@af8746cf

## Contexte

B-0439 : un tour qui reprend un lot ouvert sur un message de l'humain
ne se demande pas si changer de session paie, et rien ne dit la taille
du contexte. T-0294 prévoyait que la fin de tour le dise quand
(C − B) × 40 passe 5 millions de jetons : C, le contexte du dernier
appel de la conversation, B celui du premier, 40 appels un tour de
travail au défaut de `socle-batch`, 5 millions ce que coûtent la
passation et la reprise. Le 15 décembre (J-2026-12-15-C), ce critère
faisait proposer à Théo de changer de session au milieu de L-0080, à
252 000 jetons pour 85 542 au premier appel ; Théo l'a contesté. Le
critère oublie ce que la session neuve relirait pour reprendre le même
travail : les skills, la passation, la tâche et ses fichiers. Mesuré
dans la même session, son démarrage avait lu quelque 70 000 jetons
avant d'écrire du code (155 619 au 40e appel).

## Décision

Le critère déduit R, ce qu'une session neuve relirait pour reprendre :
changer de session paie quand (C − B − R) × 40 passe 5 millions de
jetons, R estimé à 60 000 jetons sur cette mesure ; le seuil tombe
ainsi à C − B au-delà de 185 000 jetons. Le moteur le calcule
(`consumption.changer_de_session_paie`), dans la transcription que la
fin de tour reçoit. Au-delà, la fin de tour le dit à l'humain à chaque
tour, en une ligne qui donne C et B, et une fois par session à l'agent,
par un refus qui donne la règle : s'il reste du travail à mener sans
l'humain, ranger et passer la main ; sinon, le dire sous « Ensuite ».
Ce refus ne fait pas redire le récap. `socle-batch` dit le critère au
début d'un tour qui reprend un lot ouvert sur un message de l'humain,
R déduit ; à la fin d'un lot, la formule ne change pas : le lot suivant
lit d'autres fichiers, que l'une et l'autre session liraient.

## Conséquences

Une seule mesure fonde R : une autre, plus longue ou plus courte,
change la constante, non le calcul. Sans transcription lisible, la fin
de tour ne dit rien. Défaire : retirer l'appel de `stop` et la phrase
de `socle-batch`.
