<!-- socle: couche=backlog zone=publique -->
# B-0460 — Une passation programmée ne peut pas porter l'heure de départ que l'humain demande : elle écrit l'heure qu'elle calcule

> statut : fait · origine : J-2026-12-16-E · lu : backlog@61369264 · ref : T-0309

Le constat 9 de chess du 16 décembre (J-2026-12-16-E) : Théo, mot pour mot,
« Fais lancer la seance C5 apres remise a 0 ». `socle handoff write
--scheduled` a calculé « départ : maintenant », le lot tenant dans la
fenêtre, et l'a écrit ; l'agent a posé la tâche programmée à la main, à
la remise à zéro plus cinq minutes, et la passation dit une autre heure
que celle où la session part. La garde imprime aussi le nom de la
session à l'heure calculée. Rien ne permet d'écrire l'heure que l'humain
demande. Le départ au 21 décembre que la garde a calculé chez chess
vient de son plafond de la semaine, qu'il règle par `[handoff]
week_ceiling` (J-2026-12-16-B).

## Satisfait quand

- [x] Une passation programmée porte l'heure de départ que l'humain demande, et la garde l'imprime avec le nom de la session ; l'heure calculée reste le défaut (T-0309)
