<!-- socle: couche=backlog zone=publique -->
# T-0263 — verify --fast juge aussi les contrôles à base sur la plage depuis la branche distante, quand elle existe, comme le hook avant push

> statut : fait · origine : J-2026-12-05-A · besoin : B-0407 · lu : backlog@c68c35ac · ref : ce commit

`cmd_verify` (`engine/socle/cli.py`), quand la branche a une branche
distante qui diffère de la base, refait le passage des contrôles à base
que le hook avant push juge sur la plage qui part, depuis elle, et
dédoublonne comme lui ; le moins de code possible, partagé avec
`plage_poussee`. Vu aussi chez turtle_survival (retour 3) et chess
(retour 15), J-2026-12-05-A.

## Fait quand

- [x] Un test : une entrée de journal poussée sur la branche puis retouchée fait refuser `verify --fast`
