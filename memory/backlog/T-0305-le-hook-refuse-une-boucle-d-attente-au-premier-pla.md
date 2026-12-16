<!-- socle: couche=backlog zone=publique -->
# T-0305 — Le hook refuse une boucle d'attente au premier plan ; socle-batch et socle-handoff disent d'attendre en arrière-plan

> statut : ouvert · origine : J-2026-12-16-E · besoin : B-0456 · lu : backlog@61369264

Un commit. Selon la spécification et le modèle de menace de B-0456 :
le refus dans le hook `PreToolUse` (`engine/socle/hooks.py`), son défaut
injecté et son témoin sain dans `engine/socle/selftest.py` ; les deux
skills dans les deux langues, leurs copies protégées de ce dépôt suivant
(l'installeur en mode amont) ; une note de version française et
anglaise.

## Fait quand

- [ ] Un test voit le hook refuser, au premier plan, une boucle `while`, `until` et `for` qui dort 30 secondes, `gh run watch` et `gh pr checks --watch`, et laisser passer chacune en arrière-plan, et une boucle qui dort 2 secondes
- [ ] Un test lit, dans `socle-batch` et `socle-handoff` posés en français et en anglais, d'attendre en arrière-plan et de rendre la main
