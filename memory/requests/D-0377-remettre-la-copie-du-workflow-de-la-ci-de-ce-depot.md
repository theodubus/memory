<!-- socle: couche=demandes zone=publique -->
# D-0377 — Remettre la copie du workflow de la CI de ce dépôt à son gabarit, qui ne se lance plus deux fois par push

> date : 2026-12-24

## Décision demandée

Laisser l'agent remettre le fichier protégé `.github/workflows/socle.yml` de ce dépôt à ce que l'installeur du socle y pose
maintenant, pour que la CI ne s'y joue plus deux fois à chaque push.

## Contexte

**Le projet.** Ce dépôt, `memory`, fabrique le socle : les contrôles, les hooks et les règles qui encadrent un agent de code
dans tes projets (chess, turtle_survival, JustCook, Alarme).

**Le chantier.** Arrêter la CI en double, c'est-à-dire les vérifications que GitHub lançait deux fois sur le même commit, une
fois pour le push et une fois pour la pull request. Le 24 décembre, tu as accepté de l'arrêter, et de changer le test qui
l'exigeait. C'est fait dans le modèle du fichier que reçoivent tes projets ; ils l'auront avec la prochaine version du socle,
sans rien attendre de cette demande.

**La question.** Ce dépôt a sa propre copie de ce fichier. Elle est protégée : l'agent ne la change pas sans ta validation,
même pour la rendre identique au modèle qu'il vient de changer. Ton accord du 24 décembre portait sur le test, pas sur elle.

Deux passages changent dans la copie. Un commentaire de cinq lignes, dans l'en-tête, dit la règle. Et sous `push:`, la ligne
`branches-ignore: ["proto/**"]` devient `branches: ["main"]` : la CI se lance pour toute pull request, et au push sur la
branche principale seulement. Une branche sans pull request n'est plus vérifiée par GitHub avant d'en ouvrir une ; les contrôles
de l'agent, avant chaque commit et chaque push, y restent.

Le gain, vu ce 24 décembre sur la pull request 213 : un seul push a lancé six travaux au lieu de trois, et la fusion a attendu
vingt-six minutes. Ce dépôt est public, ses minutes sont gratuites : ici, c'est de l'attente, pas de l'argent.

## Éléments cités

- .github/workflows/socle.yml sha256:5f425fce78247c94
- T-0397@81389944 — la tâche qui remettra la copie, une fois ta réponse donnée

## Où regarder

- [Le modèle, à la version à approuver](https://github.com/theodubus/memory/blob/9dfa115f/engine/socle/templates/socle.yml) :
  l'en-tête, et le bloc `on:`, où l'installeur écrit `branches: ["main"]` à la place de `@@ENVOIS@@`.
- [Le fichier d'aujourd'hui](https://github.com/theodubus/memory/blob/9dfa115f/.github/workflows/socle.yml) : sa ligne
  `branches-ignore`, celle qui part.

## Options

- **Remettre la copie.** Effort : une commande de l'agent. Risque : faible, chaque pull request et chaque commit de la branche
  principale restent vérifiés. Réversible par un commit, sous une nouvelle validation.
- **La laisser.** Aucun effort. La CI de ce dépôt continue de se jouer deux fois, et l'état affiche à chaque démarrage que la
  copie diffère de son modèle.

## Conséquences

- Si tu valides : l'agent relance l'installeur, commite la copie, donne les mêmes déclencheurs au fichier jumeau qui lance la CI
  sous deux autres versions de Python, et vérifie sur la pull request qu'un push ne lance plus qu'une fois chaque CI.
- Si tu refuses : la copie reste telle quelle, et la tâche s'abandonne.
- Sans réponse : la copie et la tâche attendent, et rien d'autre n'est bloqué.

## Recommandation

Valider. Vérifié : l'empreinte ci-dessus est celle que l'installeur a posée ici, avant que l'agent ne remette le fichier à son
état d'avant ; des tests couvrent le nom de la branche principale, demandé à GitHub. Supposé, jusqu'à la première pull request
qui l'aura : que GitHub ne lance alors qu'une exécution par push, comme sa documentation le dit.

## Réponses possibles

- `valider` — l'agent remet la copie à son modèle et la commite
- `refuser` — la copie reste telle quelle
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
