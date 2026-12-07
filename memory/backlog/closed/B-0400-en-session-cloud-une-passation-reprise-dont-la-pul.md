<!-- socle: couche=backlog zone=publique -->
# B-0400 — En session cloud, une passation reprise dont la pull request ouverte est sur la branche d'une autre session n'a pas de voie dans socle-handoff

> statut : fait · origine : J-2026-11-29-AD · lu : backlog@f41e6361 · ref : J-2026-12-07-AE

La gêne 1 du compte rendu de la mise à jour de chess du 29 novembre
(`docs/fabrication/chess/mise-a-jour-2026-11-29.md`). La passation
attendait dans la pull request 328 de chess, sur la branche de la
session d'avant ; la session neuve, en session cloud, ne pousse que sur
la sienne. Le skill `socle-handoff` du produit lui dit à la fois que
son premier commit retire la passation, poussé aussitôt, et qu'elle
continue la pull request ouverte de sa branche, qui devient la sienne
(sections « La session neuve » et « La pull request ouverte ») : sur la
branche d'une autre session, elle ne peut faire ni l'un ni l'autre. Le
gabarit d'`AGENTS.md` dit de même : « partie d'une passation que sa
garde accepte, elle y continue ».

Chess s'en est tiré en fusionnant la pull request 328, sa CI verte (sa
politique y autorise l'agent), puis en retirant la passation sur sa
propre branche, partie de la branche par défaut ; la garde a ensuite
bien refusé une double reprise. L'atelier a pris la même voie le
26 novembre, sur la pull request #109 (J-2026-11-26-AV), sans que le
skill du produit l'apprenne.

Le cas revient à chaque reprise d'une passation en session cloud dont
la session d'avant n'a pas fusionné sa pull request : toujours sous la
politique par défaut, où l'agent ne fusionne pas, et sous la fusion par
l'agent quand la session d'avant s'est arrêtée avant sa CI. Sans voie
écrite, l'agent improvise, ou s'arrête pour demander, ce qui coûte un
aller-retour à l'humain.

Le 30 novembre, la revue de L-0065 le précise (J-2026-11-30-F) : dans
une session sans le serveur GitHub, la voie de chess et de l'atelier
ne passe plus par l'agent. La fusion par `gh api` (ADR-0126) n'est
permise que sur une tête que ce clone a poussée ; celle de la pull
request d'une autre session ne l'est pas, et le refus, « le pousser
d'abord », n'ouvre rien. La voie que le skill dira en tient compte :
l'humain fusionne, ou la session d'avant fusionne avant de passer la
main.

## Satisfait quand

- [x] le skill `socle-handoff` du produit, en français et en anglais, et la section du socle du gabarit d'`AGENTS.md`, disent ce que fait une session dont la garde accepte une passation portée par la pull request d'une branche où elle ne pousse pas, que la politique permette à l'agent de fusionner ou non
- [x] la voie qu'ils disent retire la passation au premier commit de la session et laisse une seule pull request ouverte
