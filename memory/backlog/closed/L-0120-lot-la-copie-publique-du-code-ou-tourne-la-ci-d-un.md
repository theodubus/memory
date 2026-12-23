<!-- socle: couche=backlog zone=publique -->
# L-0120 — Lot — la copie publique du code, où tourne la CI d'un projet privé

> statut : fait · origine : J-2026-12-23-AO · après : T-0381, T-0382, T-0383, T-0384 · lu : backlog@55b05945 · utilisation-début : 32 % @ 2026-12-23T23:30:00Z, 89 % @ 2026-12-28T14:00:00Z · ref : ce commit · utilisation-fin : 20 % @ 2026-12-24T03:30:00Z, 3 % @ 2026-12-28T14:00:00Z

Les quatre tâches de B-0518, spécifiées dans `docs/fabrication/copie-publique-specification.md` : un module
nouveau, la CI que l'installeur pose, l'état et le guide se lisent ensemble. Une revue adversariale les juge :
ce qui part en public est une porte. L'essai sur Alarme vient après, à la version qui la publie.

## Revues

### Passe 1 — 2026-12-23

Commits : 340c1cb8..73898b57
- Bloquant : une liste de ce qui devient public que personne n'a validée part quand même, par six chemins
- Bloquant : la relecture dit « ok » pour des fichiers qu'elle n'a pas lus, et ils partent
- Bloquant : la CI se dit verte quand aucun test n'est dans la copie
- Bloquant : la moitié privée ne lit que l'exécution la plus récente du commit
- Bloquant : un test du lot échoue au hasard (corrigé)
- Ouvre : rien

### Passe 2 — 2026-12-23

Commits : 94415723..0251d158
- Bloquant : un terme privé retiré sans accord part encore, une version approuvée avant son arrivée passant pour l'accord (corrigé)
- Bloquant : un moteur altéré part sans être relu, une fois l'installeur relancé depuis le projet (corrigé)
- Bloquant : un test du lot se fige quand l'entrée standard reste ouverte (corrigé)
- Ouvre : rien
