<!-- socle: couche=backlog zone=publique -->
# B-0518 — Un projet privé fait tourner sa CI gratuitement dans une copie publique de son code, sa mémoire restant privée

> statut : ouvert · origine : J-2026-12-23-AD · ref : D-0366 · lu : backlog@af76fd07

Théo retient cette voie pour Alarme (D-0366), sur l'étude de
`docs/fabrication/memoire-privee-voies.md` : le travail et la mémoire restent dans le dépôt privé ;
à chaque push, le code seul est copié dans un dépôt public, où la CI tourne sans plafond.

**Spécifié** dans `docs/fabrication/copie-publique-specification.md`, modèle de menace compris
(J-2026-12-23-AG). Avant le code, une question à Théo : le résultat des tests lu par l'agent dans la
copie, sans jeton, ou affiché aussi sur la pull request privée, avec un jeton posé dans le dépôt public.

**Ce que la spécification devait couvrir** (ce qui part en public est une porte) :

- la copie : une liste de ce qui part, tout le reste restant ; ni historique, ni message de commit,
  ni mémoire ; le contrôle des fuites sur ce qui part ;
- le retour : le résultat sur le commit privé, et le journal d'un échec, que l'agent ne peut pas lire
  dans la copie depuis une session à un seul dépôt ;
- la CI du socle en deux : les contrôles dans le dépôt privé, mesurés à 33 secondes ici
  (J-2026-12-23-AC), la suite du projet et l'auto-test dans la copie ; `tests.regression` lance un test
  sur l'ancien code et demande l'historique : où il tourne est à trancher ;
- les minutes privées épuisées : la CI s'arrête, et l'agent doit le dire au lieu d'attendre ;
- les gestes de Théo, donnés un par un : le dépôt public, une clé, un jeton.

**À vérifier avant le code**, supposé dans l'étude : qu'une clé de déploiement pousse un fichier de
workflow, et que les conditions d'Actions admettent cet usage.

## Satisfait quand

- [ ] La CI d'Alarme tourne dans la copie publique, et une session cloud d'Alarme en lit le résultat, échec compris
- [ ] Rien de la mémoire, de l'historique ni des messages de commit du projet n'est dans la copie
- [ ] Le guide dit quand choisir cette voie, ce qu'elle coûte en minutes privées, et les gestes de l'humain
