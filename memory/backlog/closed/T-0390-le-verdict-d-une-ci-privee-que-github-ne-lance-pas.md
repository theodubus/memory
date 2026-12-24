<!-- socle: couche=backlog zone=publique -->
# T-0390 — Le verdict d'une CI privée que GitHub ne lance pas nomme le paiement refusé à côté des minutes épuisées

> statut : fait · origine : J-2026-12-24-A · besoin : B-0518 · lu : backlog@ffac9497 · ref : ce commit

Vu chez Alarme : GitHub y refuse de lancer la CI du dépôt privé, et son message nomme ensemble un paiement et un
plafond. `socle public-copy result` ne parlait que des minutes, et donnait leur retour au premier du mois, ce qui fait
attendre pour rien si un paiement a échoué.

## Fait quand

- [x] Le verdict nomme les deux causes et donne le lien de la page de facturation (`test_un_paiement_refuse_se_dit_aussi`)
- [x] Le guide dit que la copie part de la CI privée, et s'arrête avec elle
