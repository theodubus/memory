<!-- socle: couche=backlog zone=publique -->
# L-0064 — Lot — le prompt de la mise à jour de chess (T-0235, T-0243)

> statut : fait · origine : J-2026-11-29-AB · après : L-0063, T-0235, T-0243 · lu : backlog@dfc70941 · utilisation-début : 45 %, 17 % · ref : ce commit · utilisation-fin : 54 %, 18 %

Le sixième des lots de JA-0006 que Théo fait mener avant la pause
(D-0247) : le prompt de la mise à jour de chess, d'un coup
(C-0024@68f54ebf), qui porte déjà les notes de version de `2026-11-28-a`
à `2026-11-29-f`. Ses deux tâches écrivent la même section,
« Le relevé d'après », de `docs/fabrication/chess/prompt-mise-a-jour.md` :
le relevé qui dira si l'état est satisfaisant (C-0031@d3a29a9d).

- T-0235 (B-0395) : le relevé jugé critère par critère (D-0249, D-0250),
  mesuré par `socle consumption` (D-0251), qui dit qui compte chaque
  nature d'appel (D-0253).
- T-0243 (B-0394) : les appels que le socle a fait faire, listés un par
  un, avec ce que chacun a servi (D-0248).

Du texte seul, dans un document de l'atelier : l'orchestrateur
l'écrit, et relit lui-même son diff (`socle-review`). Le prompt ne se
donne à Théo que sur une CI où `tests/test_mise_a_jour_rejouee.py`
passe.
