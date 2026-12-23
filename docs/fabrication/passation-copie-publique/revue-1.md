# La revue de L-0120, passe 1, à corriger

Passation : ce dossier se retire au commit qui corrige les bloquants. Le relecteur (Opus 5.6, sans
contexte, 328 874 jetons, 49 outils, 15 minutes) a joué chaque cas sur deux dépôts locaux, avec la
classe `Base` de `tests/test_copie_publique.py`. Ses scripts ont disparu avec le conteneur : chaque
bloquant se rejoue d'abord en test. Le cinquième, un test instable, est déjà corrigé.

````text
BLOQUANTS

1. Une liste [public_copy] que personne n'a validée part quand même (public_copy.py, ce_qui_retient).
   La copie n'est retenue que si protege.fichiers rend une ERREUR dont le chemin est la politique. Joué, en
   élargissant paths à "prive/**" sans validation, puis `socle ci --copy` : prive/plan.md arrive dans ci/<arbre>,
   souvent aussi dans main de la copie, quand :
   a. la branche par défaut n'est ni main ni master (« trunk ») : BASE est vide hors d'elle, cli._base devine la
      branche au lieu de lire celle de l'événement (_branche_par_defaut_en_ci existe), base = HEAD, et TOUS les
      contrôles contre la base sont vides, code 0. Le plus grave : une régression, socle.yml prenait
      pull_request.base.sha ;
   b. l'installation est en cours (checks_ratchet.py, vers la ligne 492) : simple avertissement, code 0 ;
   c. la branche n'a pas d'ancêtre commun, donc pas de base : contrôle non exécuté, code 0 ;
   d. protege.fichiers plante : erreur sans chemin, code 1 mais parti ;
   e. [adoption] warn_only nomme protege.fichiers : avertissement, parti ;
   f. push suivant sur la branche par défaut, ou branche repartie d'un main rouge : l'écart est déjà dans la base.
   Témoin sain : avec main et une base juste, la copie est retenue.
   Remède conseillé, pas essayé : une preuve positive avant l'envoi. Une demande validée présente à HEAD cite
   .socle/policy.toml et son empreinte actuelle, quelle que soit la plage ; sinon rien ne part. Et donner à _base
   la branche par défaut de l'événement.

2. copie.fuites dit « ok » pour des fichiers qu'il n'a pas lus, et ils partent (public_copy.py, fuites).
   a. Un nom de fichier qui n'est pas en UTF-8 (lib/caf\xe9.txt, avec un terme privé et un jeton) : utils.git le
      décode avec errors="replace", lire_plusieurs rend None, la boucle passe, et _ecrire_arbre l'envoie sous un nom
      déformé. Remède : un fichier qui part et ne se lit pas est une fuite.
   b. Un fichier rangé dans .socle/engine/ (notes.md, socle/.env) : accompagne envoie tout le dossier du moteur, et
      fuites l'exempte en entier ; moteur.empreinte ne couvre que fingerprint.fichiers_moteur. Remède : n'exempter,
      et n'envoyer, que les fichiers de fichiers_moteur.

3. « CI VERTE, les tests ont passé » alors qu'aucun test n'a tourné (public_copy.py, eprouver ; verification.py,
   no_tests n'est qu'un avertissement). paths = ["calc.py"], tests/ oublié, calc.py cassé : run rend 0, result dit
   vert. Aucune CI ne lance plus ces tests, et ni files, ni copie.perimetre, ni le hook ne le disent.
   Remède : copie.perimetre et files signalent tout test désigné par un adaptateur (Projet.fichiers_de_tests) qui ne
   part pas ; dans la copie, « aucun test » est un échec si le projet en a.

4. La moitié privée ne lit que l'exécution la plus récente du commit (public_copy.py, moitie_privee, per_page=1).
   Un même commit a deux exécutions, main en échec et une branche repartie de lui en succès : result rend VERT.
   Remède : lire toutes les exécutions du commit et garder la pire, comme state._ligne_ci (B-0334).

5. (corrigé) Un test remplaçait time.sleep partout, dont se sert subprocess.run(timeout=…) : instable.

À PRENDRE AVEC, l'effet étant irréversible et la correction petite
- Un texte en UTF-16 part sans être relu : ses octets nuls le font prendre pour un binaire. Le décoder d'après sa
  marque ; au minimum, dire dans le modèle de menace et le guide qu'un binaire ne se relit pas.

ÉCARTÉS, avec leur remède quand il tient en un mot
- Travail annulé dans la file : result parle de minutes épuisées. Tester conclusion == "cancelled".
- Guide : pour arrêter, dire aussi de retirer le secret du dépôt privé ; le hook nomme quinze fichiers, puis compte.
- prive.fuites ne juge plus src/CLAUDE.md ni src/.claude/, même sans copie : le dire dans ADR-0181 ou la note.
- La spécification dit « refusé, pas ignoré » d'un motif qui couvre un CLAUDE.md de sous-dossier : il est ignoré.
- Un inconnu peut ajouter son propre workflow à sa pull request sur la copie : jeton en lecture seule, aucun secret.
- Section écrite « [public_copy] # commentaire » : politique_de_la_copie l'ajouterait en double.
- Le reste, conforme à un choix écrit : le skill socle-batch, l'adaptateur changé, la branche jetable, le nom du
  travail gardé, mutation.vivante sans actions: read.

ÉPROUVÉ SANS RIEN TROUVER
Liens symboliques, sous-modules, noms accentués et avec espaces ; commit sans parent, auteur et message fixes ; dépôt
public vide ou avec un README ; préparation ratée, travail annulé, épreuve remplacée, ménage ; les quatre gabarits, dans
les deux langues ; un projet sans copie, installé avant et après, identique ; le retrait de la copie ; l'empreinte de
l'arbre, la même en CI et dans le clone à moteur égal.
````

## Ce que l'orchestrateur y ajoute

- Le guide doit dire que la copie ne lance que les étapes de l'adaptateur : des tests qu'un autre workflow du
  projet lance restent dans le dépôt privé, et ses minutes. Alarme, en C++ sous l'adaptateur Python, est peut-être
  dans ce cas (B-0494) : son agent le vérifie à la mise en place (T-0386).
- Les remèdes 1 et 2 changent ce qui retient la copie : ADR-0181, son point 2, et la spécification suivent. La
  correction étant lourde, une seconde passe de revue, sur elle seule (`socle-review`, « Quand »).
