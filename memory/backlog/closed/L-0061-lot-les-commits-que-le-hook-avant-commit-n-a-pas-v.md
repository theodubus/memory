<!-- socle: couche=backlog zone=publique -->
# L-0061 — Lot — les commits que le hook avant commit n'a pas vus passer : revert, cherry-pick, merge, rebase

> statut : fait · origine : J-2026-11-29-H · après : L-0060, T-0236, T-0237, T-0238 · lu : backlog@8e87c317 · utilisation-début : 2 %, 0 % · ref : ce commit · utilisation-fin : 44 %, 6 %

Le troisième des lots de JA-0006 que Théo fait mener avant la pause
(D-0247) : B-0387, par la voie A qu'ADR-0121 décide. Ses tâches touchent
les hooks git d'`engine/socle/hooks.py`, leurs tests
(`tests/test_hooks.py`), l'auto-test (`engine/socle/selftest.py`), le
guide et les notes de version : un même jugement, qui se relit ensemble.
Il change un garde-fou : revue adversariale.

## Revues

### Passe 1 — 2026-11-29

Commits : 23fbcbc1..dba23859

- Bloquant : `git rebase` lance prepare-commit-msg à chaque commit rejoué ; le rebase d'agent d'une branche de plusieurs commits était refusé au deuxième (second commit de la même commande) ; prepare-commit-msg ne juge plus rien pendant un rebase, que le push juge
- Ouvre : rien
