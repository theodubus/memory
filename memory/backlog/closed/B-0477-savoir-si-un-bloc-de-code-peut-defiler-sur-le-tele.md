<!-- socle: couche=backlog zone=publique -->
# B-0477 — Savoir si un bloc de code peut défiler sur le téléphone de Théo, plutôt que d'être coupé par le socle

> statut : fait · origine : J-2026-12-20-AD · ref : B-0471@ff2a4b8b, B-0470@d823e1ff, ADR-0147@63e3ca40, ADR-0151@ca898639, D-0318@f07a8144, J-2026-12-20-AB, C-0020@5cf320e9, C-0036@1dd1e2aa, D-0332 · lu : backlog@36ee709a

Théo, mot pour mot, le 20 décembre, dans la session d'avant, après
qu'elle lui a dit que le socle ne peut pas imposer le défilement à
l'application (J-2026-12-20-AB) : « Mais donc le défilement au final
sera possible ou non ? », puis « Mais c'est a tester dans la suite ça ou
la tel que le socle en memoire ou t'as juste abandonné le sujet ? ». Le
sujet avait été laissé sans entrée au backlog ni le récap qu'exige
C-0020@5cf320e9 avant un abandon ; c'est une gêne qu'il nomme
(C-0036@1dd1e2aa), et il préférait faire défiler (B-0470@d823e1ff).

L'essai : la session d'avant lui a donné trois blocs portant la même
ligne de 100 caractères, ouverts l'un par la clôture marquée `text`,
l'autre par une clôture sans langage, le troisième par une clôture
marquée `diff`. Sa réponse, mot pour mot : « Le bloc 3 défile ». Sur son
téléphone, le bloc marqué `diff` défile ; ceux marqués `text` ou sans
langage passent à la ligne, malgré son réglage « wrap long lines ». Il
n'a rien dit du bouton d'agrandissement d'un bloc.

La coupure à 34 caractères (D-0318@f07a8144, ADR-0151@ca898639) a été
choisie en croyant le défilement impossible. Ce qui en découle revient à
Théo, en question d'intention : le bloc de `socle roadmap --format
markdown` marqué `diff`, sans coupure, ou la coupure à 34 gardée ; puis,
avant le code, chaque test dont la valeur attendue change, nommé avec sa
valeur avant et après.

## Satisfait quand

- [x] Théo a dit si une forme de bloc, ou son agrandissement, défile sur son téléphone
- [x] La feuille de route collée dans la conversation suit sa réponse
