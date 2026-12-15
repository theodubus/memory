<!-- socle: couche=backlog zone=publique -->
# T-0293 — La fin de tour refuse un dernier message dont la prose est surtout dans une autre langue que celle du projet

> statut : fait · origine : J-2026-12-14-S · besoin : B-0438 · lu : backlog@07bfc71c · ref : ce commit

Un commit. Où va la règle, et ses octets (D-0289) : aucun octet de
skill ni d'`AGENTS.md`, dont la section du socle dit déjà « en
français, même si l'outil relance en anglais » ; le refus de la fin de
tour la redit. Le jugement, dans le moteur : la prose du message, hors
des blocs de code, du code en ligne, des citations et des liens, et sa
langue par ses mots outils (`engine/socle/human.py`) ; le refus, dans
`exiger_recap` (`engine/socle/hooks.py`), tracé `langue` ; son défaut
injecté et son témoin sain dans `engine/socle/selftest.py`. Preuve vue
en session (ADR-0098) : le retour 5 de turtle_survival
(J-2026-12-14-A). La note de version.

## Fait quand

- [x] Des tests jouent la fin de tour sur un récap en anglais dans un projet français, et l'inverse : refusé, avec la demande de le redire dans la langue du projet ; le défaut injecté de `socle selftest` est attrapé
- [x] Les mêmes tests font passer un message dans la langue du projet, un message court, un message fait de code, de chemins et de citations ; le témoin sain de `socle selftest` passe
