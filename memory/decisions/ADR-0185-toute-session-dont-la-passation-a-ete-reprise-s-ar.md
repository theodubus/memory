<!-- socle: couche=decisions zone=publique -->
# ADR-0185 — Toute session dont la passation a été reprise s'archive comme la dernière, à chaque rang de la chaîne et dans le balayage (complète ADR-0184)

> statut : acceptée · date : 2026-12-23 · validation : D-0374@24039fca · source : ADR-0184@79cec73b, B-0522@6174b85f, J-2026-12-23-AZ@42050004, J-2026-12-21-K@484b3e86 · lu : decisions@08490899

## Contexte

ADR-0184@79cec73b n'archive sans regarder `unpushed_work` que la session qui vient de passer la main. Sa raison, tout est
poussé avant la passation, vaut pour chaque session d'avant dont la passation a été reprise. Les deux sessions que ce signe
a fait garder en décembre l'étaient à tort, et l'une était la créatrice de la précédente (J-2026-12-21-K@484b3e86). Théo
retient l'extension (D-0374@24039fca).

## Décision

1. **Toute session dont une autre a retiré la passation s'archive comme la dernière**, dans la remontée de la chaîne et dans
   le balayage du projet. `git log --name-status` sur le fichier de la passation le dit : chaque commit y nomme sa session.
2. **Une session sans passation reprise garde ses conditions** : coupée en plein travail, son conteneur porte peut-être ce
   que rien d'autre n'a.
3. **Un travail que l'humain a demandé à la session depuis sa passation**, pas encore poussé, la retient aussi : ADR-0184
   ne le disait pas, et l'archiver le perdrait.

Écartés : faire calculer la liste au moteur, une étape et un paramètre de plus pour ce qu'une commande de git donne ;
fondre les trois étapes en une, que la revue proposait : leurs textes sont tenus par des tests, et la règle est la même.

## Conséquences

Il ne reste dans la liste de l'humain, après une reprise, que la session qui reprend et celles qui travaillent encore. Sous
un agent dont les commits ne nomment pas leur session, la commande ne dit rien, et les conditions d'avant valent. Se défait
dans `handoff-steps.md`, dans les deux langues.
