<!-- socle: couche=decisions zone=publique -->
# ADR-0127 — L'installeur remplace un adaptateur adapté quand une demande validée cite son chemin et l'empreinte de l'adaptateur donné par --adapter

> statut : acceptée · date : 2026-11-30 · source : B-0410@84f4e59d, T-0250@c3136640, D-0261@014cb732, ADR-0052@1e39f204, ADR-0058@1f50e66a, ADR-0065@88e1a34b, ADR-0066@f6a28f9a, ADR-0077@1b7b9292, ADR-0098@3081a5ed, D-0189@95adb0f5 · lu : decisions@b6d804ce

## Contexte

Relancé sur un projet équipé avec `--adapter <fichier.toml>`, l'installeur
garde `.socle/adapter.toml`, que le projet a adapté (ADR-0052@1e39f204,
ADR-0066@f6a28f9a), et dit de « proposer le changement à l'humain par une
demande ». Rien ne fait ensuite le changement : l'agent n'écrit jamais un
fichier protégé, hors de sa remise à l'état du dernier commit
(ADR-0065@88e1a34b), et en session cloud l'humain n'a pas de terminal. Le
guide dit pourtant, section « Démarrer », que ce qui ne va pas se corrige
en relançant l'installeur avec les bonnes options. Dans turtle_survival,
la seule voie trouvée : l'humain supprime l'adaptateur sur GitHub, puis
l'agent relance l'installeur, la CI rouge entre les deux. Théo fait
corriger pendant la pause (D-0261@014cb732), en suggérant cette voie :
l'installeur qui remplace l'adaptateur principal quand une demande
validée cite l'empreinte du fichier donné par `--adapter`.

## Décision

1. *La voie.* Sur un projet où `.socle/adapter.toml` existe, relancé avec
   `--adapter <fichier.toml>` de son langage et d'un autre texte,
   l'installeur le remplace par ce texte quand une demande validée cite
   son chemin et l'empreinte du texte qu'il y écrira (`sha256:` et seize
   caractères, celle que `protege.fichiers` calcule). Le journal de
   l'installeur nomme la demande. Une copie d'un autre langage,
   `.socle/adapters/<nom>.toml`, garde sa voie d'avant : aucun projet n'a
   encore eu à en remplacer une, et un test fixe le message qui la dit.
2. *La validation qui compte* est celle que `protege.fichiers` accepterait
   pour ce chemin à cette empreinte, jugée comme à la fin de tour (l'arbre
   de travail contre la base de travail) : une validation de la plage, ou
   d'avant elle sous la règle de D-0189@95adb0f5. L'installeur et le
   contrôle la demandent à une même fonction : l'installeur remplace
   exactement quand le contrôle accepterait le fichier remplacé.
3. *Sans elle*, l'installeur garde le fichier, et sa ligne `!!` dit quoi
   demander : chaque fichier protégé que le remplacement changera, sur sa
   ligne, son chemin et son empreinte nouvelle (ADR-0058@1f50e66a) ;
   l'adaptateur, puis les workflows du socle (sa CI, son balayage) qui
   s'en génèrent, quand le remplacement les change, calculés comme le
   passage qui remplace les écrira. Puis relancer l'installeur avec le
   même `--adapter`. Le moteur doit rester le même entre les deux
   passages : relancé depuis le projet (`python3 .socle/socle install
   --target . --adapter <fichier.toml>`), il l'est.
4. *Rien d'autre ne change.* Le hook de l'agent (ADR-0098@3081a5ed : aucune
   preuve ne demande d'y toucher ; il laisse déjà passer l'installeur sur
   un projet équipé, dans son mode) ; `protege.fichiers`, qui juge les
   fichiers remplacés en fin de tour, au commit et en CI ; le conseil donné
   pour un essai, où aucune demande n'existe ; le verrou, qui consigne sous
   `[installed]` ce que le passage a changé (ADR-0077@1b7b9292).

## Modèle de menace

*Ce qui se protège.* L'adaptateur décide de ce que `verify` et la CI
lancent (compilation, tests, mutation) et des fichiers que les contrôles
jugent : un adaptateur affaibli, une commande de tests vide ou des motifs
qui ne désignent rien, éteint des garde-fous sans toucher à leur liste.

*Qui agit.* L'agent du projet, coopératif mais faillible, que le hook
arrête avant qu'il n'agisse et que les contrôles rattrapent ensuite ;
l'humain, qui valide dans la conversation, sans terminal en session cloud.

*Les menaces, et ce qui les arrête.*

- L'agent relance l'installeur avec `--adapter` sans décision de
  l'humain : l'installeur garde le fichier (point 3). Remplacé par une
  autre voie, une écriture fautive ou un installeur défaillant,
  `protege.fichiers` le refuse encore en fin de tour, au commit et en CI :
  la garde de l'installeur s'ajoute au contrôle, elle ne le remplace pas.
- L'humain valide un texte, l'agent en donne un autre : l'empreinte porte
  sur le texte exact écrit, et toute retouche la change ; le fichier se
  garde.
- Une demande en attente, refusée, ou renvoyée pour contexte
  insuffisant : seule une réponse qui valide compte, comme au contrôle.
- Une validation ancienne qui cite la même empreinte, l'adaptateur ayant
  changé depuis : la règle de D-0189 ne la compte que si une tâche
  ouverte la cite et que le fichier n'a pas bougé depuis sa demande, comme
  au contrôle.
- Une demande qui cite l'adaptateur sans le workflow qui en découle :
  l'adaptateur se remplace, sa garde ne portant que sur lui, et
  `protege.fichiers` refuse le workflow non cité. Le refus est fondé, et
  la ligne `!!` le prévient en listant tous les fichiers ; rien ne passe
  sans validation.
- Une réponse que l'agent forgerait : hors de ce modèle, comme pour tout
  fichier protégé ; les réponses sont protégées, et `socle answer` sans
  `--relayed` ni citation de l'humain est refusé.

*Le risque accepté.* L'humain valide une empreinte avant que le fichier
ne soit dans la pull request : il lit le texte nouveau dans le fichier
donné, que la demande lui donne à lire, commité avec elle, ou recopié. Le
guide le dit ; aucun contrôle ne l'exige.

## Conséquences

Un projet équipé change d'adaptateur en deux passages de l'installeur et
une réponse de l'humain, sans écriture d'un fichier protégé par l'agent ni
CI rouge entre deux gestes. Le guide (« Démarrer », et la mise à jour), la
ligne `!!` de l'installeur et une note de version le disent ; l'auto-test
injecte le remplacement sans demande validée, un test celui sous une
validation d'une autre empreinte, et le témoin de l'auto-test fait passer
en CI celui qu'une demande validée approuve. Une entrée que le verrou
garde sous `[installed]` pour un fichier que la demande couvre se garde
telle quelle : le verrou ne change pas. Pour
défaire : retirer la branche de l'installeur qui remplace ; le fichier se
garde alors à nouveau, et la voie de turtle_survival redevient la seule.
