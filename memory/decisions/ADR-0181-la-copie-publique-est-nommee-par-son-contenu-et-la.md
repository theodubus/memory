<!-- socle: couche=decisions zone=publique -->
# ADR-0181 — La copie publique est nommée par son contenu, et la CI d'un projet privé s'y partage en deux moitiés

> statut : acceptée · date : 2026-12-23 · source : D-0366@cbb13577, D-0370@915a5ef3, B-0518@84a09bc2 · lu : decisions@099e0680

## Contexte

Alarme reste privé, et sa CI tourne dans une copie publique de son code (D-0366@cbb13577), dont
l'agent lit le résultat sans jeton (D-0370@915a5ef3). La spécification
(`docs/fabrication/copie-publique-specification.md`) dit ce qui part et ce qui reste ; il restait
à choisir comment la copie se nomme, ce qui la retient, et ce qui évite de rejouer pour rien
vingt minutes de tests.

## Décision

1. **Une copie se nomme par son contenu.** Ses branches portent l'empreinte de l'arbre qui part,
   pas le commit privé que la spécification proposait : `ci/<arbre>` tant que les tests tournent,
   puis `green/<arbre>` ou `red/<arbre>`. L'agent recalcule cette empreinte dans son clone. Un push
   qui ne change que la mémoire, ou une fusion dont le contenu a déjà passé, a son verdict sans
   rien relancer. Le verdict se lit d'un `git ls-remote` ; le journal, au bout de la branche.
2. **Un seul travail privé**, au push : `socle ci --copy` joue les contrôles, jugés depuis la
   branche par défaut comme le ferait une pull request, puis pousse la copie. Un contrôle rouge ne
   la retient pas : l'agent a les deux verdicts d'un seul push. Seuls la retiennent une politique
   changée sans validation, une liste de termes raccourcie, un moteur altéré, une fuite ou une
   section fautive : ce qui déciderait à tort de ce qui devient public.
3. **L'auto-test se joue une fois par moteur** : la copie garde `selftest/<arbre du moteur>` une
   fois qu'il a passé. Le ménage retire toute branche de plus de quatorze jours, et le rejoue donc.
4. **Avec une copie déclarée, `prive.fuites` juge ce qui part, et rien d'autre** : un dossier
   privé peut nommer un client. Sans elle, ADR-0178@ecd404bf et ADR-0179@ae75f14a tiennent.
5. **L'installeur écrit la section** de la politique (`--public-copy`), un changement protégé que
   l'humain approuve dans la conversation : il n'a pas de fichier à éditer.

Écartés : le verdict dans un fichier, un aller-retour de plus à chaque lecture ; un travail privé
par moitié, que GitHub arrondirait chacun à la minute ; la copie avant les contrôles, qui publierait
une politique que personne n'a validée ; un filtre `git archive`, qui laisse partir ce qu'on oublie
d'exclure.

Modèle de menace : celui de la spécification. La liste est positive, les exclusions sont dans le
moteur, et tout ce qui part est relu avant de partir.

## Conséquences

Un moteur plus récent que celui du commit cherché ne retrouve pas son verdict : la commande le dit.
Un projet sans section `[public_copy]` ne voit rien changer. Restent supposés, jusqu'au premier
push d'Alarme : qu'une clé de déploiement pousse un fichier de workflow, et que GitHub admette cet
usage. Se défait en retirant la section, puis en relançant l'installeur ; la copie se supprime.
