# Le retour d'Alarme sur la mémoire privée, le 22 décembre 2026

Théo rend Alarme public : un dépôt neuf reprend son code sans l'historique, et
sa mémoire devient privée. Il a demandé au dépôt Alarme les gênes qu'il y voit,
et collé sa réponse dans la conversation de l'atelier (J-2026-12-22-AT). Une
première version, lue dans le code sans essai, est remplacée par celle-ci. Le
texte est celui d'Alarme, tel quel, dans un bloc : ses chemins et ses
identifiants sont ceux d'Alarme.

````text
Mémoire privée, mode compagnon : retour du premier projet qui l'essaie. Moteur 0.3.0 ; les fichiers en cause sont
identiques dans la 0.3.1 publiée. Répété sur une copie jetable avec deux dépôts locaux : 170 fichiers de mémoire, 30
demandes répondues, tout en privé (requests = true, layers = les six couches). Tout ce qui suit a été vu, sauf mention.

BLOQUANTS
1. memoire.lectures ne lit pas la base privée. lectures() compare à ctx.memoire_base et ctx.lire_base, publiques : chaque
   citation ID@empreinte d'un fichier privé est rejugée comme neuve à chaque contrôle. Jour 1, le journal cite une tâche ;
   jour 2, cette tâche gagne une phrase ; la citation du jour 1 est refusée, dans un journal en ajout seul : aucune issue. Chez
   nous, 273 refus à chaque CI. _consignes_citees a déjà la bonne base (memoire_privee_a).
2. Les validations privées sont mal lues, car requests.toutes(racine, rev) ne lit que le public dès qu'on lui donne une
   révision.
   a. Le hook avant push juge un commit : il ne voit aucune validation privée, et refuse un fichier protégé que l'humain a
      approuvé. Toute mise à jour du socle serait bloquée.
   b. validations_ajoutees() croit chaque validation privée ajoutée dans la plage : une vieille, fusionnée, en couvre de
      nouveau une. Même scénario, même demande : refusé en public, accepté en privé. C'est un trou de garde-fou.
   En attendant, ces demandes-là peuvent se poser avec --public.
3. Une mémoire existante ne devient pas privée d'un geste. private move va entrée par entrée, change le numéro, refuse les
   demandes et les consignes. Ce qui a marché ici, par un script : un P devant chaque identifiant, numéro gardé, zone=privee,
   commit: de l'ancien dépôt en texte, et l'empreinte de chaque réponse recalculée, puisque la demande cite des identifiants.
   Attendu : une commande du moteur qui fait cela, les mots de l'humain intacts.
4. En session cloud, rien ne récupère le dépôt privé. L'état le dit indisponible, sans adresse ni commande (l'adresse n'est
   écrite nulle part en public), et ajoute « ce qui revient à l'humain : rien » ; verify dit TOUT PASSE. private recover exige
   la clé de déploiement. Un git clone à la main suffit ensuite : consignes, chantier et décisions reviennent. Attendu :
   l'adresse dans la politique ou le verrou, le clone tenté au démarrage avec l'accès git de la session, sinon les étapes.
5. Rien ne vérifie que le commit privé désigné par le verrou est poussé, et le skill ne dit jamais de le pousser. Le push
   public passe, la CI échoue (« récupération impossible, étape git checkout »), et le conteneur recyclé emporte la mémoire.
   Attendu : le hook avant push refuse tant que ce commit n'est pas sur le dépôt privé distant.

IMPORTANTS
6. socle review --batch sur un lot privé : « aucun lot de ce nom au backlog public » ; les tâches privées manquent au dossier,
   donc la revue n'a pas de critères. socle direction : plantage (git ls-tree dans le dépôt public d'un commit du dépôt privé).
7. Deux sessions prennent les mêmes identifiants privés (la même entrée de journal, le même besoin) : pris_ailleurs ne lit que
   les branches publiques. Le second push privé est rejeté, puis le journal est en conflit. Aucune règle ne dit quelle
   branche du dépôt privé suit quelle branche publique.
8. show --index backlog donne e3b0c442, l'empreinte du texte vide : l'index du dernier commit ignore le privé. « lu :
   backlog@e3b0c442 » est donc toujours valable, et ne prouve rien.
9. Le hook refuse « git -C memory/private push origin main », mais laisse passer « push origin HEAD » et « cd memory/private
   && git push », vers la même branche ; de même « gh repo create » est refusé, « gh api user/repos » passe. Qui pousse la
   branche par défaut du dépôt privé ? Sans cette règle, l'agent ne peut pas tenir sa mémoire.
10. private install est réservé à l'humain, qui n'a pas toujours un ordinateur. L'agent sait déjà cloner, commiter et poser le
    verrou ; seule la clé revient à l'humain : ssh-keygen, puis trois collages sur GitHub. Essayé avec un serveur SSH local et
    une clé en lecture seule : private recover marche. Autre impasse du départ : le premier commit d'un dépôt qu'on vient
    d'équiper est refusé à l'agent, ses hooks n'étant pas chargés dans la session qui les a posés (vu d'une autre session).

MINEURS
11. layers remplace requests : « requests = true » avec des layers qui ne nomment pas « demandes » les laisse publiques, sans
    un mot (lu dans couches_privees, pas essayé). Et sans réglage, consignes et demandes, les plus personnelles, sont publiques.
12. Tout en privé, memory/canonical.md et memory/active.md restent exigés en public. Le gabarit posé par l'installeur fait
    alors échouer docs.copie (même paragraphe dans les deux zones), et les deux chantiers actifs se partagent 1 600 octets.
13. handoff write --waiting accepte un identifiant privé, que memoire.prive refuse ensuite.
14. Un ADR-0005 cité par le code public, une fois l'entrée passée en privé : refusé dans un .md, ignoré dans le code. Une
    règle écrite aiderait.
15. Dans tous les modes : l'état donne « dernière J-2026-12-22-Z » quand la dernière est …-BH ; Z n'est pas après BH.
````

## Ce que l'atelier a déjà vérifié

Lu dans le code, pas rejoué. Le dépôt d'Alarme n'a pas été lu (C-0011@2c259378).

- **1, exact** : `lectures` (`engine/socle/checks_memory.py`) ne compare qu'à la
  base publique, quand le contrôle des consignes, plus bas dans le même fichier,
  lit aussi la base privée.
- **2, exact** : `toutes` (`engine/socle/requests.py`) ne liste que les fichiers
  publics dès qu'elle reçoit une révision, et `validations_ajoutees` en tire ses
  validations déjà connues. Le trou est réel : une validation privée déjà
  fusionnée vaut de nouveau.
- **3, exact** : `basculer` (`engine/socle/move.py`) refuse demandes et
  consignes, et donne un identifiant neuf.
- **4, exact pour l'appel** : seule la CI lance `private recover`.
- **11, exact pour le défaut** : `couches_privees` (`engine/socle/private.py`)
  laisse publiques les consignes et les demandes.
- **15, déjà corrigé** par L-0112 (B-0510), à venir dans la 0.3.2.

Le reste est à rejouer avant d'ouvrir des entrées.

## Le tri

À faire après la réponse de Théo sur la voie, qui décide de la priorité.

- **Publier une copie** : le dépôt actuel d'Alarme reste privé, avec sa mémoire
  et son historique, et le travail y continue ; un workflow pose le code seul
  dans le dépôt public, comme l'atelier publie le socle. Aucun des cinq
  bloquants n'arrête alors Alarme.
- **Travailler dans le dépôt public**, la mémoire dans un dépôt privé à côté :
  les cinq bloquants et le point 9 sont à livrer d'abord.
