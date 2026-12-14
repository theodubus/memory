<!-- socle: couche=backlog zone=publique -->
# T-0292 — La garde fait archiver, à la session réveillée par sa passation, les sessions terminées de la chaîne qui la précèdent

> statut : fait · origine : J-2026-12-14-S · besoin : B-0441 · lu : backlog@07bfc71c · ref : ce commit

Un commit. Où va la règle, et ses octets (D-0289) : aucun octet de
skill. Le texte de l'étape `chaine` de la reprise, dans
`engine/socle/templates/handoff-steps.md` et son pendant anglais, que la
garde acceptée imprime toujours et qui distingue déjà la session
réveillée par la tâche programmée de celle que l'humain fait reprendre.
Une étape neuve, que seule une passation programmée imprimerait,
changerait les étapes qu'attendent deux tests de la garde, une valeur
attendue ; le texte d'une étape, lui, se change dans le gabarit sans
toucher aux tests (B-0428).

Le moment : la session réveillée archive, à son premier tour, sa
créatrice et les ancêtres terminés de celle-ci, et se garde. La liste de
l'humain y montre la même chose que la spécification de B-0441 : la
session finie juste avant une session programmée, ou la dernière d'une
chaîne finie ; mais la règle est imprimée par la garde, à un seul
moment sûr, plutôt qu'écrite dans `socle-handoff` pour chaque fin de
session (ADR-0139).

L'étape : remonter de créatrice en créatrice (`parent_session_id` de
`get_session`) jusqu'à la première session archivée ou sans créatrice ;
archiver (`archive_session`) chacune qui est terminée,
`status_bucket` à `completed`, sans travail non poussé (`unpushed_work`)
et aucune tâche programmée qui la vise (`list_triggers`) ; le récap nomme les sessions archivées.

## Fait quand

- [x] L'étape de la chaîne, en français et en anglais, fait archiver à la session réveillée par la tâche programmée, et à elle seule, les sessions terminées de sa chaîne, et seulement les terminées ; un test le lit
