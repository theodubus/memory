<!-- socle: couche=backlog zone=publique -->
# B-0557 — À l'installation, protéger la branche par défaut sur GitHub demande à l'humain trop de gestes à la main

> statut : ouvert · origine : J-2026-12-29-G · lu : backlog@be10455c

Une gêne que Théo nomme le 29 décembre, en équipant ses projets : « c'est chiant de mettre en place le ruleset à la main, puis ensuite dans les settings ». Le
guide lui fait créer un ensemble de règles, y viser la branche, y chercher la CI par son nom exact, cocher deux refus, puis changer de page pour une case.

**L'agent ne peut pas le faire à sa place.** L'application GitHub de Claude n'a que la lecture des réglages d'administration (« Administration : Read »,
https://code.claude.com/docs/en/github-actions, lu le 29 décembre 2026), et GitHub en demande l'écriture pour créer un ensemble de règles.

**L'import existe**, lu le même jour dans la documentation de GitHub
(https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository) : « New ruleset »,
« Import a ruleset », le fichier JSON, puis « Create ». La cible `~DEFAULT_BRANCH` y désigne la branche par défaut sans la nommer. Un compte personnel n'a pas
d'ensemble de règles commun à ses dépôts : le geste reste à faire une fois par dépôt.

## Spécification

1. Le socle fournit l'ensemble de règles en un fichier JSON, que GitHub importe (« New ruleset », « Import a ruleset ») : la branche par défaut, quel que soit son
   nom ; la CI du socle exigée, sous le nom qu'elle porte dans le projet ; le push forcé et la suppression refusés. L'humain n'y recopie rien.
2. Reste une case, dans les réglages généraux : « Automatically delete head branches ». Elle sert : en session cloud, l'agent ne supprime que sa propre branche.
3. « Allow auto-merge » ne se demande pas, et le guide le dit : l'agent fusionne lui-même, la CI verte ; l'essai de la fusion automatique a été refusé par
   Claude Code (J-2026-12-23-AG).
4. Sur un ordinateur où `gh` est connecté au compte de l'humain, une commande que le guide donne fait les deux d'un coup.

## Satisfait quand

- [ ] à l'installation, l'humain protège la branche par défaut en important un fichier et en cochant une case, sans recopier le nom de la CI
- [ ] GitHub accepte ce fichier, et l'état dit ensuite la branche protégée : vu une fois, sur un dépôt de Théo
