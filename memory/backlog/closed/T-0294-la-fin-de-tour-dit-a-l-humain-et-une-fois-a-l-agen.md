<!-- socle: couche=backlog zone=publique -->
# T-0294 — La fin de tour dit, à l'humain et une fois à l'agent, quand le contexte rend un tour de travail plus coûteux qu'une session neuve

> statut : fait · origine : J-2026-12-14-S · besoin : B-0439 · lu : backlog@07bfc71c · ref : ce commit

Un commit. Où va chaque part, et ses octets (D-0289) :

- **Le calcul, dans le moteur** : C, le contexte du dernier appel de la
  conversation principale, et B, celui de son premier, lus dans la
  transcription que la fin de tour reçoit (`engine/socle/consumption.py`
  sait les lire) ; quand (C − B) × 40, un tour de travail au défaut de
  `socle-batch`, passe 5 millions de jetons, la fin de tour
  (`engine/socle/hooks.py`, `stop`) le dit à l'humain (`systemMessage`)
  et, une fois par session, à l'agent (un refus qui donne C et la règle) ;
  son défaut injecté et son témoin sain dans `engine/socle/selftest.py`.
  Preuve vue en session (ADR-0098) : le retour 6 de turtle_survival
  (J-2026-12-14-A).
- **La règle du skill** : `socle-batch`, « La consommation » : le
  critère vaut à la fin d'un lot comme au début d'un tour qui reprend un
  lot ouvert sur un message de l'humain : une soixantaine d'octets, contre
  5 de marge ; ils se dégagent dans le même skill, sans perdre de règle,
  sinon la demande de relever le plafond se pose.
- La note de version, les prompts de mise à jour.

## Fait quand

- [x] Le skill dit le critère au début de chaque tour qui reprend un lot ouvert sur un message de l'humain, comme à la fin d'un lot
- [x] Quand le contexte de la session rend un tour de travail plus coûteux qu'une session neuve, la fin de tour le dit, avec la taille du contexte, à l'humain comme à l'agent ; des tests le prouvent
