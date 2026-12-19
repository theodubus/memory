<!-- socle: couche=decisions zone=publique -->
# ADR-0145 — Sous une politique qui permet la fusion à l'agent, la session qui reprend sur la branche d'une autre pousse la sienne à sa tête, avant tout commit, puis fusionne sa pull request

> statut : acceptée · date : 2026-12-19 · source : B-0468@ad7462b9, T-0316@51c56377, ADR-0129@c3827e0e, ADR-0126@5547db05 · lu : decisions@80a11eed

## Contexte

ADR-0129@c3827e0e fait fusionner à la session qui reprend la pull request
ouverte d'une autre session « si la politique et son outil le
permettent ». En session cloud, le seul outil est `gh api`, et le hook
avant outil n'y laisse fusionner que la pull request dont la tête est le
commit de tête du clone, poussé par lui (ADR-0126@5547db05). La session neuve n'a
rien poussé : la fusion est refusée, et l'étape suivante renvoie la
fusion à l'humain. Chez chess, sous une politique qui la permet à
l'agent, la pull request 405 est restée verte jusqu'à Théo, qui l'a
relevé « plusieurs fois » (B-0468, constat 22 de chess).

Deux voies laissent le hook tel quel. Chess a ouvert sa propre pull
request, qui porte les commits de l'autre, et l'a fusionnée : GitHub
tient alors l'autre pour fusionnée. Ou la session part sa branche de la
tête de l'autre et la pousse telle quelle, avant tout commit : le hook
avant push garde ce commit pour la référence poussée (`pushed.json`), le
clone l'a donc poussé, et la fusion par `gh api` de la pull request de
l'autre passe.

## Décision

La seconde voie. L'étape `autre-branche-fusion` de la garde, imprimée
quand la politique permet la fusion à l'agent, la dit : si la pull
request de l'autre est ouverte, CI verte sur sa tête, revue de son
dernier lot faite, aucune demande en attente sur son contenu, la session
part sa branche de celle de l'autre sur `origin`, la pousse telle quelle, avant tout
commit, puis fusionne cette pull request par l'outil GitHub de la
session, sinon par `gh api`, son champ `sha` la tête poussée ; puis
`git fetch --prune` et la garde relancée, qui trouve la passation sur la
branche par défaut. Sinon, l'étape suivante, inchangée : l'humain
fusionne. Le skill `socle-handoff` retire la condition de l'outil et
renvoie à l'étape.

Elle fusionne la pull request même qui a été relue et dont la CI a
tourné, sans en ouvrir une seconde ni attendre une CI de plus, et une
seule pull request reste ouverte. Ni le hook ni le choix des étapes ne
changent ; sans la politique, rien ne change.

## Conséquences

Sous la fusion par l'agent, une chaîne de sessions ne renvoie plus à
l'humain la fusion de la pull request d'avant. Le push de la branche de
la session sans commit nouveau passe par le hook avant push comme un
autre. Se défait en rendant à l'étape son texte d'avant, dans
`engine/socle/templates/handoff-steps.md` et son pendant anglais. ADR-0129
garde le reste de sa décision ; son point 1 se lit désormais par celle-ci.
