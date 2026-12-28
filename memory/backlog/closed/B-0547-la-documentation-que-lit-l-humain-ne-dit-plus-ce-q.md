<!-- socle: couche=backlog zone=publique -->
# B-0547 — La documentation que lit l'humain ne dit plus ce qu'est le socle ni comment on s'en sert : la page d'accueil est restée à la mi-novembre, le guide a pris neuf fois sa taille validée

> statut : fait · origine : J-2026-12-28-A · lu : backlog@8a978cb4 · ref : ce commit

Demandé par Théo le 28 décembre : « mieux correspondre au socle et mieux expliquer ce que c'est et comment ça fonctionne ».

## Le relevé, sur la 0.6.0

**Le guide** (`engine/socle/HELP.md`) : 1 249 mots quand Théo l'a validé (D-0039@df6c66db), 11 604 aujourd'hui. Chaque tâche y a ajouté sa
règle, à l'endroit où elle s'appliquait. Il mêle donc deux lecteurs : l'humain, qui veut savoir quoi faire, et l'agent, qui y cherche
le comportement exact du hook. Le seul paragraphe « Approuver ses propres changements protégés » fait 825 mots, dont seul le début
sert à l'humain.

**La page d'accueil** (`engine/README.md`, 1 827 mots) : présentation inchangée depuis la mi-novembre.

- *Faux* : « avant de livrer un lot, il le fait relire par un autre agent » (seulement si le lot le justifie) ; « quand il tourne en rond,
  l'agent s'en aperçoit lui-même et soumet une proposition » (retiré le 20 novembre, ADR-0100@415481b7) ; « chaque spécification
  lui est soumise avant son code » (les deux se font dans le même lot, après une question d'intention).
- *Absent* : les consignes de l'humain, dans la table de la mémoire ; la feuille de route ; les sessions qui se passent la main et
  la reprise après une limite d'usage ; la fusion par l'agent quand la politique la permet ; « mets à jour le socle » ; l'envoi
  d'un défaut ; la description du projet que Théo a validée le 24 novembre (D-0167@4a24a192).
- *Mal placé* : l'installation donne les cas rares avant le prompt à copier, qui suffit à la plupart.

## Le plan, validé par Théo le 28 décembre et élargi à sa demande (D-0388)

Tout dire, chaque chose à l'endroit où son lecteur la cherche ; une question, un seul endroit (C-0013@bfb35e73). Quatre documents, un
par lecteur, chacun renvoyant au suivant pour aller plus loin.

1. **La page d'accueil** : *qu'est-ce que c'est, qu'est-ce que j'y gagne, est-ce pour moi, comment l'installer ?* 1 200 mots au plus.
   - ce que c'est : la description validée le 24 novembre ; puis l'intérêt, chaque problème en face de ce que le socle y change ;
   - un lot de bout en bout, du message de l'humain au récap, puis la session suivante qui reprend seule : un schéma ;
   - toutes les fonctionnalités, une ligne chacune, avec le lien vers l'endroit qui l'explique ;
   - les limites ; l'installation : le prompt à copier d'abord, la ligne de commande ensuite, les options au guide.
2. **Le guide** : *que fais-je, moi, dans un projet équipé ?* Environ 2 500 mots, rangés par ce que l'humain veut faire : démarrer ;
   confier du travail ; savoir où en est le projet ; répondre à l'agent ; régler ce qu'il fait seul (fusion, mode manuel ou auto,
   rythme) ; faire écrire un skill ; garder un nom privé ; mettre à jour et signaler un défaut ; débloquer un refus. Chaque
   geste : quand, ce qu'on écrit à l'agent, ce qui se passe.
3. **Le fonctionnement**, un fichier nouveau : *comment ça marche, et pourquoi s'y fier ?* Environ 3 000 mots.
   - la vie d'une session : ce que l'agent reçoit, ce qui le vérifie, ce qu'il laisse ; l'enchaînement des sessions, la garde contre
     le travail en double, la reprise après une limite d'usage ;
   - *pourquoi se fier à la mémoire* : la preuve de chaque fait, les références vérifiées, l'empreinte de ce qui a été lu, l'ajout
     seul, la parole de l'humain mot pour mot ;
   - *pourquoi se fier aux tests* : ce qui repère un test creux, une valeur attendue changée, une fonction sans test, un correctif
     sans preuve ; le balayage de mutation ;
   - *pourquoi se fier aux garde-fous* : les trois étages, le cliquet, les fichiers protégés, et l'auto-test qui injecte un défaut
     par contrôle ;
   - le suivi du travail, les lots, la revue par un relecteur sans contexte, la revue de cap ; les skills ; le code d'un projet privé ;
   - pour chaque protection, ce qu'elle arrête et **ce qu'elle laisse passer** : aucune n'est dite sûre sans sa limite.
4. **La référence**, un fichier nouveau : *que fait exactement tel contrôle, tel réglage, tel cas rare ?* Tout le détail du guide
   actuel y passe, rangé par thème. Aucune règle ne se perd ; l'agent la lit quand il en a besoin.

**La mémoire privée**, que Théo cite, se traite sous ce nom, celui que le lecteur cherchera (J-2026-12-28-F) : un dépôt privé la garde privée ; la copie
publique ne publie que le code, jamais la mémoire ni l'historique ; un projet mené dans un dépôt public a une mémoire publique. Seuls sont
retirés les deux anciens modes, le second dépôt et le chiffrement (ADR-0178@ecd404bf). La liste des noms privés se documente à côté. La copie
n'a encore tourné sur aucun projet réel (T-0386) : aucun texte ne la dit éprouvée avant.

**L'inventaire des fonctionnalités**, pour que la page d'accueil n'en oublie aucune : la mémoire et ses couches ; les consignes ; les demandes ;
le backlog et la feuille de route ; les lots ; la revue et la revue de cap ; l'enchaînement des sessions, manuel ou auto ; la reprise
après une limite ; le nom des sessions ; la fusion par l'agent ; les skills du projet ; les contrôles, la mutation, le cliquet ; les
langages et leurs adaptateurs ; l'adoption d'un projet existant ; la mise à jour et les versions ; l'envoi d'un défaut ; les noms
privés et la copie publique ; la mesure de la consommation ; le ménage des branches et les prototypes ; le français et l'anglais.
Elle se compare aux commandes, aux skills et aux titres du guide actuel avant d'écrire.

Le guide, le fonctionnement et la référence existent en français et en anglais ; l'anglais se traduit une fois les textes français validés. Hors
du plan : les documents de l'atelier (`docs/fabrication/`), `FORMAT.md`, les notes de version.

**La preuve** : un lecteur sans contexte reçoit la page d'accueil, le guide et le fonctionnement seuls, et répond à une dizaine de questions
d'usage et de confiance ; chaque affirmation est vérifiée contre le moteur ; les schémas sont vus rendus.

**Le coût à connaître** : quinze fichiers de tests nomment le guide. Ceux dont la phrase passe dans la référence se changent sous une demande,
une seule, qui les nomme.

## Satisfait quand

- [x] Théo a validé les textes
- [x] les quatre documents ne disent rien de faux sur la version publiée
- [x] un lecteur sans contexte dit, sur les trois premiers seuls, ce qu'est le socle, ce qu'on y gagne, comment
  s'en servir, et pourquoi se fier à sa mémoire et à ses tests, avec leurs limites
- [x] aucune règle du guide d'avant n'est perdue
