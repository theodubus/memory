<!-- socle: couche=backlog zone=publique -->
# B-0518 — Un projet privé fait tourner sa CI gratuitement dans une copie publique de son code, sa mémoire restant privée

> statut : fait · origine : J-2026-12-23-AD · ref : D-0366, D-0370, J-2027-01-01-G · lu : backlog@af76fd07

Théo retient cette voie pour Alarme (D-0366), sur l'étude de
`docs/fabrication/memoire-privee-voies.md` : le travail et la mémoire restent dans le dépôt privé ;
à chaque push, le code seul est copié dans un dépôt public, où la CI tourne sans plafond.

**Spécifié** dans `docs/fabrication/copie-publique-specification.md`, modèle de menace compris
(J-2026-12-23-AG). Le résultat des tests se lit dans la copie, sans jeton, et ne paraît pas sur la pull
request privée : Théo l'a choisi (D-0370).

**Ce que la spécification devait couvrir** (ce qui part en public est une porte) :

- la copie : une liste de ce qui part, tout le reste restant ; ni historique, ni message de commit,
  ni mémoire ; le contrôle des fuites sur ce qui part ;
- le retour : le résultat sur le commit privé, et le journal d'un échec, que l'agent ne peut pas lire
  dans la copie depuis une session à un seul dépôt ;
- la CI du socle en deux : les contrôles dans le dépôt privé, mesurés à 33 secondes ici
  (J-2026-12-23-AC), la suite du projet et l'auto-test dans la copie ; `tests.regression` lance un test
  sur l'ancien code et demande l'historique : où il tourne est à trancher ;
- les minutes privées épuisées : la CI s'arrête, et l'agent doit le dire au lieu d'attendre ;
- les gestes de Théo, donnés un par un : le dépôt public, une clé.

**À vérifier avant le code**, supposé dans l'étude : qu'une clé de déploiement pousse un fichier de
workflow, et que les conditions d'Actions admettent cet usage.

**Fermé** sur l'essai d'Alarme (issue 256, J-2027-01-01-G) : deux pushs lus jusqu'à leur verdict ; un test C++ faux
exprès, vu rouge avec la fin de son journal ; 275 fichiers dans la copie, aucun sous `memory/`, en un seul commit ; une
minute privée par push, quand le guide en dit une à deux.

## Satisfait quand

- [x] La CI d'Alarme tourne dans la copie publique, et une session cloud d'Alarme en lit le résultat, échec compris
- [x] Rien de la mémoire, de l'historique ni des messages de commit du projet n'est dans la copie
- [x] Le guide dit quand choisir cette voie, ce qu'elle coûte en minutes privées, et les gestes de l'humain
