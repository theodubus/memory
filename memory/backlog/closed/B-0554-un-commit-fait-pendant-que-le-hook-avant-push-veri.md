<!-- socle: couche=backlog zone=publique -->
# B-0554 — Un commit fait pendant que le hook avant push vérifie part avec le push, par HTTPS, sans qu'aucun contrôle local l'ait jugé

> statut : fait · origine : J-2026-12-29-A · lu : backlog@be10455c · ref : ce commit

Vu chez chess en 0.7.0 (issue 241, chess-B-0174) : un commit de mémoire fait pendant les minutes du hook avant push est parti sans avoir été jugé, et la
fusion par l'agent a ensuite été refusée, ce clone n'ayant pas inscrit ce commit comme poussé.

Rejoué ici, git 2.43.0, un hook qui dort trois secondes et un commit pendant ce temps : par HTTP, l'origine reçoit le second commit, alors que git affiche le
premier ; par un chemin local, elle ne reçoit que le premier. Une session cloud pousse par HTTPS : elle est toujours dans le premier cas. Le commit peut porter
du code ; la CI le juge encore, mais rien ne le dit à l'agent.

## Spécification

À la fin de sa vérification, avant d'inscrire ce qui part, le hook avant push relit chaque référence locale de son entrée. Si l'une ne désigne plus le commit
qu'il a jugé, il refuse, nomme les deux commits, et dit de repousser.

## Modèle de menace

- *Ce qu'il arrête* : un commit fait pendant la vérification, par l'agent ou par un sous-agent sur la même branche, qui partait sans contrôle.
- *Ce qu'il laisse passer* : un commit fait entre la fin du hook et la lecture de git, une fraction de seconde ; la CI le juge. Un push d'un commit nommé par
  son identifiant, ou de `HEAD` détaché, que rien ne déplace.
- *Ce qu'il coûte* : un push refait quand la branche a bougé, donc une vérification de plus.
- *Hors du modèle* : un `git push --no-verify`, déjà refusé à l'agent.

## Satisfait quand

- [x] aucun commit ne part sans que le hook avant push l'ait jugé, même fait pendant sa vérification
- [x] la tête poussée par ce clone est toujours celle que la fusion par l'agent accepte
