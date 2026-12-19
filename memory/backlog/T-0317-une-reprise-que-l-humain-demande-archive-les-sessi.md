<!-- socle: couche=backlog zone=publique -->
# T-0317 — Une reprise que l'humain demande archive les sessions finies de la chaîne qui a écrit la passation

> statut : ouvert · origine : J-2026-12-19-J · besoin : B-0469 · lu : backlog@01482dd6

Un commit. L'étape `chaine` de la garde, qui n'archive que
dans la session réveillée par sa tâche programmée, le fait aussi quand
l'humain demande la reprise : la remontée part alors de la session qui a
écrit la passation, que nomme le commit qui l'a écrite (son trailer de
session, que la garde imprime avec le commit), et la session qui
attendait que l'humain demande la reprise s'archive, ses ancêtres aux
conditions d'aujourd'hui. Une ADR dit le choix (par où la session se
connaît ; l'attente de l'humain, `status_bucket` à `blocked`, levée par
sa reprise). Une note de version.

## Fait quand

- [ ] Un test lit dans l'étape `chaine` imprimée l'archivage de la chaîne qui a écrit la passation quand l'humain demande la reprise, et le commit qui nomme sa session, en français et en anglais
- [ ] Le test des conditions d'archivage de la session réveillée par sa tâche programmée passe inchangé
