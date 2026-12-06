<!-- socle: couche=backlog zone=publique -->
# L-0069 — Lot — le pilotage : la remise à zéro au coût d'un lot, l'après d'un lot neuf, la langue de travail, l'état sans lot et le jalon sans rien de prêt

> statut : fait · origine : J-2026-12-06-C · lu : backlog@dc2f165a · après : T-0256, T-0257, T-0260, T-0262, T-0245 · utilisation-début : 1 %, 65 % · ref : ce commit · utilisation-fin : 62 % @ 2026-12-06T17:30:00Z, 73 % @ 2026-12-08T20:00:00Z

Le pilotage de JA-0006 : ce qui dit à l'agent et à l'humain où en est le
travail et comment le mener. Le coût d'un lot à cheval sur deux fenêtres
de cinq heures (T-0256 : `socle start`, `socle close`, `FORMAT.md`, le
skill `socle-batch`) ; l'`après :` d'un lot neuf (T-0257, le même skill) ;
la langue de travail en tête de la section du socle d'`AGENTS.md`
(T-0260) ; l'état sans lot en cours (T-0245) et le prochain jalon sans
rien de prêt (T-0262), dans `socle state` et la feuille de route
(`engine/socle/memory.py`, `engine/socle/state.py`,
`engine/socle/roadmap.py`). Aucune ne doit changer de valeur attendue : celle qui en
changerait une s'arrête là et pose sa demande.

## Revues

### Passe 1 — 2026-12-06

Commits : 9bbf1e40..93d6c86d
- Bloquant : l'étape de la clôture du skill socle-batch ne faisait pas donner la remise à zéro, et un lot démarré avec elle puis clos sans elle gardait l'ancien calcul (corrigé, 23c507a4)
- Ouvre : rien
