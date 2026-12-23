<!-- socle: couche=backlog zone=publique -->
# L-0115 — Lot — la mémoire privée d'Alarme : la branche principale du dépôt privé à l'agent, et la conversion d'une mémoire existante

> statut : fait · origine : J-2026-12-23-E · après : T-0370, T-0371 · lu : backlog@b4ecf845 · utilisation-début : 36 % @ 2026-12-23T12:40:00Z, 17 % @ 2026-12-27T20:00:00Z · ref : ce commit · utilisation-fin : inconnue

Ce qui manque encore à Alarme pour rendre sa mémoire privée (D-0355), une fois L-0114
publié : l'agent pousse seul la branche principale du dépôt privé (D-0358), et une
commande convertit la mémoire qui existe (D-0359). Les deux touchent la mémoire privée
(`engine/socle/private.py`) et son skill : une seule relecture les juge. Le lot se
publie dès qu'il est prêt (D-0353).

## Revues

### Passe 1 — 2026-12-23

Commits : e68ecdcb..966cf085
- Bloquant : une validation périmée revaut une fois la conversion fusionnée, sa demande passant pour ajoutée par le commit de conversion
- Bloquant : depuis le clone privé, le hook ne cherche plus de fuite dans ce que `gh` publie vers le dépôt public
- Bloquant : une réponse dont la demande cite une entrée que la branche a changée avant de convertir est dite modifiée, sans issue
- Bloquant : le journal garde des mots de Théo entre « », que la conversion récrit en disant qu'aucun n'a changé
- Ouvre : rien

### Passe 2 — 2026-12-23

Commits : 966cf085..7f997216
- Bloquant : un ancien numéro cité entre guillemets ne se résolvait plus dans la mémoire convertie
- Bloquant : une réponse encore dite modifiée quand la branche clôt, avant de convertir, une entrée que la demande cite par son chemin
- Bloquant : un commit du dépôt privé refusé parce que son message cite `gh pr`
- Bloquant : le guide et les notes disaient les lignes citées inchangées, seuls leurs identifiants le sont
- Ouvre : rien
