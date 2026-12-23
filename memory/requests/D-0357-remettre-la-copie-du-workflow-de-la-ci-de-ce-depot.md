<!-- socle: couche=demandes zone=publique -->
# D-0357 — Remettre la copie du workflow de la CI de ce dépôt à son gabarit, qui annule les exécutions qu'un push plus récent dépasse

> date : 2026-12-22

## Décision demandée

Laisser l'agent remettre le fichier protégé `.github/workflows/socle.yml` de ce
dépôt à ce que l'installeur du socle y pose maintenant.

## Contexte

**Le projet.** Ce dépôt, `memory`, fabrique le socle : les contrôles, les hooks
et les règles qui encadrent un agent de code dans tes projets (chess,
turtle_survival, JustCook, Alarme).

**Le chantier.** Alléger la CI, c'est-à-dire les vérifications que GitHub lance à
chaque push. Le 22 décembre, tu as retenu la suggestion de ne plus jouer dans un
projet l'auto-test du socle (l'essai qui injecte des défauts connus pour vérifier
que les contrôles les attrapent) à chaque push. C'est fait, avec un second
allègement : un push plus récent annule les exécutions du précédent. Tes projets
les reçoivent avec la version 0.3.2, sans rien attendre de cette demande.

**La question.** Ce dépôt a sa propre copie du fichier qui lance la CI. Elle est
protégée : l'agent ne la change pas sans ta validation, même pour la rendre
identique au modèle qu'il vient de changer.

Deux passages changent dans la copie. L'en-tête, un commentaire, dit quand
l'auto-test se joue. Et un bloc de trois lignes, `concurrency`, range les
exécutions par branche ou par pull request, et annule celle qu'un push plus
récent dépasse ; sur la branche principale, chaque commit a son propre rang, et
rien n'y est annulé. Ici, l'auto-test se joue toujours : ce dépôt fabrique le
moteur.

Le gain, vu le 22 décembre : deux push à une minute d'écart ont chacun fait
tourner cette CI onze minutes, alors que seule la seconde comptait.

## Éléments cités

- .github/workflows/socle.yml sha256:03122eee6aecae30
- T-0365@95f4f04a — la tâche qui remettra la copie, une fois ta réponse donnée

## Où regarder

- [Le modèle, à la version à approuver](https://github.com/theodubus/memory/blob/120eea89bf9b3cec3c20cbf175c85f88bf766f4a/engine/socle/templates/socle.yml) :
  l'en-tête, et le bloc `concurrency`.
- [Le fichier jumeau, qui porte déjà ce bloc](https://github.com/theodubus/memory/blob/120eea89bf9b3cec3c20cbf175c85f88bf766f4a/.github/workflows/python-versions.yml) :
  il lance la même CI sous deux autres versions de Python, et n'est pas protégé.

## Options

- **Remettre la copie.** Effort : une commande de l'agent. Risque : faible, une
  exécution annulée ne concerne qu'un commit déjà dépassé. Réversible par un
  commit, sous une nouvelle validation.
- **La laisser.** Aucun effort. La CI de ce dépôt continue d'empiler ses
  exécutions, et l'état affiche à chaque démarrage que la copie diffère.

## Conséquences

- Si tu valides : l'agent relance l'installeur, commite la copie, et la livre
  avec le lot en cours à ce moment.
- Si tu refuses : la copie reste telle quelle, la tâche s'abandonne.
- Sans réponse : la copie et la tâche attendent, et rien d'autre n'est bloqué ; la
  0.3.2 sort quand même.

## Recommandation

Valider. Vérifié : un test exige le même bloc dans le modèle français, le modèle
anglais et le fichier jumeau ; l'empreinte ci-dessus est celle que l'installeur
calcule. Supposé : que GitHub annule comme sa documentation le dit, lue par une
recherche et non à la source ; le fichier jumeau le montrera d'abord.

## Réponses possibles

- `valider` — l'agent remet la copie à son modèle et la commite
- `refuser` — la copie reste telle quelle
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
