<!-- socle: couche=backlog zone=publique -->
# B-0447 — Une session cloud reste sans nom pendant son premier tour : elle ne se nomme qu'à la fin d'un tour, et un tour interrompu ne la nomme jamais

> statut : fait · origine : J-2026-12-15-C · lu : backlog@c398ca2f · ref : D-0294@f479ea77, ADR-0138@4d378b48, J-2026-12-15-L

Le 15 décembre, Théo interrompt la session après une vingtaine de
minutes de travail : elle s'appelle encore « Reprends ». `socle-resume`
fait nommer la session à la fin de chaque tour qui agit (ADR-0138), un
appel par tour ; un premier tour long reste sans nom tant qu'il dure,
et un tour que l'humain interrompt ne la nomme pas. Théo (D-0294) :
« Oui, je veux le nom de la session bien dès qu'on commence a
travailler ».

Ce qui reste à trancher avant la tâche (D-0289) : la place et les
octets. Une session qui reprend une passation peut recevoir de la garde
son nom ▶️ et l'étape qui le pose, sans octet de skill, comme T-0295 ;
une session qui ne reprend rien demande une phrase de `socle-resume`, à
qui il reste 2 octets de marge.

## Satisfait quand

- [x] Une session cloud porte son nom dès le premier tour où l'agent agit, avant la fin de ce tour, qu'elle reprenne une passation ou non ; la fin de chaque tour le met à jour comme avant
