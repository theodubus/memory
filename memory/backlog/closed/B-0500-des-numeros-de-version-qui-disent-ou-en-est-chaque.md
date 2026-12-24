<!-- socle: couche=backlog zone=publique -->
# B-0500 — Des numéros de version qui disent où en est chaque projet, et si sa mise à jour vaut la peine

> statut : fait · origine : J-2026-12-22-AC · ref : ADR-0077@1b7b9292, ADR-0078@a50bf2ef, ADR-0040@0f8b7bb0, C-0030@4d07d603, C-0035@3e1f2526, D-0350, ADR-0164, J-2026-12-24-U · lu : backlog@ac00abee

Demandé par Théo le 22 décembre (J-2026-12-22-AC), qui compte équiper
plusieurs autres projets : « de vrais numéros de version pour s'y
retrouver ». Le moteur se dit 0.2.0 depuis le 9 novembre, quoi qu'il
publie (ADR-0077@1b7b9292). Seul l'identifiant de la dernière note
distingue deux copies (ADR-0078@a50bf2ef) ; l'agent d'un projet le lit au
démarrage, l'humain non, et rien ne dit qu'une copie plus récente existe,
ni si elle vaut une mise à jour.

Théo valide la proposition le 22 décembre (D-0350), la garantie de mise à
jour comprise (C-0047).

## Spécification

1. **Le numéro**, `X.Y.Z`, est celui de `engine/socle/__init__.py`. `Z`
   monte quand la version n'apporte que des corrections dont aucune ne
   demande de geste : la mise à jour peut attendre. `Y` monte quand elle vaut
   la peine, ou qu'une note demande un geste. `1.0.0` est le jour où Théo
   déclare le socle stable (C-0035@3e1f2526).
2. **Les notes** de `CHANGES.md` et de sa version anglaise se rangent sous un
   titre par version, son numéro et sa date ; celles qui attendent la
   prochaine, sous « À venir ». Ce qui a été publié sans numéro propre reste
   sous 0.2.0.
3. **La publication** suit le numéro : une fusion qui ne le change pas ne
   publie rien ; une fusion qui le change publie le moteur dans
   `theodubus/socle`, sous une étiquette `v<numéro>`.
4. **Le projet en retard** : au démarrage, l'état d'un projet lit les
   étiquettes du dépôt public. Quand `X` ou `Y` a monté, une ligne demande à
   l'agent de le dire à l'humain, sous « Ensuite », avec la phrase qui met à
   jour ; quand seul `Z` a monté, la ligne informe l'agent, qui n'en dit
   rien. Sans réseau, ou à jour, rien.
5. **La garantie** : la CI rejoue la mise à jour depuis la première version
   numérotée, 0.3.0, et depuis la dernière publiée.

Livré par L-0109 (T-0351 à T-0353). Le troisième critère se juge en
vrai, à la première version après la 0.3.0 qui vaut la peine : une session cloud d'un
projet doit lire les étiquettes du dépôt public, ce qu'aucun essai de
l'atelier ne montre.

## Satisfait quand

- [x] Deux projets équipés de moteurs différents ont des numéros différents, que l'humain lit sans ouvrir une session de chacun
- [x] Le numéro d'une version dit, sans lire ses notes, si la mise à jour vaut la peine
- [x] Un projet en retard sur une version qui vaut la peine le fait dire à l'humain par son agent
- [x] Une version numérotée se met à jour par la seule phrase « mets à jour le socle », ce que la CI rejoue
