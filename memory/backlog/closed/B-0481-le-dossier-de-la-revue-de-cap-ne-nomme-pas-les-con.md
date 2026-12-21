<!-- socle: couche=backlog zone=publique -->
# B-0481 — Le dossier de la revue de cap ne nomme pas les consignes en vigueur parmi les sources du but : le but que l'humain a dicté n'arrive au relecteur que si une entrée le cite

> statut : fait · origine : J-2026-12-21-X · ref : B-0466, J-2026-12-21-AB · lu : backlog@ec8caed0

Vu en usage réel le 21 décembre, à la première revue de cap de chess
(sa première gêne de la revue, `docs/fabrication/chess/mise-a-jour-2026-12-21.md`).
Le but de chess, tel que Théo l'a écrit, vit dans deux consignes de
`memory/directives.md` : le meilleur Elo possible, sans plancher, à toutes
les cadences classiques. Le dossier de `socle direction` donne pour sources
du but le fichier d'instructions avant la section du socle, la mémoire
canonique, les jalons ouverts et les archives (`sources_du_but`,
`engine/socle/direction.py`), jamais les consignes. Le relecteur n'a eu le
but que parce que le `about` d'une entrée propre de l'adaptateur le cite.
Les consignes sont pourtant le seul endroit où la parole de l'humain
s'écrit mot pour mot, et le but est la mesure de toute la revue.

## Satisfait quand

- [x] Le dossier de la revue de cap mène le relecteur au but que l'humain a écrit dans ses consignes, sans qu'une entrée propre le cite
