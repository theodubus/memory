<!-- socle: couche=backlog zone=publique -->
# B-0539 — L'index des décisions dépassera bientôt ce que Claude Code montre d'une commande : l'agent déciderait sans l'avoir lu

> statut : fait · origine : J-2026-12-24-AF · ref : D-0382, ce commit · lu : backlog@3fcfcbbe

Suggestion 2 de la revue de cap 28, que Théo a retenue (D-0382). `socle show --index decisions` rend 28 103 caractères pour 194
décisions, 155 par ligne sur les trente dernières. Au-delà de 30 000, Claude Code range la sortie dans un fichier et n'en montre que
2 Ko, essayé le 24 décembre. Il reste une douzaine de décisions, un ou deux jours au rythme de la semaine. `socle new adr` imprime le
même index et écrit son empreinte de lecture : elle prouverait une lecture qui n'a pas eu lieu.

Mesuré : des titres coupés à 90 caractères donnent quelque 21 000 caractères ; sans les 24 décisions remplacées ou rejetées, 24 700. L'un et
l'autre ne font que reculer le seuil, et le lot tranche la voie, en décision. L'index du backlog, 4 400 caractères, passe par la même
fonction.

## Satisfait quand

- [x] Avant de prendre une décision, l'agent voit toutes celles que l'index lui donne pour lues, quel que soit leur nombre
- [x] Ce que l'index coupe se dit, avec la commande qui le lit
