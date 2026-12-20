<!-- socle: couche=decisions zone=publique -->
# ADR-0150 — La branche à supprimer et le fichier que « Pour toi » nomment viennent avec leur lien, que le contrôle des liens de la fin de tour rappelle ; socle url --edit donne la page de modification

> statut : acceptée · date : 2026-12-20 · source : B-0472@010c33f1, B-0476@47f4b24a, T-0321@e369b0ea, T-0323@72cb9486, B-0112@5823faca, B-0311@6209c668, J-2026-12-20-F@241c0afa, J-2026-12-20-U@efbaf7d6, D-0322@f91c0eee, C-0041@f39ac7aa, C-0043@a4dcc23b, ADR-0144@a0c40dd6, ADR-0098@3081a5ed · lu : decisions@fd3a8910

## Contexte

Deux fois le 20 décembre, Théo a dû chercher lui-même ce que le récap
lui donnait à faire : deux branches à supprimer nommées sans la page des
branches (J-2026-12-20-F), puis la politique de l'atelier à régler,
nommée sans sa page de modification (J-2026-12-20-U). L'état imprime
déjà la page des branches sous chaque branche à supprimer (B-0112) ; le
lien se perd entre l'état et le récap. Les tâches T-0321 et T-0323
choisissent entre deux voies : la règle des liens de la section du socle
d'`AGENTS.md`, qui ne nomme ni la branche ni le fichier à modifier, ou le
contrôle des liens de la fin de tour (`links.problemes`), qui sait déjà
lire les branches que « Pour toi » donne à supprimer
(`branches_a_supprimer_citees`, B-0311).

La section du socle d'`AGENTS.md` fait 15 397 octets dans ce dépôt, sous
un plafond de 16 000 et une marge exigée de 600 par un test : trois
octets de jeu. L'étendre demande d'en retirer d'autres phrases, que des
tests affirment, ou de changer la marge, une valeur attendue. Une règle
lue au démarrage s'oublie de plus au moment d'écrire le récap : c'est le
défaut même que Théo relève, chez chess et ici.

## Décision

1. **Le contrôle des liens de la fin de tour le rappelle.** Dans la
   partie « Pour toi » du dernier message, deux constats nouveaux
   s'ajoutent aux liens morts : une branche donnée à supprimer sans la
   page des branches du dépôt (`<dépôt>/branches`), que le constat
   donne ; un fichier suivi du dépôt nommé sans une adresse qui porte
   son chemin, permalien ou page de modification. Ce sont des constats
   de liens : ils ne relancent pas le tour seuls, ils se disent à
   l'humain et reviennent à l'agent au premier appel d'outil suivant
   (ADR-0144).
2. **`socle url --edit <chemin>`** donne la page de modification d'un
   fichier, `<dépôt>/edit/<branche par défaut>/<chemin>`, celle où
   l'humain l'écrit sur GitHub ; un fichier absent de la branche par
   défaut distante ne la reçoit pas (elle mènerait à un 404) et la
   commande sort en erreur. Le constat d'un fichier le nomme.
3. **`AGENTS.md` ne change pas.** Sa règle des liens reste celle d'un
   fichier à lire et d'une pull request ; le contrôle couvre les deux
   cas nouveaux dans tout projet installé, que son agent ait lu la
   règle ou non.

Le hook de l'agent (`engine/socle/hooks.py`) ne change pas : seul
`engine/socle/links.py`, qu'il appelle déjà, gagne les deux constats
(ADR-0098). La preuve est double, les deux récaps du 20 décembre.

## Conséquences

Un projet installé reçoit, à la fin d'un tour dont « Pour toi » donne
une branche à supprimer ou un fichier sans lien, le lien qui manquait,
dit à l'humain et rendu à l'agent. Un fichier que « Pour toi » nomme
pour qu'on le lise demande aussi son lien : sur un téléphone, le chemin
seul ne mène pas au fichier de GitHub. Deux défauts injectés de plus
dans l'auto-test, `branche-sans-page` et `fichier-sans-lien`.

Pour défaire : retirer de `links.problemes` les deux constats et de
`cli.py` l'option `--edit`, avec leurs défauts injectés.
