<!-- socle: couche=decisions zone=publique -->
# ADR-0149 — Sous une politique qui permet la fusion à l'agent, la session qui reprend sur la branche d'une autre ouvre sa propre pull request, qui en porte les commits, et la fusionne

> statut : acceptée · date : 2026-12-20 · source : B-0468@9d671d08, T-0316@47e97c3a, D-0315@7f7336d2, ADR-0145@a4851ed5, L-0088@26f76da3, ADR-0129@c3827e0e, ADR-0126@5547db05 · lu : decisions@6838d138

## Contexte

ADR-0129@c3827e0e faisait fusionner à la session qui reprend sur la
branche d'une autre la pull request de celle-ci « si la politique et son
outil le permettent ». En session cloud, le hook n'en laisse jamais
passer la fusion par `gh api`, dont la tête n'est pas un commit que ce
clone a poussé (ADR-0126@5547db05) : l'étape suivante renvoyait la
fusion à l'humain, ce que chess a relevé plusieurs fois (B-0468). La
première voie de T-0316, pousser la branche de la session à la tête de
l'autre puis fusionner celle de l'autre, est rejetée par la revue de
L-0088@26f76da3 (ADR-0145@a4851ed5) : c'est le geste que le modèle de menace
d'ADR-0126 nomme comme l'infraction à « jamais celle d'une autre
session ». Théo choisit la voie (a) de chess (D-0315@7f7336d2).

## Décision

Sous une politique qui permet la fusion à l'agent, les deux étapes que
la garde imprime sur la branche d'une autre session
(`autre-branche-fusion`, `partir-de-la-reference`, dans
`engine/socle/templates/handoff-steps.md` et sa traduction) disent : la
session ne fusionne pas la pull request de l'autre ; elle part sa
branche de la référence, y retire la passation au premier commit,
poussé aussitôt, puis ouvre sa propre pull request, qui porte les
commits de l'autre, même si celle de l'autre est ouverte, et la fusionne
aux conditions de la fusion par l'agent : CI verte sur sa tête, revue du
dernier lot de l'autre faite, sinon la session la fait, aucune demande
en attente sur son contenu. GitHub tient alors l'autre pour fusionnée.
Le récap le dit, avec le lien des deux pull requests. Le skill
`socle-handoff` le redit.

Ni le hook, ni le choix des étapes, ni leurs clés et paramètres ne
changent ; la fusion par `gh api` reste celle de la seule pull request
dont la tête est le commit que ce clone a poussé. Sans la politique,
rien ne change : l'humain fusionne.

## Conséquences

Une chaîne de sessions sous la fusion par l'agent ne renvoie plus à
l'humain la fusion de la pull request d'avant. Deux pull requests
restent ouvertes le temps de la CI, et l'agent fusionne le travail d'une
autre session sans que l'humain l'ait relu, ce que Théo accepte
(D-0315@7f7336d2). ADR-0129 garde le reste de sa décision ; son point 1
se lit désormais par celle-ci. Se défait en rendant aux deux étapes, et
au paragraphe du skill, leur texte d'avant.
