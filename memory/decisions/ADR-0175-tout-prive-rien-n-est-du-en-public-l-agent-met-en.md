<!-- socle: couche=decisions zone=publique -->
# ADR-0175 — Tout privé, rien de la mémoire n'est dû en public ; un lot privé se relit avec ses entrées ; l'agent met tout en place, sauf la clé

> statut : remplacée · date : 2026-12-23 · source : B-0515@78bd9dec, D-0360@c1b6a2b8, J-2026-12-23-N@d7f27fa3 · lu : decisions@bbed2e83 · remplacée-par : ADR-0178

## Contexte

Une journée de travail jouée dans un projet dont les six couches sont privées
(J-2026-12-23-N@d7f27fa3) : la fin de tour y refusait tout changement de code, la revue
n'y avait pas de critères, deux sessions y prenaient le même numéro, et des fichiers
vides restaient dus en public. Théo laisse à l'agent toute la mise en place, sauf la clé
(D-0360@c1b6a2b8). La spécification et le modèle de menace sont dans B-0515@78bd9dec.

## Décision

1. **La politique dit si un projet est tout privé** : elle nomme les six couches. Rien
   d'autre ne le marque, et rien n'est alors dû, ni posé, en public. Les deux fichiers
   d'une ligne qu'y laisse la conversion (ADR-0173@2117918e) disent à un lecteur du dépôt
   public où est la mémoire ; ils se retirent librement, et ne passent plus pour le
   chantier actif.
2. **C'est le lot qui décide du dossier.** Un lot privé donne ses entrées privées à son
   relecteur, qui lit déjà le dépôt ; un lot public n'en donne aucune, même s'il en
   touche.
3. **Une entrée privée se compare à elle-même**, et non par les fichiers que git dit
   changés : le dépôt public ne voit pas changer le dépôt privé. De même pour la fin de
   tour, qui regarde le dépôt privé et son verrou.
4. **Une branche privée porte le nom de la publique**, et reçoit ce qu'elle reçoit : à la
   fusion de la branche par défaut, le commit du verrou d'en face, puis le verrou avance.
   Une procédure du skill, pas une commande : git la fait en trois lignes, et l'ajout seul
   refuse déjà une fusion qui n'en garderait qu'un côté.
5. **Une commande de plus pour l'agent, `socle private setup`**, plutôt que
   `private install` ouverte à l'agent : celle-ci crée la clé, et reste à l'humain. La
   politique ne change que par l'installeur, sous une demande validée.

## Conséquences

Le hook avant commit ne voit pas un numéro pris deux fois, public ou privé : il juge un
arbre, dont git ne dit pas le point de divergence. La fin de tour et la CI le voient. Se
défait en rendant à `tout_prive` la valeur fausse, et en retirant `private setup`.
