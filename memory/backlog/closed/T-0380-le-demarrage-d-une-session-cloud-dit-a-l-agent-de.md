<!-- socle: couche=backlog zone=publique -->
# T-0380 — Le démarrage d'une session cloud dit à l'agent de la nommer avant tout, avec le nom tout prêt

> statut : fait · origine : J-2026-12-23-AM · besoin : B-0520 · lu : backlog@5cee7d3e · ref : ce commit

Une ligne du hook de démarrage, en tête de l'état (ADR-0180), avec la commande, l'outil et
l'identifiant de la session.

## Fait quand

- [x] À l'ouverture d'une session cloud, l'état dit de la nommer avec la première action, avec son identifiant
- [x] Reprise, compactée ou hors du cloud, il ne le dit pas
- [x] Les notes de version, française et anglaise, le disent
