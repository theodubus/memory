<!-- socle: couche=backlog zone=publique -->
# B-0491 — `socle prune-branches` supprime la branche d'une pull request pas encore fusionnée, qui se ferme avec elle ; l'état le demande à l'agent sans l'en prévenir

> statut : fait · origine : J-2026-12-22-A · ref : ADR-0114@679f6e04, ADR-0149@8999e433, ce commit · lu : backlog@6a3dfe0a

Le retour de turtle_survival du 22 décembre
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22.md`), vu en
usage réel : l'état et les étapes de la reprise lui disaient de lancer
`socle prune-branches` pendant qu'une pull request était ouverte.

Vérifié dans le code. La commande supprime la branche d'une session
d'avant dès que la branche de travail poussée la contient, sans regarder
si une pull request en part : GitHub la ferme alors, sans la dire
fusionnée. ADR-0114@679f6e04 l'acceptait. L'état en prévenait l'humain, et
ne le dit plus depuis qu'il donne ces branches à l'agent. Et depuis
ADR-0149@8999e433, la session qui reprend sur la branche d'une autre garde
ouverte la pull request de celle-ci jusqu'à la fusion de la sienne :
pendant ce temps, l'état demande la suppression que l'étape de la reprise
dit d'attendre.

En session cloud, l'origine refuse souvent la suppression : la branche
revient alors à l'humain, à qui l'état demande de fermer lui-même cette
pull request.

## Satisfait quand

- [x] Tant que la pull request d'une branche n'est pas fusionnée, ni l'agent ni l'humain ne reçoivent de l'état la demande de supprimer cette branche, et la commande la laisse en disant pourquoi
- [x] Une fois son contenu entré dans la branche par défaut, elle se supprime comme avant
