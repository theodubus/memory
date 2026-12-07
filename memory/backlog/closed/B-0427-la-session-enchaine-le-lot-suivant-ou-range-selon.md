<!-- socle: couche=backlog zone=publique -->
# B-0427 — La session enchaîne le lot suivant ou range selon la taille de ce lot, et non sur un seuil fixe de 150 000 jetons de contexte

> statut : fait · origine : J-2026-12-07-I · lu : backlog@b8289642 · ref : D-0276, D-0210, C-0034, J-2026-12-07-AD

Théo l'a décidé le 7 décembre (D-0276), sur les mesures de la session de
la clôture de L-0071 (J-2026-12-07-I). Le skill `socle-batch` du produit,
en français et en anglais (sa ligne vers 114), le guide (`HELP.md` vers
313, `HELP.en.md` vers 299) et `docs/fabrication/organisation-proportionnee.md`
(vers 25) disent qu'à la fin d'un lot une session enchaîne le suivant
si sa conversation reste sous 150 000 jetons de contexte. Ce seuil
(D-0210) supposait qu'une session neuve repart d'environ 70 000 jetons ;
dans l'atelier, elle en a 84 000 à son premier appel, et 132 000 après
la reprise, ses skills chargés, avant son premier travail.

Le calcul de D-0210, refait sur ces mesures : changer de session épargne
(C − B) jetons relus à chacun des N appels du lot suivant (C le contexte
de la conversation, B celui d'une session neuve qui commence son
travail), et coûte la reprise et la passation, environ 5 millions de
jetons relus (2,7 mesurés pour la reprise, 2 à 3 estimés pour une
passation écrite avant la fusion). Le changement paie dès environ
165 000 jetons pour un lot de 150 appels, 180 000 pour 100, 230 000 pour
50. Reste à trancher dans le lot, spécification d'abord : comment
l'agent estime N avant le lot (son nombre de tâches, la revue
adversariale, les lots passés), et si B se mesure ou s'écrit.

## Satisfait quand

- [x] Le skill `socle-batch`, en français et en anglais, et le guide font enchaîner ou ranger une session selon la taille estimée du lot suivant, et non plus sur un seuil fixe de contexte
- [x] La règle dit comment l'agent mesure le contexte de sa conversation, d'une source à jour au moment de décider
