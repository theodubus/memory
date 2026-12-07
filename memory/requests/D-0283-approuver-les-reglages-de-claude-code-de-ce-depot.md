<!-- socle: couche=demandes zone=publique -->
# D-0283 — Approuver les réglages de Claude Code de ce dépôt à leur empreinte nouvelle, la clé de compactage que Théo y a posée ?

> date : 2026-12-07 · forme : séance

## Question posée

Approuves-tu `.claude/settings.json` à son empreinte nouvelle `sha256:d4ea4d162f3b5d87`, celle de ton commit ed8452d4 : la clé `modelSettings."claude-opus-5-5".autoCompactWindow = 1000000` ajoutée, les hooks intacts ? Ce fichier est protégé : le contrôle `protege.fichiers` refuse tout commit tant qu'une décision validée ne cite pas le fichier et cette empreinte, et `socle approve` se lance dans un terminal. Réponds `valider` (le fichier approuvé à cette empreinte, la pull request du lot se fusionne avec la clé) ou `refuser` (tu retires la clé, la preuve de T-0265 reste à trouver).
