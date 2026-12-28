<!-- socle: couche=backlog zone=publique -->
# T-0420 — Le récap dit la mise à jour disponible sur une ligne à elle, redite à chaque session jusqu'à ce que l'humain la lance ou l'écarte

> statut : fait · origine : J-2026-12-28-B · besoin : B-0548 · lu : backlog@e24fd2f9 · ref : ce commit

Une ligne à part en tête des dernières lignes du récap, avant « Pour toi : », qui garde son sens : ce qui revient à l'humain, jamais une
proposition. Elle se redit au récap de chaque session. Écartée par l'humain, l'agent le note où l'état le lit, et l'état se tait jusqu'à la
version suivante. ADR-0200 amende ADR-0164@11f56b39.

## Fait quand

- [x] un test lit la consigne de l'état dans les deux langues, et son silence une fois la version écartée
- [x] une version de plus, sortie ensuite, se redit
