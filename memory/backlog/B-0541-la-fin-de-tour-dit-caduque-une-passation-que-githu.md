<!-- socle: couche=backlog zone=publique -->
# B-0541 — La fin de tour dit caduque une passation que GitHub a déjà fusionnée, et conseille à tort de la réécrire

> statut : ouvert · origine : J-2026-12-25-A · lu : backlog@1e8415b2

Vu le 25 décembre dans la session que la passation de L-0128 a ouverte (J-2026-12-25-A). Son conteneur, cloné après la fusion, gardait
une référence locale `origin/<branche>` posée sur `main`, alors que GitHub avait supprimé la branche. `caduque`
(`engine/socle/handoff.py`) a pris le commit de fusion pour un commit poussé après la passation : la fin de tour a conseillé de la
réécrire, ce qui aurait ajouté un commit et une passation sans objet. Après `git fetch --prune`, la garde l'a acceptée.

Rejoué dans un clone neuf de `main` : `git update-ref refs/remotes/origin/<branche> origin/main`, puis `alerte_caduque`, rend le même
message.

## Satisfait quand

- [ ] La fin de tour ne conseille plus de réécrire une passation que la branche par défaut porte déjà, quand rien n'a été poussé après
  elle
- [ ] Un commit vraiment poussé après elle, sans la réécrire, se dit toujours
