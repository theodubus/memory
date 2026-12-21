<!-- socle: couche=backlog zone=publique -->
# B-0489 — Le démarrage coupe les consignes les plus récentes de l'humain avant les titres des faits : l'agent commence sans les règles qu'il vient de recevoir

> statut : fait · origine : J-2026-12-21-AT · ref : D-0342@86d72d96, J-2026-12-21-AR@8406daef, ce commit · lu : backlog@ad9d223d

Retenu par Théo le 21 décembre (D-0342@86d72d96). Les consignes ont un quart
de la sortie du démarrage, et la coupe retire depuis la fin : les plus
récentes d'abord. Dans l'atelier, 39 consignes demandent 3 960 octets pour
une part de 2 375 ; 2 à 15 en manquent selon la place que laisse l'état,
quand une vingtaine de titres de faits s'affichent. Le 21 décembre,
l'agent n'a lu les deux coupées qu'après la remarque d'un relecteur.

## Satisfait quand

- [x] Au démarrage, aucune consigne en vigueur ne manque tant qu'un titre de fait ou de décision s'affiche
