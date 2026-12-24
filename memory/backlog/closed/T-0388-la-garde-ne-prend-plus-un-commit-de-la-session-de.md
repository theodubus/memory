<!-- socle: couche=backlog zone=publique -->
# T-0388 — La garde ne prend plus un commit de la session de la passation pour celui d'une autre, et le dit à la session qui part

> statut : fait · origine : J-2026-12-23-AW · besoin : B-0523 · lu : backlog@d788ab6a · ref : ce commit

Dans `juger` et `_locale` de `engine/socle/handoff.py`. Deux pistes, à départager par leurs tests : quand le commit qui
porte la passation est celui de la session, et non un squash, ses ancêtres d'avant lui ne comptent pas ; ou la garde que
lance la session qui part demande de réécrire la passation si un commit de mémoire la suit. Note de version, française et
anglaise.

## Fait quand

- [x] Un test rejoue le cas de turtle_survival : passation écrite, commit de mémoire, commit de la passation, fusion par un commit de fusion, branche supprimée ; la garde accepte
- [x] Les tests du squash et du rebase qui portent la mémoire d'une autre session refusent toujours
