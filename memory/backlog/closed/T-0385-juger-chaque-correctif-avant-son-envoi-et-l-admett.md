<!-- socle: couche=backlog zone=publique -->
# T-0385 — Juger chaque correctif avant son envoi, et l'admettre par une demande quelle que soit la raison du refus

> statut : fait · origine : J-2026-12-23-AP · besoin : B-0521 · lu : backlog@55b05945 · ref : ce commit

Selon ADR-0182 : le hook avant push rejoue les correctifs qui partent, chacun une fois, sous un délai ;
`tests.regression` donne à chaque refus l'issue qui lui reste, et l'admet sur une demande validée.

## Fait quand

- [x] Pas encore poussé, le refus dit de refaire le commit ; poussé, il dit la demande ; admis, il avertit : un test par cas et par faute
- [x] Le hook avant push refuse un correctif sans preuve, et le laisse partir au second push
- [x] Un correctif juste part sans rien dire de plus ; l'outil absent ou trop lent ne bloque pas sans issue
- [x] Le défaut injecté et ses deux témoins passent
- [x] Les notes de version et le guide le disent, sous « À venir »
