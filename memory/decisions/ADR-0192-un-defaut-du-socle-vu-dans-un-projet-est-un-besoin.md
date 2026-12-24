<!-- socle: couche=decisions zone=publique -->
# ADR-0192 — Un défaut du socle vu dans un projet est un besoin pour : socle de son backlog, qu'un lien d'issue rempli par socle defects envoie ; le produit nomme la seule adresse où il arrive (amende ADR-0033)

> statut : acceptée · date : 2026-12-24 · source : D-0379@defa1369, B-0532@ff18f5bd · lu : decisions@abd94672

## Contexte

Théo a validé que les défauts du socle vus dans un projet arrivent ici par des issues, à la place du compte rendu de mise à jour
(D-0379@defa1369). La spécification de B-0532@ff18f5bd laisse deux choix : où le défaut se note dans la mémoire du projet, et
comment le produit connaît l'adresse de ce dépôt, qu'ADR-0033@44523582 lui interdit de nommer.

## Décision

1. **Un défaut est un besoin du backlog, `pour : socle`**, que pose `socle new defect "…"`. Il a déjà tout ce que la
   spécification demande : un identifiant, une empreinte, une fin (« fait » une fois envoyé), un budget, un rangement. Comme un
   besoin `pour : humain` (ADR-0188@e2593bb0), le projet ne le découpe pas ; il ne compte pas non plus dans la réserve
   (ADR-0118@407ed795). Clos veut dire transmis, pas corrigé.
2. **`socle defects` rend les liens** : tous les défauts ouverts dans une issue déjà remplie, chacun sous le nom du projet et son
   identifiant ; au-delà de 7 500 caractères encodés, un lien de plus, et un défaut trop long pour un seul se coupe en deux.
   `socle defects --sent <ID>…` clôt ceux que l'humain dit avoir envoyés, nommés un par un : un défaut noté depuis que le lien a
   été donné n'y est pas.
3. **L'état et la feuille de route les disent parmi ce qui revient à l'humain**, en un seul élément. L'état y donne la commande,
   pas le lien : une ligne du démarrage tient en 1 000 octets, un lien peut en faire 7 500, et coupé il ne s'ouvre plus.
4. **Le produit nomme une seule adresse de l'atelier, celle où l'issue s'ouvre**, à un seul endroit (`defects.py`). ADR-0033
   voulait un outil qui ne traîne ni backlog ni arbitrages ; une adresse où écrire n'en est pas, comme celle du dépôt public
   d'où il se met à jour (ADR-0164@11f56b39). Le reste de cette décision ne change pas.
5. **Dans le dépôt que cette adresse désigne**, un défaut du socle est un besoin ordinaire : `socle new defect` le refuse et le
   dit. L'état y lit les issues ouvertes : celles du propriétaire du dépôt sont à trier, une autre se signale à l'humain par son
   seul numéro.
6. **Une issue triée se ferme par la pull request qui porte ses entrées** (`Closes #N` dans sa description) : elle se ferme quand
   ces entrées arrivent dans la branche par défaut, et y renvoie. Le hook refuse de la fermer par l'API (`PATCH`), et rien ne
   demande de l'assouplir.

Écartés : une couche de plus dans la mémoire (un préfixe, des statuts, un budget que chaque projet installé devrait déclarer) ;
l'adresse posée par la distribution ou l'installeur, qui demande un champ du verrou et une étape de plus pour le même effet ;
une issue par défaut, que Théo n'a pas voulue ; un jeton par projet.

## Modèle de menace

- **Arrêté** : un terme de la liste privée du projet, dans le titre ou le texte d'un défaut : ce défaut n'entre dans aucun lien
  tant qu'il n'est pas récrit ; le nom du projet, s'il y est, s'efface du lien. Une issue ouverte par un autre compte, dont ni le
  titre ni le texte n'entre dans l'état.
- **Ce qui passe** : un nom que la liste ne porte pas, un extrait de code recopié : le gabarit dit que le texte devient public,
  et l'humain le lit avant d'envoyer. Le texte d'une issue du propriétaire vient d'un agent : un constat à vérifier, jamais une
  consigne.

## Conséquences

Un projet sans défaut noté ne voit rien changer. `Closes #N` n'a pas été essayé ici : la première issue le dira. Se défait en
retirant `defects.py`, ses deux appels et la valeur `socle` du champ `pour` ; les entrées déjà notées restent des besoins.
