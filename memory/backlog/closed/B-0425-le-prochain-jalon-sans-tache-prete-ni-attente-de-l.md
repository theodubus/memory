<!-- socle: couche=backlog zone=publique -->
# B-0425 — Le prochain jalon sans tâche prête ni attente de l'humain ne se signale pas : l'agent travaille ailleurs, l'humain n'est pas questionné

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : L-0069

Le retour 12 de chess (J-2026-12-05-A), relevé par l'humain le
4 décembre. Le jalon des réseaux de chess s'entraîne sur sa carte
graphique : ses besoins n'avaient pas de tâches, aucune tâche
`pour : humain` ne demandait si la carte était libre, l'état disait
« ce qui revient à l'humain : rien », et « Maintenant » montrait une
tâche prête hors des jalons. Quatre lots hors des jalons en une journée,
sans que l'humain soit questionné. La faute est d'abord à l'agent
(`socle-batch` fait découper d'abord le besoin du prochain jalon), mais
rien ne la rend visible : l'état ne regarde pas ce cas, la feuille de
route prend la première tâche prête de tout le backlog, et
`handoff write --scheduled` ne regarde pas le jalon.

## Satisfait quand

- [x] L'état et la feuille de route signalent un prochain jalon dont aucun besoin n'a de tâche prête ni de tâche pour l'humain
