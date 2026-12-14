<!-- socle: couche=backlog zone=publique -->
# T-0289 — Le nom d'une session cloud : socle session-title le calcule, la garde le donne à la session programmée, socle-resume le fait poser à la fin de chaque tour qui agit

> statut : fait · origine : J-2026-12-14-S · besoin : B-0442 · lu : backlog@07bfc71c · ref : ce commit

Un commit. Le format est celui que Théo a choisi chez chess (B-0442) :
`<statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet>`.

Où va chaque part, et ses octets (D-0289) :

- **Le calcul, dans le moteur** : un module neuf,
  sessions.py, et la commande `socle session-title
  <statut> [sujet]`, statuts `scheduled` (⏳), `running` (▶️), `yours`
  (✋), `done` (✅) ; `--start` (défaut : le premier enregistrement de
  la transcription de la session), `--next` (`→ <heure>` d'une suite
  programmée), `--batch` (défaut : le lot en cours, le prochain lot pour
  `scheduled`), `--tz`. Le sujet par défaut : le titre du lot.
- **Le fuseau** : `[sessions] timezone` des garde-fous, que l'agent
  règle (cliquet `libre`) ; sinon `--tz` ; sinon celui de la machine.
  Ce dépôt : `Europe/Paris` (C-0017@942dae82).
- **À la création** : la garde d'une passation programmée en attente
  imprime `titre :`, le nom ⏳ à son heure de départ ; `socle-handoff`,
  « Programmer », étape 1, le passe en `title` (avec la consigne de
  T-0290 : +7 octets sur 92 de marge).
- **À chaque tour** : `socle-resume`, « À la fin de chaque tour », une
  phrase qui fait poser le nom (`set_session_title`) à la fin de chaque
  tour qui agit, la commande au premier tour, ensuite le nom changé à la
  main : au plus 226 octets en français, la marge du skill ; l'anglais
  de même.
- Le guide, la note de version (française et anglaise), les deux prompts
  de mise à jour.

## Fait quand

- [x] `socle session-title` imprime le nom au format choisi, l'heure de départ de la session dans le fuseau réglé, chacun des quatre statuts, et `→ <heure>` d'une suite programmée ; des tests le prouvent
- [x] La garde d'une passation programmée en attente imprime le nom ⏳ de la session à créer, à son heure de départ, et `socle-handoff` le fait passer à `create_session`
- [x] `socle-resume` fait poser le nom à la fin de chaque tour qui agit, et chaque skill garde sa marge (`tests/test_skills.py`)
