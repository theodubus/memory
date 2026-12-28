<!-- socle: couche=backlog zone=publique -->
# B-0547 — La documentation que lit l'humain ne dit plus ce qu'est le socle ni comment on s'en sert : la page d'accueil est restée à la mi-novembre, le guide a pris neuf fois sa taille validée

> statut : ouvert · origine : J-2026-12-28-A · lu : backlog@8a978cb4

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

## Le plan, soumis à Théo

Une question, un seul endroit (C-0013@bfb35e73). Trois documents, un par lecteur.

1. **La page d'accueil** : *qu'est-ce que c'est, est-ce pour moi, comment l'installer ?* Environ 1 000 mots.
   - ce que c'est : la description validée le 24 novembre ;
   - le problème, tel quel ;
   - un lot de bout en bout, du message de l'humain au récap, puis la session suivante qui reprend seule : un schéma ;
   - comment ça marche, un paragraphe chacun : la mémoire, le suivi, les contrôles (le schéma des trois étages reste), les
     décisions de l'humain, l'enchaînement des sessions ;
   - les limites : ce qui n'existe que sous Claude Code, ce qui n'existe qu'en session cloud, ce que le hook n'arrête pas ;
   - l'installation : le prompt à copier d'abord, la ligne de commande ensuite, les options au guide.
2. **Le guide** : *que fais-je, moi, dans un projet équipé ?* Environ 2 500 mots, rangés par ce que l'humain veut faire : démarrer ;
   confier du travail ; savoir où en est le projet ; répondre à l'agent ; régler ce qu'il fait seul (fusion, sessions, rythme) ;
   mettre à jour et signaler un défaut ; débloquer un refus. Chaque geste : quand, ce qu'on écrit à l'agent, ce qui se passe.
3. **La référence**, un fichier nouveau : *que fait exactement tel contrôle, tel réglage, tel cas rare ?* Tout le détail du guide
   actuel y passe, rangé par thème. Aucune règle ne se perd ; l'agent la lit quand il en a besoin.

Le guide et la référence existent en français et en anglais, comme aujourd'hui. Hors du plan : les documents de l'atelier
(`docs/fabrication/`), `FORMAT.md`, les notes de version.

**La preuve** : un lecteur sans contexte reçoit la page d'accueil et le guide seuls, et répond à une dizaine de questions
d'usage ; chaque affirmation est vérifiée contre le moteur ; les schémas sont vus rendus.

**Le coût à connaître** : quinze fichiers de tests nomment le guide. Ceux dont la phrase passe dans la référence se changent sous une demande,
une seule, qui les nomme.

## Satisfait quand

- [ ] Théo a validé le plan, puis les textes
- [ ] la page d'accueil et le guide ne disent rien de faux sur la version publiée
- [ ] un lecteur sans contexte dit, sur ces deux textes seuls, ce qu'est le socle, comment l'installer et comment s'en servir
- [ ] aucune règle du guide d'avant n'est perdue
