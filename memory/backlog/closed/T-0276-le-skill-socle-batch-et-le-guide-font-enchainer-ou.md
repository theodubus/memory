<!-- socle: couche=backlog zone=publique -->
# T-0276 — Le skill socle-batch et le guide font enchaîner ou ranger la session sur la taille estimée du lot suivant, le contexte lu dans la transcription, et non plus sous 150 000 jetons

> statut : fait · origine : J-2026-12-07-I · besoin : B-0427 · lu : backlog@76ffc13b · après : T-0275 · ref : J-2026-12-07-AD

La spécification de B-0427, que l'agent tranche (réversible et
mesurable ; D-0276 a fixé l'intention). À la fin d'un lot, la session
enchaîne le suivant si son coût estimé tient dans ce qui reste des deux
fenêtres, la marge du rangement comprise, et si changer de session ne
paie pas : (C − B) × N reste sous 5 millions de jetons ; deux lots au
plus sans message de l'humain.

- C, le contexte de la conversation au moment de décider : sous Claude
  Code, l'usage du dernier appel du modèle dans la transcription de la
  session (le `.jsonl` le plus récent du projet sous
  `~/.claude/projects/`, ses jetons d'entrée, lus et écrits en cache).
  `get_session` (`context_usage`) retarde, et vaut 0 au premier tour
  (J-2026-12-07-I, J-2026-12-07-AA). Ailleurs, ce que l'agent en sait.
- B, le contexte où la session a commencé son premier lot, mesuré par
  elle de la même source : il dépend du projet (130 000 dans l'atelier).
- N, le nombre d'appels du modèle que le lot suivant demandera à la
  conversation, estimé sur ses tâches, sa revue et sa livraison,
  d'après les clôtures passées, qui le notent ; sans mesure, 40 par
  tâche que l'agent implémente, 10 par sous-agent, 40 pour la revue et
  la livraison (supposé).
- 5 millions de jetons relus : la reprise et la passation, mesurées dans
  l'atelier (J-2026-12-07-I) ; la règle l'écrit, sans mesure par projet.

Écrits : le skill `socle-batch`, en français et en anglais (« La
consommation »), le guide (« L'enchaînement des sessions »), la page
`docs/fabrication/organisation-proportionnee.md`, qui renvoie à D-0276 ;
le test du guide et du skill (`tests/test_skills.py`), sous l'exemption
de B-0428 (T-0275) ; la note de version, française et anglaise ; le
prompt de mise à jour de chess.

## Fait quand

- [x] Un test : le skill `socle-batch` et le guide, en français et en anglais, disent la règle de la taille du lot suivant et la source du contexte, et plus « 150 000 jetons de contexte »
