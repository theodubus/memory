# Le prompt de la mise à jour du socle sur turtle_survival

> Sans objet depuis le 21 décembre 2026, comme son pendant de chess
> (`docs/fabrication/chess/prompt-mise-a-jour.md`), qui dit pourquoi.

À coller dans une session de turtle_survival, qui ne lit pas ce dépôt.
Le projet a été équipé du socle le 30 novembre, en adoption, avec un
adaptateur qui lui est propre (J-2026-11-30-A). Théo a dit à son agent
qu'il pouvait fusionner lui-même ses pull requests, et demande ce prompt
(D-0260, J-2026-11-30-G).

Il suit le prompt de chess (`docs/fabrication/chess/prompt-mise-a-jour.md`),
sans le relevé d'après, propre à chess. Le hook de l'agent ne lit pas la
conversation : la fusion par l'agent tient à la ligne `tools` de la
section `[irreversible]` de la politique du projet (ADR-0103), que seul
Théo écrit. Le prompt la fait vérifier, et dire si elle manque.

Le 30 novembre, turtle_survival a suivi ce prompt et reçu toutes les
notes jusqu'à `2026-11-30-a`, dans sa pull request 7 (J-2026-11-30-I).
Le lot L-0066 le récrit depuis (D-0261) : « Ce qui change » porte les
notes `2026-11-30-b` à `2026-11-30-d`, les trois défauts que
turtle_survival a relevés, et la mise à jour ferme ses besoins B-0019,
B-0020 et B-0021, que D-0261 dit fermés par elle. Le prompt dit aussi
qu'il ne vaut que pour la mise à jour : son agent en avait recopié des
phrases dans ses consignes durables (J-2026-11-30-I).

Le 7 décembre, le lot L-0076 le récrit pour la livraison de JA-0006
(B-0432, D-0284) : « Ce qui change » porte toutes les notes que
turtle_survival n'a pas reçues, de `2026-11-30-b` à `2026-12-07-p` ; les
trois premiers points restent ses trois défauts, le reste est rangé par
thème, une note sans geste pour lui en une phrase, aucune omise. Les
étapes de la mise à jour ne changent pas.

Le 8 décembre, turtle_survival a suivi ce prompt et reçu toutes les
notes jusqu'à `2026-12-07-p` (J-2026-12-08-C). Deux de ses gênes étaient
des fautes du prompt : il situait sa copie à `2026-11-30-a` quand elle
avait déjà `2026-11-30-d`, et faisait fermer B-0019, B-0020 et B-0021,
déjà fermés. Le 14 décembre, le lot L-0078 le récrit selon la règle de
`delegate-lot` (B-0435) : le prompt ne dit plus la copie en place, que
l'installeur dit à l'agent du projet sur sa ligne « mise à jour : moteur
… » ; chacun de ses points ne vaut que si l'installeur imprime l'une de
ses notes. « Ce qui change » porte les notes `2026-12-14-a` à
`2026-12-14-g` ; les lots suivants y ajoutent les leurs. Les étapes qui
vérifiaient et fermaient ses trois défauts en sortent. Le lot L-0079 y
ajoute `2026-12-14-h` à `2026-12-14-k`, les sessions cloud. Le lot
L-0080 y ajoute `2026-12-15-a` et `2026-12-15-b`, la fin de tour ; le
lot L-0081, `2026-12-15-c` et `2026-12-15-d`, le nom des sessions ; le lot L-0082 borne
la liste de `2026-12-15-d` aux dix sessions les plus récentes.

Le 15 décembre, le lot L-0083 le réduit (B-0450, ADR-0143) : le skill
`socle-update` du produit porte la marche à suivre, et l'installeur
imprime les notes. Le prompt fait lire le skill dans le clone du socle,
la mise à jour qui le pose ne le trouvant pas encore dans
turtle_survival, et ne garde que le supplément de l'atelier : ne pas
fusionner, et la forme du compte rendu. « Ce qui change » et les étapes
en sortent ; l'historique du fichier les garde.

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Supprime un /tmp/socle resté d'avant, puis clone le socle à jour : git clone --depth 1 https://github.com/theodubus/socle /tmp/socle. Lis ensuite /tmp/socle/socle/templates/skills/socle-update/SKILL.md, et suis-le : l'installeur posera ce skill dans le projet. Ce prompt, comme le précédent, ne vaut que pour cette mise à jour : n'en recopie rien dans tes consignes durables.

En plus du skill : ne fusionne pas cette pull request ; elle change des fichiers protégés, je la fusionne après avoir lu ton compte rendu.

Rends-moi compte selon le skill, et en plus : ce que l'installeur a dit de l'adaptateur, mot pour mot ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de python3 .socle/socle state avant et après (python3 .socle/socle state | wc -c, sous 9 500) ; si --protected a écrit toutes les lignes de la demande ; la durée de python3 .socle/socle ci ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si la ligne tools de la section [irreversible] de ta politique est encore commentée.
````
