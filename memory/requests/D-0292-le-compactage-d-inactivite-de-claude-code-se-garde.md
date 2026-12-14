<!-- socle: couche=demandes zone=publique -->
# D-0292 — Le compactage d'inactivité de Claude Code se garde dans les projets : l'état du socle est réinjecté après lui

> date : 2026-12-14 · forme : séance

## Question posée

Le compactage d'inactivité de Claude Code (réglage idleCompaction, actif par défaut) : il compacte une conversation longue restée inactive, ou au retour dans une conversation dont le cache a expiré, avant le premier message. L'agent de chess confirme que l'état du socle est réinjecté après lui (hook SessionStart:compact, réussi, état juste). Ta décision : garder l'option (recommandé : aucun besoin ne s'ouvre, une note au journal dit que l'état est réinjecté), ou ouvrir dans JA-0006 le besoin de la couper dans les projets ?
