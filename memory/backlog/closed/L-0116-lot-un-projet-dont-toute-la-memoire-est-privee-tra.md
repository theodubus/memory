<!-- socle: couche=backlog zone=publique -->
# L-0116 — Lot — un projet dont toute la mémoire est privée travaille comme les autres

> statut : fait · origine : J-2026-12-23-N · après : T-0372, T-0373, T-0374, T-0375, L-0115 · lu : backlog@30630287 · utilisation-début : 35 % @ 2026-12-23T12:40:00Z, 86 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 32 % @ 2026-12-23T17:00:00Z, 4 % @ 2026-12-28T02:00:00Z

Les quatre tâches de B-0515, sur la même pull request que L-0115 : une seule version, la
0.3.3, les publie (J-2026-12-23-H). Toutes lisent la mémoire privée par
`engine/socle/private.py`, et une seule relecture les juge.

## Revues

### Passe 1 — 2026-12-23

Commits : f2a9c307..d9fd073b
- Bloquant : la mise en place que dit le skill se bloque à sa deuxième étape, aucun commit n'étant possible avant `private setup`
- Bloquant : tout privé, `socle decision` et `socle init` écrivent en public les mots de l'humain, sans refus
- Bloquant : `--private-layers` ignoré sans un mot quand la politique a déjà sa section `[private]`
- Bloquant : `private setup` relancé fait reculer le verrou, ce que `private lock` refuse
- Bloquant : deux commandes données à l'humain pour la clé échouent hors d'un dépôt
- Ouvre : rien

### Passe 2 — 2026-12-23

Commits : d9fd073b..6abb6de8
- Bloquant : `socle decision --protected` consigne comme approuvé tout fichier protégé changé, même dont la question ne parle pas
- Bloquant : l'issue que donne `prive.couches`, `private move`, est refusée par `memoire.lectures` pour un besoin ou une décision
- Bloquant : en mode chiffré, `decision`, `approve` et `init` refusent dès qu'une réponse privée existe, et conseillent `--public`
- Bloquant : tout privé, le chantier actif écrit en public passe partout, et satisfait même `memoire.retard`
- Ouvre : rien
