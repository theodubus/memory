<!-- socle: couche=demandes zone=publique -->
# D-0338 — Revue de cap 22, suggestion 2 : B-0405 dans JA-0006, et le plafond des consignes à 32 000 octets

> date : 2026-12-21 · forme : séance

## Question posée

Revue de cap 22, suggestion 2, en deux points à valider ou refuser. 2a : sortir B-0405 de la réserve et le placer dans JA-0006 ; c'est le besoin que l'état prévienne qu'une couche bornée de la mémoire approche de son budget, avant qu'un fichier plein fasse refuser un commit. 2b : relever le plafond de memory/directives.md, le fichier des consignes de Théo, de 24 000 à 32 000 octets, la clé `budgets."memory/directives.md".max_bytes` de `.socle/guardrails.toml` ; il est à 417 octets de son plafond, et la prochaine consigne y serait probablement refusée.
