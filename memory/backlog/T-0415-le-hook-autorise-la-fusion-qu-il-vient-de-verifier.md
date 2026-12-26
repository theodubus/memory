<!-- socle: couche=backlog zone=publique -->
# T-0415 — Le hook autorise la fusion qu'il vient de vérifier, CI verte comprise, et l'essai se fait en session programmée

> statut : ouvert · origine : J-2026-12-26-A · besoin : B-0544 · après : D-0385 · lu : backlog@c6045062

Sous une politique qui permet la fusion, la commande de fusion directe déjà jugée (ADR-0126) reçoit « autorisé » quand GitHub dit
conclus et réussis tous les contrôles du commit ; un contrôle en cours, en échec ou illisible : le hook se tait, et Claude Code juge
comme aujourd'hui. Rien d'autre ne reçoit jamais « autorisé ». Le travail sous Python 3.14 de ce dépôt, que la fusion n'attend pas
(ADR-0124), est à régler dans la spécification.

## Fait quand

- [ ] Le modèle de menace est dans B-0544
- [ ] Un test par condition : chacune manquante, le hook ne rend pas « autorisé », avec un défaut injecté et son témoin
- [ ] L'essai d'une fusion en session programmée est au journal
