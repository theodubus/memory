<!-- socle: couche=backlog zone=publique -->
# T-0316 — Sous une politique qui permet la fusion à l'agent, la garde mène à la fusion la pull request ouverte de la session d'avant au lieu de la renvoyer à l'humain

> statut : fait · origine : J-2026-12-19-J · besoin : B-0468 · lu : backlog@01482dd6 · ref : ce commit

Un commit, sur la réponse de Théo à la question qui choisit la voie
(J-2026-12-19-P). Le texte de l'étape `autre-branche-fusion`
(`engine/socle/templates/handoff-steps.md` et son pendant anglais), que la
garde imprime quand la politique permet la fusion à l'agent, et la
section du skill `socle-handoff` qui la redit, au lieu de « si l'outil
GitHub de la session le peut », que le hook ne laisse jamais faire en
session cloud.

La première voie, essayée dans L-0088, est rejetée par sa revue
(ADR-0145) : pousser la branche de la session à la tête de l'autre, puis
fusionner la pull request de l'autre par `gh api`, est le geste que le
modèle de menace d'ADR-0126 nomme comme l'infraction à « jamais celle
d'une autre session ». Reste celle de chess, qui ne touche pas à la
porte : la session retire la passation sur sa branche, partie de l'autre,
ouvre sa propre pull request, qui porte les commits de l'autre, et la
fusionne, sa tête étant son commit ; GitHub tient alors l'autre pour
fusionnée. Elle laisse deux pull requests ouvertes le temps de la CI, et
fait fusionner par l'agent le travail d'une autre session sans que
l'humain le relise. Une ADR ; une note de version.

## Fait quand

- [x] Un test lit, dans le texte de l'étape imprimé sous une politique qui permet la fusion à l'agent, la voie que Théo a choisie, en français et en anglais
- [x] Sous une politique qui ne permet pas la fusion à l'agent, les étapes imprimées ne changent pas
