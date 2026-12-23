<!-- socle: couche=decisions zone=publique -->
# ADR-0172 — L'agent pousse seul toute branche du dépôt privé de la mémoire, sans la forcer, et sa branche principale suit la fusion de la branche publique

> statut : remplacée · date : 2026-12-23 · source : D-0358@842368eb, B-0513@fc793536, ADR-0170@dfb3cbe8, ADR-0098@3081a5ed · lu : decisions@69058d92 · remplacée-par : ADR-0178

## Contexte

Théo laisse l'agent pousser seul la branche principale du dépôt privé de la mémoire,
et elle seule (D-0358@842368eb). Le hook refusait `git -C` suivi de la zone privée et de
`push origin main`, et laissait passer la même poussée écrite `cd …` puis `git push`,
parce qu'il lisait partout la branche du dépôt public. La preuve qu'exige
ADR-0098@3081a5ed : le retour d'Alarme, point 9, un refus sur un vrai travail.

## Décision

1. **Le dépôt visé décide, pas la forme.** Un push parti du clone privé, par `-C`, `cd`
   ou le dossier courant de l'agent, vers un dépôt distant de ce clone, n'a aucune
   branche réservée à l'humain. Il s'y lit donc sans nommer la branche principale :
   les autres branches étaient déjà permises (ADR-0170@dfb3cbe8).
2. **Forcer, supprimer ou tout pousser** y reste refusé, comme partout.
3. **Dans le doute, la règle du dépôt public** : une adresse à la place d'un nom de
   dépôt distant, un distant qui mène au dépôt public, `--repo`, `--git-dir`, `-c`,
   `GIT_DIR`, un dossier que le hook ne sait pas développer.
4. **La branche principale privée suit la fusion** : une fois la branche publique
   fusionnée, elle avance au commit que désigne le verrou de la branche par défaut
   publique. C'est là que l'humain lit sa mémoire sur GitHub. L'état en donne la
   commande tant qu'elle est en retard, et rien ne l'exige : aucun contrôle ne la lit.

Écarté : la pousser depuis le hook ou une commande à part. Une ligne de l'état suffit à
un geste que rien n'attend.

## Conséquences

Le même jugement vaut pour la recherche de fuites : depuis le clone privé, un message
qui cite une entrée privée n'est pas une publication. Se défait en retirant
`pousse_au_prive` du hook et `principale_a_avancer` de l'état.
