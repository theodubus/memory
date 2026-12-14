<!-- socle: couche=backlog zone=publique -->
# B-0438 — La fin de tour laisse passer un message écrit dans une autre langue que celle du projet

> statut : ouvert · origine : J-2026-12-14-A · lu : backlog@929a2f7e

Le retour 5 de turtle_survival du 14 décembre (J-2026-12-14-A) : la
section du socle veut les messages et les récaps dans la langue du
projet, « même si l'outil relance en anglais » ; un agent a écrit
plusieurs récaps en anglais, seules leurs lignes « Pour toi » et
« Ensuite » en français, et la fin de tour les a laissés passer. L'humain
l'a relevé. Les notifications, les retours des hooks et les résultats
des outils arrivent en anglais et entraînent l'agent.

Vérifié : `exiger_recap` (`engine/socle/hooks.py`) juge la présence des
deux lignes du récap, ses liens et la feuille de route, pas la langue du
reste.

Le jugement ne doit refuser à tort ni un message court, ni un message
fait surtout de code, de chemins ou de citations : il ne porte que sur
la prose, hors des blocs de code, du code en ligne et des citations, et
seulement au-delà d'un nombre de mots qui suffit à juger.

## Satisfait quand

- [ ] Un dernier message dont la prose est surtout dans une autre langue que celle du projet est refusé à la fin de tour, avec la demande de le redire dans la langue du projet
- [ ] Un message dans la langue du projet, ou trop court pour juger, ou fait surtout de code et de citations, passe comme avant
