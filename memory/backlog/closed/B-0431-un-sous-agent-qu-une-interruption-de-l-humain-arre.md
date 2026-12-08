<!-- socle: couche=backlog zone=publique -->
# B-0431 — Un sous-agent qu'une interruption de l'humain arrête attend son accord pour reprendre : aucun skill du produit ne dit de le relancer

> statut : fait · origine : J-2026-12-07-AP · lu : backlog@49f25335 · ref : D-0285, ce commit

La suggestion 2 de la revue de cap 17, que Théo retient (D-0285,
J-2026-12-07-AO). Quand l'humain interrompt un tour pour répondre, un
sous-agent en arrière-plan s'arrête avec lui ; l'outil de Claude Code
dit de ne pas relancer une tâche arrêtée sans la demande de
l'utilisateur, et l'agent la lui demande. Théo, le 7 décembre
(J-2026-12-07-V) : « Pourquoi tu me demandes ? […] En quoi le fait que
j'ai coupé te fait me demander » ; le 6 décembre (J-2026-12-06-D) :
« Je t'ai arrêté pour te repondre […] tu peux reprendre ». Le skill
`socle-batch` du produit ne couvre qu'« une vérification en
arrière-plan dont il n'a pas repris le fil ». Une interruption pour
répondre ne dit rien des sous-agents en cours : le travail qu'ils
faisaient reste dû.

## Satisfait quand

- [x] Un sous-agent qu'une interruption de l'humain a arrêté se relance sans le lui demander, sauf si l'humain dit d'arrêter
