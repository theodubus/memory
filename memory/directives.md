<!-- socle: couche=consignes zone=publique -->
# Consignes

Les consignes durables de Théo, chacune avec son texte exact relu à sa source ; avant de s'appuyer sur une consigne, son texte exact se lit par `socle show C-NNNN`.

## C-0001 — Opus partout depuis le 12 novembre

> statut : en vigueur · source : D-0095, J-2026-11-12-L · date : 2026-11-10

> […] Les implémentations peuvent surement rester a opus (et passé cette semaine, j'utiliserai opus partout a nouveau de toute facon) […]

— D-0095, sur la semaine où Fable était offert.

> […] (btw on est à 77% d'utilisation fable, apres ce point cette conversation continuera sur Opus)

— J-2026-11-12-L.

## C-0002 — La roadmap demandée se donne au format court

> statut : en vigueur · source : J-2026-11-25-T · date : 2026-11-25

> Format court
>
> […]
>
> (Format court pour la roadmap)

— J-2026-11-25-T, après une roadmap détaillée.

## C-0004 — Le hook de l'agent est terminé : rien sans preuve vue dans une session (ADR-0098)

> statut : en vigueur · source : J-2026-11-20-B, D-0143 · date : 2026-11-20

> Non mais en fait c'est la troisième fois qu'on dit qu'on arrête sur ce sujet exact donc la je veux une garantie qu'on va pas tourner en rond

— J-2026-11-20-B, sur le hook qui analyse les commandes.

> Je valide, et refuser pour D-0142

— D-0143, qui retient la règle qu'écrit ADR-0098 ; « refuser » vise D-0142.

## C-0005 — Du temps pour l'important, pas pour un cas limite rare ; revues, sous-agents, regroupements s'ils servent

> statut : en vigueur · source : D-0165, J-2026-11-25-P · date : 2026-11-24

> […] Allonger le temps de dev car on veut ajouter des choses importantes, corriger un bug important : pas de soucis
>
> Mais passer 10h sur un cas limite qui arrive rarement, et qu'en pratique n'est qu'une légère gêne pour l'agent qu'il peut gérer lui même c'est non

— D-0165.

> […] Je cherche a fonctionner de facon intelligente entre mettre des revues uniquement quand c'est necessaire/mieux, faire tourner des sous agents uniquement quand c'est necessaire/mieux, regrouper le travail intelligemment pour être efficace, sans alourdir inutilement le processus d'organisation […]

— J-2026-11-25-P.

## C-0007 — Un mot pour une chose ; une tâche rejoint sans demander le lot dont la règle s'applique

> statut : en vigueur · source : J-2026-11-16-I, J-2026-11-16-J · date : 2026-11-16

> […] Juste j'ai l'impression que ce qu'on appelle "sujet" maintenant correspond a ce qu'on appelait avant "lot", attzntion au vocabulaire, un mot veut dire soit une chose, soit une autre […]

— J-2026-11-16-I.

> Mais oui applique les, je t'ai demandé de faire des suggestions si ça va ensemble selon les regles qu'on s'était fixé (touche aux mêmes fichiers, etc) alors ça va ensemble
>
> Ça ne devrait même pas etre séparé si la regle qui fait que plusieurs choses appartiennent à un lot s'applique

— J-2026-11-16-J.

## C-0008 — Relecteur : le plus capable jusqu'à Opus ; Fable seulement si Théo le veut

> statut : en vigueur · source : D-0117, D-0119 · date : 2026-11-15

> Pour le modele relecteur : oui modele le plus capable dispo jusqu'à Opus,
> Si fable est dispo on le met pas par defaut (jsp si c'était clair pour toi), sauf si l'humain le veut
>
> […]

— D-0117.

> Si un lot est implémenté par fable (et bien le lot hein, pas la session d'orchestration), demander à l'utilisateur avant s'il veut aussi lancer fable sur la revue
>
> Btw je sais pas si t'avais en tête mais tout comme la revue, pour l'implementation on ne lance rien sur fable sauf si l'humain le veut
>
> […]

— D-0119.

## C-0009 — Tout ce qui est utile intègre le socle, règles du backlog comprises ; un sujet important se garde

> statut : en vigueur · source : J-2026-11-13-F, J-2026-11-14-K · date : 2026-11-13

> Tout ce qui est utile doit intégrer le socle, ouvre les points de backlog qu'il faut pour avoir en tête d'intégrer tout ça (ce qu'à fait b173 et les autres sujets) / […]

— J-2026-11-13-F.

> Ok, je comprends que l'ajout des projets comme chess ajoute beaucoup de sujets jusqu'à stabilisation, si un sujet est important on le garde, pas de débat la dessus

> (Btw ces questions pour le backlog sont valable sur le socle, pas que sur l'atelier évidemment, je sais pas si t'avais bien ça en tête)

— J-2026-11-14-K.

## C-0011 — Aucun autre dépôt dans la session, ni lecture de JustCook ou de theodubus/socle

> statut : en vigueur · source : J-2026-10-14-S, J-2026-11-09-M · date : 2026-10-14

> […] Juste fais gaffe, travailler avec d'autres repos c'est ce qui avait causé dans l'autre session le déplacement du dossier de conteneur par defaut dans la session précédent

— J-2026-10-14-S : un dépôt nécessaire se clone hors de la session, non déclaré racine.

> N'ajoute aucun autre dépôt à la session, et ne lis ni JustCook ni theodubus/socle (donner leurs liens reste permis).

— J-2026-11-09-M.

## C-0012 — Le pilote est un essai de choc pour le socle : pas grave s'il n'est pas idéal partout

> statut : en vigueur · source : J-2026-10-31-E · date : 2026-10-31

> […] Pas besoin de demander au pilote normalement il l'a fait et pas grave si le pilote n'est pas idéal partout, c'est un crashtest pour le socle donc normal / […]

## C-0013 — Documentation : plan soumis d'abord, ton formel, une question à un seul endroit, faite que validée

> statut : en vigueur · source : J-2026-10-20-Y, J-2026-10-21-A, J-2026-10-22-A · date : 2026-10-20

> non non, j'ai rien validé de ta documentation déjà (sauf si tu considérais ne pas avoir fini) / mais fais un effort sérieux / tes graphiques sont médiocre / […] fais un petit effort de conception sur ce qu'est censé être une documentation

— J-2026-10-20-Y.

> […] Le ton/vocabulaire : Plus formel/documentation et moins "explication à un collégien je t'explique et je te tutoie en m'adressant à toi", mais rester clair et compréhensible / […] il faut pas forcément un fichier par question, ça sert a rien de répondre partiellement à une même question dans plusieurs fichier. il faut se lister ce a quoi on veut répondre puis se dire ou ça a sa place et focus sur la compréhension de ces aspects aux endroits voulus. / tout est clair ? si tu préfère s'aligner, tu peux me faire un plan de ce que tu comptes faire dans le chat avant de refaire une nouvelle version

— J-2026-10-21-A.

> […] "éprouvé dans des projets jetables " Utile ? ici on dit qu'on l'a testé mais on ne dit pas a quoi sert l'outil / […] j'ai également l'impression que parfois on est très verbeux alors qu'en soit le fonctionnement est pas si compliqué, est ce que parfois c'est plus verbeux que nécessaire ? même dans help par ex, même si c'est décrit, j'ai du mal à me projeter dans le parcours utilisateur […]

— J-2026-10-22-A.

## C-0014 — Une limite proche peut décider de l'ordre, jamais de la qualité du travail ; passation avant elle

> statut : en vigueur · source : J-2026-11-09-C, J-2026-11-15-D, J-2026-11-16-W · date : 2026-11-09

> "Je reste sobre" => je dis pas de pas le faire, mais il ne faut pas que le fait de savoir qu'une limite arrive degrade la qualité du travail non plus / Si in travail demande effectivement plus de réflexion, alors tant pis il sera commencé à un moment et terminé apres la limite / Ça peut par exemple servir a prioriser les sujets le fait de savoir qu'on va peut être être coupé bientôt, mais jamais de faire une certaine partie du travail au rabais / […]

— J-2026-11-09-C.

> […] Explicite
>
> Car je ne veux pas que des lots soient  bâclés pour correspondre aux limites

— J-2026-11-15-D, sur la règle du modèle que l'agent résumait.

> Fais attention à la limite de session pour la passation

— J-2026-11-16-W.

## C-0015 — Une attente annoncée a son réveil programmé

> statut : en vigueur · source : J-2026-10-13-N · date : 2026-10-13

> Tu t'es pas programmé de réveil ? C'est fini la non ?

— J-2026-10-13-N, après un récap qui annonçait l'attente d'une CI.

## C-0016 — « Pour toi » : les seuls gestes de Théo, chacun redit en entier, sans renvoi plus haut

> statut : en vigueur · source : J-2026-10-14-F, J-2026-10-31-S, J-2026-11-24-AQ · date : 2026-10-14

> Alors là par exemple tes instructions sont pas claire par exemple. Je viens de faire b0056, tout est clair pour le coup ici sauf à la fin : "Ensuite, le lien moteur à la racine du dépôt peut partir ; l'agent le retire quand le verrou ne le nomme plus." Est ce que c'est un truc que je dois faire ? Si oui quoi ? Est ce que ça se fait tout seul ?? Et pas clair ton point relatif à b0058

— J-2026-10-14-F.

> Mais pourquoi poser une étiquette, c'est quoi une étiquette ??? Tu as peut etre expliqué tout ça y'a 3h dans ton chemin de pensee mais moi dans ton recap dire "je pose une étiquette" ne suffit pas du tout / […]

— J-2026-10-31-S.

> Alors tu as peut etre parlé de la regle en amont bien en haut dans ton travail, mais si tu me le remets pas dans le recap, c'est pénible pour moi d'aller scroller et rechercher l'info

— J-2026-11-24-AQ.

## C-0017 — Les heures données à Théo, à l'heure de Paris

> statut : en vigueur · source : J-2026-10-14-G · date : 2026-10-14

> Et quand tu donnes le temps écris en heure de paris stp

## C-0018 — Une branche à supprimer se vérifie d'abord sur GitHub

> statut : en vigueur · source : J-2026-11-18-T · date : 2026-11-18

> Pourquoi tu continues de me demander de supprimer des branches que j'ai deja supprimé et que tu ne prends que l'info quand je te le dis alors que tu as accès à la liste des branches existantes sir github

— J-2026-11-18-T (B-0193).

## C-0019 — Pas de rétro-compatibilité avec une version antérieure du socle

> statut : levée · levée-par : D-0350 · source : J-2026-10-19-A · date : 2026-10-19

> […] Et d'une manière général ne te mets pas des éléments de backlog de rétro-compatibilité avec une version antérieure / Le projet est EN DEV / C'est en privé et personne ne l'utilise pour le moment / Ne te mets pas ces contraintes la sinon on s'en sort pas, considere que pour le moment personne ne l'a encore utilisé

## C-0020 — Le but et le tri : `docs/fabrication/but-et-tri.md` ; un récap à Théo avant tout abandon

> statut : en vigueur · source : D-0167 · date : 2026-11-24

> Je valide les critères, et la description 1, c'est pas mal le "revient s'il est vu"
>
> Lors du tri, je voudrais avant abandon un recap de l'agent ce ce qu'on abandonne
>
> […]

— D-0167, qui valide la description du projet et les critères de tri.

## C-0021 — Sessions d'agent réel sur l'abonnement, chacune plafonnée à l'équivalent de 2 dollars

> statut : en vigueur · source : D-0009, J-2026-10-19-H · date : 2026-10-11

> D0009 validé pour 18 sessions. […]

— D-0009 : le banc sur un agent réel, chaque session à l'équivalent de 2 dollars au plus, sa consommation rapportée.

> […] Tu as mon autorisation pour utiliser l'abonnement / […]

— J-2026-10-19-H : les sessions qui éprouvent B-0069, plafonnées comme au banc.

## C-0022 — En autonomie sur le backlog, sauf besoin d'un arbitrage

> statut : en vigueur · source : J-2026-10-20-C · date : 2026-10-20

> […] Et apres ça tu peux travailler en autonomie sur la backlog sur tous les éléments qui peuvent se faire n'importe quand et pour lesquels tu n'as pas besoin d'arbitrage / Tu peux t'arrêter quand tu as fini ça ou quand tu as besoin d'un arbitrage

## C-0023 — Une demande de Théo se lit pour son besoin, pas à la lettre

> statut : en vigueur · source : J-2026-11-25-K · date : 2026-11-25

> Pourquoi tu avais repris ma demande littéralement sur "reprends" alors qu'en soit la question de fond etait assez évidente pour le fait de juste avoir besoin de faire reprendre sans avoir les infos
>
> Quel intérêt y aurait t il eu a figer sur uniquement "reprends" ?

## C-0024 — Corriger et stabiliser avant chess ; chess mis à jour d'un coup, ses corrections ; puis les nouveautés

> statut : en vigueur · source : J-2026-11-13-I, J-2026-11-13-L, J-2026-11-21-B · date : 2026-11-13

> Ok pour moyenne sur B-0204 et B-0205 et ok pour tes propositions de priorité, bien garder en tête ce set d'éléments de backlogs (qui peut réduire ou grossir en fonction des trouvailles) à faire avant de repasser à l'ajout de feature classiques
>
> […]

— J-2026-11-13-I.

> […] je mets pas a jour tout de suite j'attends qu'on implemente tout pour pas avoir a faire 150 mises à jour critiques […]

— J-2026-11-13-L, sur la mise à jour de chess.

> […] Moi je veux juste finir à corriger et stabiliser le socle avant chess, puis le mettre à jour d'un coup, éventuellement corriger le socle suite à la mise à jour et ensuite reprendre le reste du développement qui relève davantage d'ajout de features
>
> Donc débrouille toi revois les jalons si besoins mais je veux tous les besoins/taches de correction/stabilisation du produit avant chess, puis le reste apres
>
> […]

— J-2026-11-21-B.

## C-0025 — En session web, la branche donnée à supprimer ne dit pas que le proxy a refusé sa suppression

> statut : en vigueur · source : J-2026-11-26-L · date : 2026-11-26

> Proxy refusé pour supprimer la branche : inutile de le préciser si on est en session web

— J-2026-11-26-L, sur le récap qui lui donnait `ccr-0451fbf2-5mg4au` à supprimer en disant le refus du proxy cloud.

## C-0028 — En mode manuel, enchaîner dans la même session quand Théo le demande : avancer sans lui si possible

> statut : en vigueur · source : D-0226, D-0229, J-2026-11-27-I · date : 2026-11-27

> Dommage, quand j'ai dit que je voulais que tu fasses le format roadmap dans cette session c'était pour gagner du temps dans la nuit pas grave fais le maintenant

— D-0226 : la session avait rangé avant le code de B-0364, qu'il voulait dans la même session (D-0225).

> Pour que ça avance la nuit*
> Pas exactement
>
> C'est quand on est en mode manuel sur les enchaînements de sessions mais que ponctuellement j'ai envie que ça avance sans mon intervention si possible

— D-0229 : sa correction de C-0027@269a5917, dont la ligne de résumé disait « pour gagner du temps la nuit ».

## C-0029 — Le jalon de chess prend ses retours, revus de façon critique ; surveiller la convergence

> statut : en vigueur · source : D-0238 · date : 2026-11-27

> 1. Le jalon continue de les prendre, 
> C'est normal qu'on ait des retours imprévus, on a que travaillé côté socle pendant un long moment sans l'appliquer, avoir un certain nombre de correctifs à faire lors d'une adoption réelle est attendu 
> Mais tu as raison sur le fait qu'il faut surveiller la convergence
>
> Pour l'instant on continue tel quel, on termine les corrections et besoins du jalon, on met a jour chess et on prend les éventuels retours (revus de facon critique)
>
> Si on se rend compte a terme que c'est infini on prendra des mesures a ce moment là 

— D-0238 : sa réponse au point 1 de la revue de cap 11, qui proposait de clore JA-0006 au retour de la mise à jour de chess.

## C-0030 — Sans rétro-compatibilité tant que le socle est en chantier ; stable, ses mises à jour devront rester faciles

> statut : levée · levée-par : D-0350 · source : J-2026-11-27-AU · date : 2026-11-27

> « Je ne veux pas de rétro compatibilité »
> Ceci est vrai car aujourd'hui je considère encore le socle comme en développement actif et que très peu de projets en sont équipés (justcook et chess), et que ces derniers servent aussi en partie de tests
>
> Cette affirmation deviendra fausse une fois le socle plus prêt et stable et que j'équiperai des projets, à ce moment là faire des mises à jour facilement devra pouvoir être possible

## C-0031 — Pause du socle dans un état satisfaisant ; une gêne se juge à ce qu'elle coûte, pas à ce qu'elle bloque

> statut : en vigueur · source : J-2026-11-28-E · date : 2026-11-28

> Le critère que tu énonces "bloque les avancées" n'est techniquement jamais rempli car techniquement meme avec un mauvais socle on peut avancer
>
> […]
>
> Moi je veux mettre en pause le socle une fois que je pourrais avancer sur chess facilement sans gêne majeure (me prends pas au mot comme d'habitude sur le "sans gêne majeure" essaye de comprendre l'état que doit avoir le socle pour avancer correctement sur un projet, ce qui serait un "état satisfaisant")

— J-2026-11-28-E, sur le tri du relevé d'après de chess, qui n'avait retenu pour une mise à jour que ce qui bloquerait chess.

## C-0032 — La feuille de route se colle telle quelle, la sortie de la commande, jamais résumée

> statut : en vigueur · source : J-2026-11-29-Q · date : 2026-11-29

> non mais encore une fois c'est quoi ça ??? pourquoi à chaque fois tu résume alors que la consigne "donne la sortie telle quelle" est donnée et claire
>
> surtout que tu viens juste de dire avoir fait la correction

— J-2026-11-29-Q, sur la feuille de route que l'agent avait réduite à trois lignes dans le récap de la clôture de L-0062.

## C-0033 — Python 3.14 hors de l'attente : la fusion n'attend pas son travail

> statut : en vigueur · source : J-2026-11-29-R · date : 2026-11-29

> 3.14 hors de l'attente

— J-2026-11-29-R, dans le message de reprise, après que la passation a nommé l'attente de la CI de la pull request avant sa fusion par l'agent : le travail sous Python 3.14, le plus lent, allongeait cette attente que D-0252 voulait inchangée.

## C-0034 — Session unité de budget : enchaîner ou ranger selon la taille du lot suivant, pas un seuil fixe

> statut : en vigueur · source : D-0194, D-0276, J-2026-12-07-I · date : 2026-12-07

> […] Oui je retiens cette réforme

— D-0194 : la réforme de l'organisation, dont la session unité de budget.

> Faire dépendre de la taille du lot suivant

— D-0276 : sa réponse à la question du seuil de C-0026@f0e909fe, levée, sur les mesures de J-2026-12-07-I.

## C-0035 — Sortie de JA-0006 : Théo déclare le socle stable ; la question lui est posée après chaque tour de retours

> statut : en vigueur · source : D-0290, J-2026-12-14-P · date : 2026-12-14

> Ok pour les trois choses que tu proposes (et donc les deux règles)

— D-0290 : sa réponse à la règle proposée, « Le jalon se ferme quand
Théo déclare le socle stable : il a assez travaillé sur des projets et
n'a plus de gêne majeure à l'usage. L'agent lui pose la question après
chaque tour de retours des pilotes. » Elle remplace les cinq critères de
D-0249 comme condition de sortie ; le coût fixe sort du jalon et reste
mesuré.

## C-0036 — Une gêne que Théo nomme lui-même n'est jamais écartée ni mise en réserve sans le lui demander

> statut : en vigueur · source : D-0291, J-2026-12-14-P · date : 2026-12-14

> Ok pour les trois choses que tu proposes (et donc les deux règles)

— D-0291 : sa réponse à la règle proposée, « Une gêne que Théo nomme
lui-même, en tant qu'utilisateur, n'est jamais écartée ni mise en
réserve sans le lui demander. »

## C-0037 — Un ancien arbitrage « pour l'instant » n'écarte pas seul un sujet qui revient : la question se repose à Théo

> statut : en vigueur · source : J-2026-12-16-H · date : 2026-12-16

> Tu écartes bêtement le constat 11 en disant que y'avait une vieille consigne qui disait "pas pour le moment"
>
> "Pour le moment" étant une ancienne periode
>
> Je dis pas que ça aurait du être accepté par directement, mais tu aurais au moins du me demander (en l'occurrence ici c'est pertinent pour chess)
>
> Car sinon un ancien arbitrage "pour l'instant" se fait rejeter indéfiniment sans raisons meme si plus tard il y a une raison de le remettre en question
>
> Bourde de ta part ou du socle ?

— J-2026-12-16-H, sur le constat 11 de chess écarté au tri de
J-2026-12-16-E par C-0006@9442eb95, dont D-0183 gardait la revue de cap
dans le produit comme une possibilité, si Théo constatait que les projets
convergent mal ou dévient.

## C-0038 — La revue de cap juge aussi le fond et suggère sur le fond, pas seulement la direction

> statut : en vigueur · source : J-2026-12-16-T · date : 2026-12-16

> Rythme : oui c'est vrai la majorité des revues ne corrigent pas la direction, mais trouvent des problèmes de fond, et en vrai ça me va qu'elle prenne ce rôle là, de juger le fond et faire des suggestions de fond (et jusqu'ici, elle le fait plutôt bien ici)

— J-2026-12-16-T, en réponse aux chiffres des revues de cap 13 à 20, sur
le rythme de C-0006@9442eb95.

## C-0039 — Revue de cap tous les cinq lots, et à la clôture d'un jalon

> statut : en vigueur · source : D-0309, J-2026-12-16-V · date : 2026-12-16

> Ok écarter 2 et 3 et ok pour tous les 5 lots

— D-0309, sur la recommandation de l'agent : la revue de cap tous les
cinq lots, et à la clôture d'un jalon, à la place des trois lots de
C-0006@9442eb95, levée ; son rôle, le fond aussi (C-0038@f34b7bc2).

## C-0040 — La question du socle stable ne se pose pas tant que JA-0006 garde des besoins ouverts

> statut : en vigueur · source : D-0314, J-2026-12-20-F · date : 2026-12-20

> Socle sable : tu vois bien que non, en plus il reste des elements dans le jalon 6, ça sert a rien de me le demander

— D-0314, sur la question que C-0035@3e1f2526 fait poser après chaque
tour de retours des pilotes : elle attend que JA-0006 n'ait plus de
besoin ouvert.

## C-0041 — Une branche donnée à supprimer vient avec le lien de la page des branches du dépôt

> statut : en vigueur · source : J-2026-12-20-F · date : 2026-12-20

> Tu as (encore) oublié de me donner la page des branches en me disant de supprimer, c'est une gene deja signalée chez chess (et ici aussi je crois)

— J-2026-12-20-F, sur le récap qui lui donnait deux branches à
supprimer par leur nom seul ; ici, https://github.com/theodubus/memory/branches.

## C-0042 — Atelier en mode auto : l'agent programme lui-même la session suivante

> statut : en vigueur · source : D-0319, J-2026-12-20-N · date : 2026-12-20

> Passer en mode auto l'atelier

— D-0319, sur la question de la revue de cap 21 qui lui demandait de
garder le prompt à copier de C-0003@1acbfaaf ou de passer l'atelier en session
programmée par défaut. Lève C-0003@1acbfaaf.

## C-0043 — Une action sur GitHub donnée à l'humain vient avec le lien du fichier qu'elle touche

> statut : en vigueur · source : J-2026-12-20-U · date : 2026-12-20

> Tu m'as encore donné une action github a faire sans donner de lien, c'est pénible pour moi d'aller chercher le fichier correspondant

— J-2026-12-20-U, sur le récap qui lui faisait régler la politique de
l'atelier (T-0319) sans le lien du fichier ; ici, sa page de
modification, https://github.com/theodubus/memory/edit/main/.socle/policy.toml.
Elle généralise C-0041@f39ac7aa, la page des branches.

## C-0044 — Finir en attendant la réponse de l'humain : la passation d'abord, qu'il réponde dans une session neuve

> statut : en vigueur · source : J-2026-12-21-B · date : 2026-12-21

> C'est dommage si tu avais preparé une passation j'aurai pu repondre dans une autre session

— J-2026-12-21-B, après une session qui avait fini plusieurs tours en
attendant sa réponse sur trois valeurs attendues, sans passation : la
réponse ne pouvait venir que dans cette session.

## C-0045 — Les limites d'usage sont doublées jusqu'au 4 janvier : un coût en points y vaut moitié moins

> statut : en vigueur · source : J-2026-12-21-BA · date : 2026-12-21

> Concernant la consommation, anthropic accorde un x2 jusqu'au 4 janvier donc attention c'est pas tout a fait pareil

— J-2026-12-21-BA. Un coût mesuré en points d'une fenêtre sous cette offre
compte double pour estimer un lot d'après ; passé le 4 janvier, elle n'a
plus d'objet.

## C-0046 — Une passation manuelle ou automatique demandée ponctuellement vaut pour cette fois : le mode par défaut ne change pas

> statut : en vigueur · source : J-2026-12-22-U · date : 2026-12-22

> En soit je le dis pas vraiment pour "changer" quoi ce soit 
>
> En general deux choses me font vouloir une passation manuelle : 
> - changer de compte (questions de quota ou autre)
> - j'ai une raison qui me pousse a vouloir attendre avant la suite 
>
> À l'inverse, dans les projets a passation manuelle par defaut, j'ai parfois des demande de lancer en mode automatique ponctuellement 
> Par exemple lorsque je sais que les prochains travaux ne nécessitent pas ma présence et que je veux que ça avance alors que je serais pas dispo prochainement 
>
>
> Souvent quand je dis manuel en mode auto c'est aussi surtout pour ne pas que la session déjà programmée se lance 
>
> Ça change ta compréhension et ça modifie la recommandation ? 
>
> Le mode par defaut le convient, mais parfois ponctuellement je veux utiliser l'autre mode

— J-2026-12-22-U, sur la suggestion 1 de la revue de cap 24. « Manuel » dit
en mode automatique veut d'abord dire : ne pas laisser partir la session
programmée. C-0042@50b4127c reste en vigueur.

## C-0047 — Depuis la 0.3.0, « mets à jour le socle » suffit d'où qu'on parte ; aucune rétro-compatibilité avant elle

> statut : en vigueur · source : D-0350, J-2026-12-22-AD · date : 2026-12-22

> En tout cas je valide la proposition

— D-0350 : sa réponse à la proposition, « Des mises à jour garanties. À
partir de la 0.3.0, « mets à jour le socle » suffit toujours, même avec
plusieurs versions de retard. Cela met fin à la règle « pas de
rétro-compatibilité » pour ces versions, comme Théo l'avait prévu le
27 novembre. » Lève C-0019@d9242bea et C-0030@4d07d603, dont elle garde
ceci : rien ne se fait pour un projet équipé d'un moteur d'avant la 0.3.0.
