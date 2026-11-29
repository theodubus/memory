<!-- socle: couche=backlog zone=publique -->
# T-0235 — Le prompt de mise à jour de chess demande le relevé critère par critère, mesuré par socle consumption

> statut : fait · origine : J-2026-11-29-E · besoin : B-0395 · lu : backlog@bf477fe2 · ref : ce commit

La section du relevé de `docs/fabrication/chess/prompt-mise-a-jour.md`,
écrite dans le lot de la mise à jour de chess, avec B-0394.

## Fait quand

- [x] le prompt demande, pour chacun des cinq critères de D-0249, sa mesure, sa valeur d'avant et son verdict
- [x] le prompt ne demande de constat que rattaché à un critère, les autres à la réserve
- [x] le prompt fait lancer socle consumption --session sur la séance mesurée
- [x] le prompt dit, pour chaque nature d'appel qui faisait les 37 % du 28 novembre (contrôles et rangement, appels autour d'un commit ou d'un push, réveils, skills chargés), qui la compte, socle consumption ou chess à la main, et fait lancer la commande aussi sur la séance du 28 si sa transcription existe encore (D-0253)
