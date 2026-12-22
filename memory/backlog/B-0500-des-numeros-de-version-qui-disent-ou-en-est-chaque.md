<!-- socle: couche=backlog zone=publique -->
# B-0500 — Des numéros de version qui disent où en est chaque projet, et si sa mise à jour vaut la peine

> statut : ouvert · origine : J-2026-12-22-AC · ref : ADR-0077@1b7b9292, ADR-0078@a50bf2ef, ADR-0040@0f8b7bb0, C-0030@4d07d603, C-0035@3e1f2526 · lu : backlog@ac00abee

Demandé par Théo le 22 décembre (J-2026-12-22-AC), qui compte équiper
plusieurs autres projets : « de vrais numéros de version pour s'y
retrouver ». Le moteur se dit 0.2.0 depuis le 9 novembre, quoi qu'il
publie (ADR-0077@1b7b9292). Seul l'identifiant de la dernière note
distingue deux copies (ADR-0078@a50bf2ef) ; l'agent d'un projet le lit au
démarrage, l'humain non, et rien ne dit qu'une copie plus récente existe,
ni si elle vaut une mise à jour.

**Proposé à Théo, sa réponse attendue** ; rien n'en est spécifié avant elle :

- le numéro dit s'il faut mettre à jour : le troisième chiffre monte pour des
  corrections, sans presser ; le deuxième, quand la mise à jour vaut la
  peine ou demande un geste ; 1.0 est le jour où Théo déclare le socle stable
  (C-0035@3e1f2526) ;
- le dépôt public ne reçoit plus chaque fusion (ADR-0040@0f8b7bb0), mais des
  versions numérotées, leurs notes réunies sous leur numéro ;
- au démarrage d'une session, un projet en retard sur une version qui vaut la
  peine le fait dire à l'humain par son agent, en une ligne ;
- depuis la première version numérotée, toute mise à jour passe par la seule
  phrase « mets à jour le socle », d'où que parte le projet : la fin de
  « sans rétro-compatibilité » pour ces versions, que C-0030@4d07d603
  prévoit quand Théo équipe des projets.

## Satisfait quand

- [ ] Deux projets équipés de moteurs différents ont des numéros différents, que l'humain lit sans ouvrir une session de chacun
- [ ] Le numéro d'une version dit, sans lire ses notes, si la mise à jour vaut la peine
