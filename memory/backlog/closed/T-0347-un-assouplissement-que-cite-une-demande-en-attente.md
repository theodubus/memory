<!-- socle: couche=backlog zone=publique -->
# T-0347 — Un assouplissement que cite une demande en attente se commite et se pousse, la CI le refusant jusqu'à la réponse

> statut : fait · origine : J-2026-12-22-P · ref : D-0071@9b06b40c, ce commit · besoin : B-0497 · lu : backlog@54260f02

Le contrôle `cliquet.garde-fous` (`engine/socle/checks_ratchet.py`) reçoit
l'attente que `protege.fichiers` a déjà (`_en_attente`), sur la clé que la
demande cite. La décision qui l'écrit, le guide et la note de version,
française et anglaise.

## Fait quand

- [x] un test : une clé assouplie que cite une demande en attente, déjà poussée, passe au commit et au push avec un avertissement qui nomme la demande
- [x] un test : la CI la refuse tant que la réponse manque ; sans demande, ou si la branche par défaut n'exige pas la CI du socle, le push la refuse comme avant
- [x] son défaut injecté et son témoin sain, dans `engine/socle/selftest.py`
