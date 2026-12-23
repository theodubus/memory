<!-- socle: couche=demandes zone=publique -->
# D-0367 — Changer le test qui interdit à l'agent la fusion automatique de GitHub, pour l'essai que tu as accepté

> date : 2026-12-23

## Décision demandée

Autoriser l'agent à changer `test_chaque_condition_manquante_refuse_et_se_dit`, le test qui exige que la fusion automatique de GitHub lui soit refusée.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi. Un de ses garde-fous, le hook, juge chaque commande de l'agent avant qu'elle parte, et refuse les dangereuses.

**Le chantier.** Ce matin, tu as accepté d'essayer la fusion automatique : l'agent la demande une fois son travail relu, et GitHub fusionne lui-même quand la CI est verte. Elle remplace la fusion directe, que Claude Code lui refuse parfois quand tu n'es pas là. Tu as coché le réglage de GitHub qu'il fallait.

**La question.** Le hook refuse encore cette commande, et un test vérifie ce refus. L'agent ne change jamais seul ce qu'un test exige : il te le demande.

**Le changement.** Dans ce test, la commande `gh api -X PUT repos/Proprio/Depot/pulls/7/ccr/auto_merge -f merge_method=squash` quitte la liste des commandes refusées. De nouveaux tests disent quand elle passe : une politique qui permet la fusion à l'agent, son propre dépôt, et une pull request dont le dernier commit est celui qu'il a poussé. Tout le reste demeure refusé, et aucun autre test ne change.

## Éléments cités

- D-0363@f883188e — ton accord de ce matin pour essayer la fusion automatique
- T-0377@f14bfbca — la tâche qui fait ce changement et mène l'essai

## Où regarder

- [Le test](https://github.com/theodubus/memory/blob/c410886dec91a3adeeb91c48f181bbff8453dc53/tests/test_garde.py#L1926-L1934) : la liste des commandes refusées ; la ligne `ccr/auto_merge` est celle qui part.

## Options

- **Changer le test** (recommandée). Effort : une ligne, et le code du hook avec ses tests. Risque : une pull request armée fusionne dès que la CI est verte, même si un commit s'y ajoute entre-temps ; l'agent la désarme avant de pousser autre chose. Réversible : la ligne revient.
- **Le garder.** Aucun effort. L'essai n'a pas lieu, et une fusion peut encore t'attendre. Réversible.

## Conséquences

- **Si tu valides** : l'agent change le hook et ce test, puis essaie sur la prochaine pull request à fusionner, celle qui suit ta réponse sur Alarme.
- **Si tu refuses** : l'agent garde la fusion directe, et te demande quand Claude Code la bloque.
- **Sans réponse** : l'essai attend, rien d'autre n'est bloqué.

## Recommandation

Valider : c'est la suite de ton accord de ce matin.

Vérifié : le réglage de GitHub est actif sur ce dépôt, et sa branche principale exige la CI du socle avant toute fusion.

Supposé : que Claude Code laisse passer cette commande sans te la demander, et que la publication parte après une telle fusion. L'essai le dira.

## Réponses possibles

- `valider` — le hook laisse l'agent demander la fusion automatique de sa pull request, et ce test change
- `refuser` — le test reste, la fusion automatique reste refusée à l'agent
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
