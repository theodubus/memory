<!-- socle: couche=backlog zone=publique -->
# B-0455 — Pendant l'attente d'une demande des fichiers protégés, chaque commit et chaque push impriment une ligne par fichier en attente, sous lesquelles le vrai refus se cherche

> statut : fait · origine : J-2026-12-16-B · lu : backlog@bc484cfa · ref : ce commit

Relevé par chess à sa mise à jour du 16 décembre (J-2026-12-16-B) :
entre le push des fichiers protégés et la réponse de l'humain à leur
demande, chaque commit et chaque push imprimaient 41 lignes
« modification en attente de D-0082 », une par fichier
(`checks_ratchet.py`, `protege.fichiers`), sous lesquelles l'agent
cherchait le refus qui l'arrêtait. Chaque mise à jour du socle change
une quarantaine de fichiers protégés : la gêne revient à chaque mise à
jour de chaque projet, que C-0030@4d07d603 veut facile une fois le socle
stable.

Les fichiers en attente d'une même demande se disent en une ligne,
leur nombre et la demande ; leur liste reste dans la demande, que
`--protected` écrit.

## Satisfait quand

- [x] Pendant l'attente d'une demande des fichiers protégés, un commit ou un push dit en une ligne les fichiers en attente de cette demande, leur nombre et la demande, et un autre refus reste lisible
