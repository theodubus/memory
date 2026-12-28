<!-- socle: couche=decisions zone=publique -->
# ADR-0200 — Une mise à jour du socle qui vaut la peine se dit dans chaque récap, sur sa propre ligne, jusqu'à ce que l'humain la lance ou l'écarte (amende ADR-0164)

> statut : acceptée · date : 2026-12-28 · source : B-0548@aa269bc5, T-0420@49b87149, ADR-0164@11f56b39 · lu : decisions@c17dc4fe

## Contexte

L'état d'un projet en retard faisait dire la version nouvelle une fois par session, sous « Ensuite : ». Chez turtle_survival, l'agent
l'a dite dans un message d'attente, que le récap suivant a remplacé : l'humain ne l'a pas vue (issue 233, B-0548@aa269bc5). Rien ne
gardait non plus sa réponse, et ADR-0164@11f56b39 avait écarté tout réglage pour taire la ligne, que personne ne demandait.

## Décision

1. **La ligne se dit dans chaque récap**, seule, juste avant « Pour toi : », avec la phrase qui lance la mise à jour. L'agent ne sait pas
   lequel de ses récaps sera le dernier que l'humain lit : une fois par session ne suffit pas. « Pour toi : » garde son sens, ce qui
   revient à l'humain, jamais une proposition qu'il peut ignorer.
2. **L'humain l'écarte d'un mot.** L'agent consigne sa parole au journal, le champ `version-écartée` (`version-dismissed`) sur la ligne de
   métadonnées de l'entrée. L'état lit la plus haute, et se tait tant qu'aucune version publiée ne la dépasse.
3. **Une version de plus se redit**, une version de corrections comprise : l'humain a pu écarter la précédente pour un défaut qu'elle
   corrige.

Écartés : un fichier de réglage ou une commande de plus, le journal portant déjà la parole de l'humain et ses champs ; une ligne au
chantier actif, qui se réécrit et la perdrait ; la fin de tour qui exigerait la ligne, une requête au réseau à chaque tour pour une mise
à jour qui peut s'ignorer.

## Conséquences

Une ligne de plus dans chaque récap d'un projet en retard, jusqu'à la réponse de l'humain. L'état lit la mémoire avant le retard : il la
lisait déjà. Se défait en rendant le texte d'avant à `versions.retard`, et en retirant `versions.ecartee` et son champ.
