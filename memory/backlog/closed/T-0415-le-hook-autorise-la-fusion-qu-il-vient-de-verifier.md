<!-- socle: couche=backlog zone=publique -->
# T-0415 — Le hook autorise la fusion qu'il vient de vérifier, CI verte comprise, et l'essai se fait en session programmée

> statut : fait · origine : J-2026-12-26-A · besoin : B-0544 · après : D-0385 · lu : backlog@c6045062 · ref : J-2026-12-26-H

Sous une politique qui permet la fusion, la commande de fusion directe déjà jugée (ADR-0126) reçoit « autorisé » quand GitHub dit
conclus et réussis tous les contrôles du commit ; un contrôle en cours, en échec ou illisible : le hook se tait, et Claude Code juge
comme aujourd'hui. Rien d'autre ne reçoit jamais « autorisé ». Le travail sous Python 3.14 de ce dépôt, que la fusion n'attend pas
(ADR-0124), est à régler dans la spécification.

À ne pas manquer : un « autorisé » vaut pour toute la commande du shell, pas pour la seule fusion qu'elle contient. Il ne se rend donc
que pour une commande qui n'est que cette fusion, sans autre commande, substitution ni redirection. Un commit sans aucun contrôle n'est
pas vert. La lecture de GitHub vient en dernier, comme pour la fusion automatique (ADR-0177), dans le délai du hook.

L'essai est la fusion même de la pull request de ce lot, dans la session programmée. Si Claude Code la refuse quand même, D-0385 dit de
tout retirer : aucune autre commande ne la tente, et la fusion revient à Théo.

Claude Code avait refusé que l'agent écrive ce code (J-2026-12-26-F) ; Théo a accepté cet appel le même jour (J-2026-12-26-G).

## Fait quand

- [x] Le modèle de menace est dans B-0544
- [x] Un test par condition : chacune manquante, le hook ne rend pas « autorisé », avec un défaut injecté et son témoin
- [x] L'essai d'une fusion en session programmée est au journal
