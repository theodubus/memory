<!-- socle: couche=backlog zone=publique -->
# B-0456 — Une attente au premier plan, une boucle qui dort ou gh run watch, retient les messages de l'humain : rien ne la refuse, et les skills ne disent pas comment attendre

> statut : fait · origine : J-2026-12-16-E · priorité : haute · lu : backlog@61369264 · ref : ce commit

Le constat 7 de chess du 16 décembre (J-2026-12-16-E, `docs/fabrication/chess/retours-2026-12-16.md`) : pour
enchaîner l'étape suivante dans le même tour, l'agent écrit une boucle
d'attente au premier plan (`until … ; do sleep … ; done`, jusqu'à dix
minutes) sur une CI, un run ou un fichier ; un message de l'humain reste
en file tout ce temps. Chez chess, une demi-douzaine de boucles le
12 décembre, une consigne le même jour, puis huit boucles le 14 malgré
elle, dont quatre `for`. Théo, mot pour mot : « Actuellement la seule
tâche en cours est le wait du merge et pourtant si j'envoie un message il
se queue, on avait pas deja eu la discussion ou y'avait ce problème et ou
tu avais dit avoir fait quelque chose pour ne plus avoir ce blocage
inutile ? ». Les skills `socle-batch` et `socle-handoff` disent
d'attendre la CI sans dire comment. Une gêne que Théo nomme
(C-0036@1dd1e2aa) ; la preuve est vue en session (ADR-0098).

## Spécification

- Le hook `PreToolUse` refuse une commande shell lancée au premier plan
  qui attend : une boucle `while`, `until` ou `for` dont le corps dort
  (`sleep`) d'au moins 20 secondes écrites en nombre ; `gh run watch` ;
  `gh pr checks --watch`.
- Passent : la même commande en arrière-plan (`run_in_background`) ; une
  boucle de reprise courte, qui dort moins de 20 secondes ou d'un délai
  calculé (`sleep $d`) ; un `sleep` hors d'une boucle, que Claude Code
  juge déjà.
- Le refus dit de relancer la commande en arrière-plan, ou de suivre la
  condition par `Monitor`, et de rendre la main : le tour suivant vient
  de la notification.
- Les skills `socle-batch` (attendre la CI du commit poussé) et
  `socle-handoff`, en français et en anglais, disent d'attendre ainsi.

## Modèle de menace

Le garde-fou protège la disponibilité de l'agent pour l'humain : pendant
une attente au premier plan, un message de lui reste en file. Il arrête
une attente bornée par une condition externe (une CI, un run, un fichier)
écrite en boucle au premier plan, la forme vue chez chess, et les
attentes intégrées de `gh`. Il laisse passer une boucle de reprise
courte, et une attente écrite autrement (un script qui boucle, un outil
tiers) : l'agent qui chercherait à le contourner n'est pas le cas visé
(X1 de `docs/fabrication/but-et-tri.md`). Un refus à tort coûte un
appel : la commande se relance en arrière-plan.

## Satisfait quand

- [x] Une boucle qui dort d'au moins 20 secondes par tour, `gh run watch` ou `gh pr checks --watch`, lancée au premier plan, est refusée avec la manière d'attendre ; la même en arrière-plan, et une boucle de reprise courte, passent
- [x] Les skills `socle-batch` et `socle-handoff`, dans les deux langues, disent d'attendre en arrière-plan et de rendre la main
