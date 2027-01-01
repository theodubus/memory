<!-- socle: couche=backlog zone=publique -->
# T-0440 — Les fichiers que l'origine a déjà reçus de la même branche ne se disent plus nouveaux pour la copie publique

> statut : fait · origine : J-2027-01-01-A · besoin : B-0565 · lu : backlog@118634db · ref : ce commit

`_dire_la_copie_publique` (`engine/socle/hooks.py`) et `premiers_departs` (`engine/socle/public_copy.py`) : ce que la branche distante portait avant le push compte comme déjà parti, à côté
de la base, chacun lu avec la politique qu'il avait.

## Fait quand

- [x] deux push de suite, par le vrai hook : le premier nomme le fichier neuf, le second se tait ou ne nomme que le sien
- [x] une liste que le second push élargit se dit à ce push
- [x] un commit distant qui n'avait pas encore de copie ne fait rien taire
