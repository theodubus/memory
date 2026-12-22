<!-- socle: couche=demandes zone=publique -->
# D-0351 — Autoriser d'avance l'agent à fusionner ses pull requests dans ce dépôt, l'installeur y étant relancé

> date : 2026-12-22 · forme : séance

## Question posée

M'autorises-tu d'avance à fusionner mes pull requests dans ce dépôt ?

Expliqué dans le même message : l'installeur, relancé dans ce dépôt, ajoute aux réglages de Claude Code une ligne, « l'agent peut lancer la commande de fusion de sa pull request sans demander ». Le droit ne couvre que cette commande, dans ce seul dépôt, et le hook du socle vérifie toujours chaque fusion.

Ce que l'installeur a écrit après cet accord, et rien d'autre dans ce fichier :

- `.claude/settings.json` sha256:961eeec90813c56a — la règle `Bash(gh api -X PUT repos/theodubus/memory/pulls/*/merge -f sha=*)` dans `permissions.allow`.
