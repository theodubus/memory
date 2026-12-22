<!-- socle: couche=decisions zone=publique -->
# ADR-0159 — Une session cloud ouverte sans passation archive les sessions terminées du projet : socle session-title running le lui dit une fois

> statut : acceptée · date : 2026-12-22 · source : B-0493@a015e221, T-0344@74b3b6f6, ADR-0139@403b0c63, ADR-0142@3bc94e4f, ADR-0158@2da80654, J-2026-12-22-H@5c0ff9ef · lu : decisions@5f56ee19

## Contexte

L'archivage des sessions finies ne vit que dans les étapes que la garde
imprime à la reprise d'une passation (ADR-0139@403b0c63,
ADR-0158@2da80654). Une session que l'humain ouvre autrement, en collant un
compte rendu par exemple, n'archive rien (B-0493@a015e221). Théo a corrigé
la cause (J-2026-12-22-H@5c0ff9ef) : la session d'avant était finie et le
renvoyait vers une session neuve, sans passation. Deux manques : la session
qui finit ainsi n'en écrit pas, et la session neuve ne la chercherait que
sur un message qui demande de reprendre.

Trois voies : faire écrire une passation à toute session finie qui renvoie
vers une autre ; faire chercher la passation quel que soit le premier
message ; ou dire la règle d'archivage à la session qui n'en reprend pas.

## Décision

La troisième, seule. `socle session-title running`, que le skill
`socle-resume` fait lancer à tout premier tour qui agit, imprime la règle
sur sa sortie d'erreur, une fois par session, quand :

- la session est dans le cloud (`CLAUDE_CODE_REMOTE`) et l'adresse du dépôt
  se déduit ;
- aucune passation n'attend : la garde de celle qui attend donnera ses
  étapes. Une passation caduque, que la garde refuse, n'attend pas ;
- la dernière passation n'a pas été retirée depuis le départ de la
  session, qui vient alors de la reprendre.

La règle n'archive que les sessions du projet que la plateforme dit
`completed`, sans travail non poussé, qu'aucune tâche programmée ne vise. Une
session `blocked` ou `review_ready` reste, contrairement à la reprise d'une
passation (ADR-0158@2da80654) : rien ne garantit que la session neuve porte
la question qui y attend l'humain. Le dépôt se lit dans les sources, sans
condition sur le nom : une session jamais nommée se range aussi.

Les deux autres voies sont écartées. La gêne nommée est la session qui
reste dans la liste, et la règle la lève quelle qu'en soit la cause ; la
mémoire porte déjà le travail d'une session finie. Une passation pour
toute session finie allongerait deux skills presque pleins. La chercher
sur tout message ferait prendre à une question posée à côté le travail
d'une session programmée.

## Conséquences

Quelques appels au premier tour d'une session ouverte sans passation. Une
session qui laisse de côté une passation en attente n'archive rien : celle
qui la reprendra le fera, et la session finie juste avant une session
programmée reste sous la main, comme le veut ADR-0139@403b0c63. Le balayage
reste borné aux dix dernières sessions du compte. La marque « déjà dit »
vit à côté de la trace des hooks, non versionnée. Se défait en retirant
l'appel de `cmd_session_title`.
