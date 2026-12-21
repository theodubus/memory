<!-- socle: couche=backlog zone=publique -->
# B-0448 — Le contrôle des valeurs de la doc redit à chaque commit et à chaque fin de tour les mêmes 38 avertissements sur d'anciens documents de l'atelier

> statut : ouvert · origine : J-2026-12-15-E · lu : backlog@93ab1a96 · réserve : constat de l'atelier seul, les projets n'ayant pas ces documents ; jusqu'aux relevés d'après la mise à jour des pilotes (D-0284), que Théo relance le 21 décembre (D-0337) · trié : L-0096

Vu pendant L-0080 : chaque commit et chaque fin de tour de l'atelier
imprime les mêmes 38 avertissements de `docs.valeurs`, des « 0.2.0 »
sans marqueur dans d'anciens relevés, retours, demandes et entrées
closes, quelque 6 Ko relus par l'agent à chaque fois, dans une session
qui paie chaque jeton de son contexte (ADR-0140). Rien n'y est à
corriger : ces documents datent une version passée.

## Satisfait quand

- [ ] Un commit ou une fin de tour de l'atelier ne redit pas les avertissements de documents datés que rien ne change
