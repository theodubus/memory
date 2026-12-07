<!-- socle: couche=backlog zone=publique -->
# B-0421 — La fin de tour prend pour une recopie de la feuille de route un message qui discute l'ordre de plusieurs jalons

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 7 de chess (J-2026-12-05-A), vu deux fois de suite le
3 décembre. Sans la ligne de titre de la feuille de route, `recopie`
(`engine/socle/roadmap.py`) refuse un dernier message qui cite au moins
trois jalons ouverts : une réponse qui recommandait un ordre de jalons à
faire valider a été refusée comme « la feuille de route sous une autre
forme que sa sortie », et l'agent a dû coller la sortie dans un message
à part, sans rien apporter à la question. Un refus à tort qui revient,
contre le critère 3 de JA-0006.

## Satisfait quand

- [x] Un message qui discute l'ordre de jalons sans reprendre la forme de la feuille de route passe la fin de tour
- [x] Un message qui recopie la feuille de route sous une autre forme reste refusé
