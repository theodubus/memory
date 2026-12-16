<!-- socle: couche=backlog zone=publique -->
# L-0085 — Lot — les contrôles des retours des pilotes : l'attente au premier plan, les étiquettes cite/*, les fichiers protégés en attente

> statut : fait · origine : J-2026-12-16-E · après : T-0305, T-0301, T-0304 · lu : backlog@61369264 · utilisation-début : 45 % @ 2026-12-16T22:20:00Z, 75 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 81 % @ 2026-12-16T22:20:00Z, 79 % @ 2026-12-21T02:00:00Z

Trois tâches de JA-0006 sur des contrôles : le refus d'une attente au
premier plan dans le hook de l'agent (T-0305, B-0456, priorité haute,
une gêne de Théo), la récupération des étiquettes `cite/*` par
`memoire.references` (T-0301) et les lignes de `protege.fichiers` en
attente (T-0304). Deux garde-fous, chacun avec son modèle de menace :
la revue adversariale. T-0304 ne change aucune valeur attendue s'il
garde telles quelles les lignes des modifications validées, seules lues
par un test (`tests/test_reponse_avant_le_lot.py`).

## Revues

### Passe 1 — 2026-12-16

Commits : 19fc75ca..cc252863
- Bloquant : sous `fetch.prune`, le fetch des étiquettes `cite/*` de T-0301 supprimait une étiquette locale pas encore poussée, et le commit qu'elle seule gardait ; corrigé par `--no-prune`, son test échouant sur la tête relue.
- Ouvre : rien
