<!-- socle: couche=backlog zone=publique -->
# T-0255 — socle-resume retire les réveils d'un tour qui finit en attendant l'humain sans lot en cours, et laisse désactiver ceux d'une session archivée du même dépôt

> statut : fait · origine : J-2026-12-05-A · besoin : B-0416 · lu : backlog@c68c35ac · ref : ce commit

Le gabarit de `socle-resume`, français et anglais, et ce qui le
redit dans `socle-handoff` et `socle-batch` : les réveils retirés à la
fin d'un tour qui attend l'humain sans lot en cours, réarmés au tour
suivant qui agit ; ceux d'une session archivée du même dépôt désactivés
sans demander, le récap le disant. Une décision le consigne.

## Fait quand

- [x] Les tests du texte des skills affirment les deux règles, en français et en anglais
