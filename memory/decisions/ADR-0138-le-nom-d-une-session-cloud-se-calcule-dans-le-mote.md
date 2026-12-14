<!-- socle: couche=decisions zone=publique -->
# ADR-0138 — Le nom d'une session cloud se calcule dans le moteur et se pose à la fin de chaque tour qui agit ; le fuseau de l'humain, un réglage libre des garde-fous

> statut : acceptée · date : 2026-12-14 · source : B-0442@8d6bf462, T-0289@9b53f84f, D-0289@d16b6147, J-2026-12-14-S@936570af · lu : decisions@3e83a430

## Contexte

Parmi quelque 150 sessions de plusieurs dépôts, Théo ne retrouve plus
laquelle est laquelle : le nom d'une session programmée, fixé à sa
création, ne change plus, et celles qu'il ouvre s'appellent
« Reprends ». Chez chess, il a choisi le format
`<statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet>`, quatre statuts
qui disent ce qu'il doit faire (B-0442). Seule la plateforme renomme
une session (`set_session_title`), dans une session cloud ; les skills
qui en parleraient sont presque pleins, et D-0289 met ce qui se calcule
dans le moteur.

## Décision

Le moteur calcule le nom : `socle session-title <statut> [sujet]`
(module `sessions`). L'agent donne le statut, ce que lui seul sait à la
fin d'un tour (`running` quand un réveil, une CI ou un sous-agent fait
continuer le travail sans l'humain), et le sujet s'il ne prend pas
celui du lot ; le moteur donne le reste : l'heure du premier
enregistrement de la transcription de la session, le dépôt, le lot en
cours, sinon le dernier clos depuis le départ de la session, ou le
prochain pour une session programmée, et le sujet tiré de son titre.

L'heure se lit dans le fuseau de l'humain : `--tz`, sinon
`[sessions] timezone` des garde-fous, sinon celui de la machine, UTC
dans une session cloud. Le réglage est un affichage, qui ne garde rien :
le cliquet le tient pour libre, et l'agent l'écrit lui-même ; la
politique, que seul l'humain modifie, aurait fait de chaque projet un
geste de l'humain. Un nom que la base des fuseaux ne connaît pas est
refusé, plutôt qu'une heure fausse sans le dire.

Il se pose deux fois. À la création, la garde d'une passation programmée
en attente imprime `titre :`, le nom ⏳ à son heure de départ, que
`socle-handoff` passe à `create_session`. Ensuite, `socle-resume` fait
nommer la session à la fin de chaque tour qui agit : la commande au
premier, puis le même nom, son statut, son lot ou son sujet changés à
la main, un appel par tour au lieu de deux.

## Conséquences

Un tour qui agit, en session cloud, coûte un appel de plus. Sous un
autre agent, ou sans transcription, l'heure est celle du moment où la
commande tourne. Le format et les statuts vivent dans le module et
l'aide de la commande ; les changer ne touche aucun skill. Défaire :
retirer la phrase de `socle-resume` et le `titre` de la garde ; la
commande peut rester sans effet.
