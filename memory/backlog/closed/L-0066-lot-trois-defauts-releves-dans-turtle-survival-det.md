<!-- socle: couche=backlog zone=publique -->
# L-0066 — Lot — trois défauts relevés dans turtle_survival : détection de Python, corps d'un test JavaScript, remplacement d'un adaptateur adapté (D-0261)

> statut : fait · origine : J-2026-11-30-K · après : L-0065, T-0248, T-0249, T-0250 · lu : backlog@b92ae05c · ref : D-0261, ce commit · utilisation-début : 1 %, 22 % · utilisation-fin : 63 %, 31 %

Les trois défauts que Théo fait corriger pendant la pause (D-0261),
relevés dans turtle_survival : chacun reproduit par un test qui échoue,
corrigé, avec sa note de version, française et anglaise. T-0248 et
T-0250 touchent l'installeur (`engine/socle/installer.py`), T-0249 le
lecteur de tests (`engine/socle/tests_reader.py`). T-0250 change un
garde-fou : sa spécification et son modèle de menace d'abord, son défaut
injecté, et une revue sans contexte pour le lot. Puis les prompts de
mise à jour de chess et de turtle_survival, et `MOTEUR_DE_CHESS`
(B-0368), au moteur que la mise à jour de chess du 30 novembre a reçu.

## Revues

### Passe 1 — 2026-11-30

Commits : 8336702f..7d0f2686

- Bloquant : le second passage récrivait le verrou sans les entrées `[installed]` de l'adaptateur et des workflows que la demande couvre ; corrigé, elles se gardent telles quelles
- Ouvre : rien
