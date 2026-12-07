<!-- socle: couche=backlog zone=publique -->
# B-0402 — La reprise d'une passation paie des appels que la garde rend inutiles : les remises à zéro relues, les réveils listés dans une session qui n'en a aucun, le skill socle-handoff chargé pour ce que la garde imprime

> statut : fait · origine : J-2026-11-29-AF · lu : backlog@4c9c2114 · ref : ce commit

Les constats 1 et 2 du relevé d'après de chess du 29 novembre, rattachés
au critère 5 de JA-0006, le coût fixe
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`). À la
reprise d'une passation programmée :

- `socle-resume` fait appeler `get_session` et `list_events`, puis
  convertir les secondes depuis 1970, alors que `socle handoff check`
  vient d'imprimer l'utilisation et la remise à zéro des deux fenêtres
  que la passation porte (vérifié dans `cmd_handoff`,
  `engine/socle/cli.py`) ; il fait aussi appeler `list_triggers` au
  premier tour d'une session que `create_session` a créée, où aucun
  réveil n'est à elle et où la session d'avant a retiré les siens au
  rangement. Chess compte quatre appels par reprise ;
- le skill `socle-handoff`, chargé sur la demande de reprendre, n'a rien
  appris que la garde n'imprime, sauf `socle prune-branches` : un appel,
  et le skill entier dans le contexte.

Chess demande que `socle-resume` prenne les heures de la garde, encore à
venir, et saute `list_triggers` dans ce cas ; que la garde acceptée
imprime toutes les étapes qui restent, et que le skill ne se charge que
sur un refus ou pour écrire une passation. Le même lot que B-0400, qui
change la même reprise.

## Satisfait quand

- [x] une session que réveille sa passation programmée arme ses réveils sans relire les remises à zéro que la garde a imprimées, encore à venir, ni lister les réveils
- [x] la garde acceptée imprime chaque étape de la reprise, et la session neuve reprend sans charger le skill `socle-handoff`
