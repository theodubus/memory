<!-- socle: couche=backlog zone=publique -->
# T-0292 — La garde fait archiver, à la session réveillée par sa passation, les sessions terminées de la chaîne qui la précèdent

> statut : ouvert · origine : J-2026-12-14-S · besoin : B-0441 · lu : backlog@07bfc71c

Un commit. Où va la règle, et ses octets (D-0289) : aucun octet de
skill. Une étape neuve de la reprise, `archiver`, dans
`engine/socle/templates/handoff-steps.md` et son pendant anglais ;
`etapes` (`engine/socle/handoff.py`) la choisit pour une passation
programmée, celle qui porte son départ.

Le moment : la session réveillée archive, à son premier tour, sa
créatrice et les ancêtres terminés de celle-ci, et se garde. La liste de
l'humain y montre la même chose que la spécification de B-0441 : la
session finie juste avant une session programmée, ou la dernière d'une
chaîne finie ; mais la règle est imprimée par la garde, à un seul
moment sûr, plutôt qu'écrite dans `socle-handoff` pour chaque fin de
session. Une décision le dit.

L'étape : remonter de créatrice en créatrice (`parent_session_id` de
`get_session`) jusqu'à la première session archivée ou sans créatrice ;
archiver (`archive_session`) chacune qui est terminée,
`status_bucket` à `completed` et aucune tâche programmée qui la vise
(`list_triggers`) ; le récap nomme les sessions archivées.

## Fait quand

- [ ] La garde acceptée d'une passation programmée imprime l'étape qui archive les sessions terminées de la chaîne, et seulement les terminées ; celle d'une passation sans départ ne l'imprime pas ; un test le prouve
