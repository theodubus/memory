<!-- socle: couche=backlog zone=publique -->
# B-0520 — Une session cloud porte son nom dès son premier geste, qu'elle ait chargé un skill ou non

> statut : fait · origine : J-2026-12-23-AM · ref : C-0036@1dd1e2aa, B-0442, ADR-0141@dd856537, ce commit · lu : backlog@5cee7d3e

Une gêne que Théo nomme lui-même (C-0036@1dd1e2aa) : « certaines session ne se renomment pas
tout de suite voir pas du tout, elles commencent juste a travailler ».

Vérifié le 23 décembre : la règle du nom au premier tour ne vit que dans `socle-resume`, et
rien au démarrage ne la dit. Une session qui ne charge pas ce skill ne se nomme pas ; une qui
le charge se nomme après avoir commencé, ici une minute et seize secondes après son départ.

Fermé sur la parole de Théo, qui n'a plus vu cette gêne et rouvrira une issue si elle revient (D-0393) : ses critères d'usage ne sont pas
vérifiés un à un.

## Satisfait quand

- [x] Une session cloud qui s'ouvre porte son nom avant de travailler, vu par Théo dans deux projets
