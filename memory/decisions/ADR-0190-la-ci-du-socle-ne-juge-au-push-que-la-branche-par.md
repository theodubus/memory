<!-- socle: couche=decisions zone=publique -->
# ADR-0190 — La CI du socle ne juge au push que la branche par défaut, par le nom que donne l'origine, et les étiquettes (amende ADR-0055)

> statut : acceptée · date : 2026-12-24 · source : B-0524@f25f033e, D-0376@23d9dd81 · lu : decisions@3d304a06

## Contexte

Le workflow posé se lançait au push de toute branche, sauf jetable (ADR-0055@e49f4839), et pour toute pull request : une
branche qui a la sienne jouait deux fois la même CI sur le même commit. Vu chez Alarme, projet privé qui y a épuisé ses
minutes du mois de décembre, et chez turtle_survival (B-0524@f25f033e). Théo accepte de l'arrêter, et le changement du test
qui l'exigeait (D-0376@23d9dd81).

## Décision

1. **Au push, le workflow ne se lance que sur la branche par défaut et pour une étiquette.** La pull request juge le reste, une
   fois par push. Le point 2 d'ADR-0055 en est amendé : une branche jetable est écartée des envois comme toute autre branche.
2. **La branche par défaut y est écrite par son nom**, GitHub n'admettant pas d'expression sous `branches`. L'installeur le
   demande à l'origine (`git ls-remote --symref origin HEAD`) : le clone d'une session cloud n'a pas toujours `origin/HEAD`, et
   git y répond `main` dès qu'une branche de ce nom existe. Sans réponse : le nom du workflow en place, puis celui que lit git,
   s'il le tient de l'origine (`origin/HEAD`) ou si le projet n'en a pas, puis la branche d'un dépôt encore sans commit.
3. **Un nom inconnu ou seulement deviné ne s'écrit pas** : chaque push reste alors jugé, et l'installeur le dit. Un nom faux
   retirerait sa CI à la vraie branche par défaut, quand le doublon ne coûte que des minutes.
4. **Avec une copie publique, rien ne change** (ADR-0181@b3454be7) : son seul travail part au push.

Écartés : un travail sauté par une condition, que GitHub compte pour réussi et que la protection de la branche prendrait pour
une CI verte ; ne garder que le push, qui ne juge pas la fusion de la branche avec sa base ; laisser le workflow poser la
question à chaque exécution, qui coûte déjà la minute qu'on veut épargner.

Modèle de menace : celui de B-0524. Ce qui passe : un commit poussé sur une branche sans pull request, et, entre un changement
de nom de la branche par défaut et la mise à jour suivante, un push direct sur elle.

## Conséquences

Le fichier protégé change à la mise à jour, dans la demande qu'elle pose déjà. Une branche par défaut qui change de nom demande
de relancer l'installeur ; le guide le dit. Le workflow de ce dépôt, protégé lui aussi, ne suit qu'avec l'accord de Théo. Se
défait dans `installer.envois_juges`, et `tests/test_envois_juges.py`.
