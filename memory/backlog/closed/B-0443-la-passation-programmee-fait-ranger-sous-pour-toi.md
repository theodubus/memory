<!-- socle: couche=backlog zone=publique -->
# B-0443 — La passation programmée fait ranger sous « Pour toi » la façon d'arrêter la session créée

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · ref : ce commit

Le retour 4 de chess du 14 décembre (J-2026-12-14-A) : plusieurs récaps
de suite rangent sous « Pour toi », comme une tâche, la façon d'arrêter
la session programmée. Théo : « Pourquoi mettre la proposition de
supression de session dans le "pour toi" en mode c'est une tâche a faire
alors que non ? Erreur de toi ou retour au socle ? », puis « Et donc de
problème va s'arrêter ? Car ça fait plusieurs fois ».

Vérifié : `socle-handoff` (« Programmer », étape 3) dit « Le récap donne
le lien de la session créée, son heure et comment l'arrêter ;
`Ensuite :` le dit » : la phrase ne dit pas où va la façon d'arrêter, et
l'agent la lit comme un geste de l'humain. Le contrôle de fin de tour que
chess propose (confronter « Pour toi » à ce que l'état calcule, sur des
mots comme « arrêter ») jugerait la prose sur des indices : un refus à
tort possible pour une cause que la phrase corrigée retire ; il revient
si le défaut se revoit après elle.

## Satisfait quand

- [x] Le skill dit en toutes lettres que la façon d'arrêter la session programmée va dans `Ensuite :`, jamais dans `Pour toi :`
