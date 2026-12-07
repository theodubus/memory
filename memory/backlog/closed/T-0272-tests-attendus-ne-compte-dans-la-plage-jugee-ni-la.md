<!-- socle: couche=backlog zone=publique -->
# T-0272 — tests.attendus ne compte, dans la plage jugée, ni la suppression ni le changement d'un test absent du point de départ de la branche

> statut : abandonné · origine : J-2026-12-07-R · besoin : B-0424 · lu : backlog@5e27eb5c · ref : D-0278

`attendus` (`engine/socle/checks_tests.py`) ne signale ni un test
supprimé ni une assertion changée quand ce test n'existe pas au point de
départ de la branche (`Contexte.depart`, `engine/socle/context.py`),
s'il diffère de la base de la plage ; ce que le point de départ contient
reste jugé comme avant. Le modèle de menace est celui de B-0424.

## Fait quand

- [ ] Un test : un test que la branche ajoute, pousse, puis retire ne fait pas refuser la plage qui part
- [ ] Un test : un test présent au point de départ que la plage supprime reste refusé sans validation
