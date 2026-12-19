<!-- socle: couche=demandes zone=publique -->
# D-0311 — Valider les changements de scénario des tests et de l'auto-test qui affirmaient qu'un message est refusé pour ses seuls liens (T-0314)

> date : 2026-12-19

## Décision demandée

Valider que quatre tests de `tests/test_liens.py`, six défauts injectés et un témoin de l'auto-test mettent en scène une situation nouvelle, leurs résultats attendus inchangés, parce qu'un lien seul ne relance plus le tour.

## Contexte

**Le projet.** Le socle est un outil, en Python sans dépendance, qu'un projet installe pour que son agent de code (Claude Code) garde une mémoire, une documentation et des tests fiables ; ce dépôt le fabrique, et le publie dans un dépôt public à chaque fusion. Chess, un vrai projet, l'utilise en pilote.

**Le chantier.** À la fin de chaque tour de l'agent, un contrôle (la « fin de tour ») lit sa réponse. Pour tout lien que tu ne pourrais pas suivre, il relançait le tour : l'agent recevait le refus et réécrivait sa réponse, en relisant toute la conversation, environ 330 000 jetons à chaque fois chez chess, où trois des cinq refus d'une soirée portaient sur de tels liens. Le 16 décembre, tu as choisi de ne plus bloquer : le constat est signalé à l'agent au tour suivant, qui le corrige. C'est fait : la fin de tour te liste ces liens dans le message qu'elle affiche sous la réponse, les garde dans un fichier local que git ignore, et l'agent les reçoit, une fois, avec le résultat de son premier appel d'outil du tour suivant ; jamais un sous-agent (un agent auxiliaire lancé pour une sous-tâche), car ces liens sont ceux de la réponse de l'agent principal.

**La question.** Des tests mettaient en scène l'ancien comportement : le premier message de leur scénario était refusé pour son seul lien, ce qui n'arrive plus. Pour qu'ils vérifient encore ce qu'ils protègent, la situation qu'ils mettent en scène change, et leurs résultats attendus restent les mêmes. La politique du projet exige ta validation pour supprimer un test ou changer une valeur attendue ; aucune valeur ne change ici, mais ce que ces tests mettent en scène change, et la tâche prévoyait de te le soumettre avant la fusion.

Le détail, avant et après :

1. Quatre tests de `TestRecapLuAvantLaCorrectionDesLiens`, dans `tests/test_liens.py` : `test_le_message_qui_ne_corrige_que_les_liens_n_a_pas_a_redire_le_recap`, `test_il_reste_refuse_quand_le_message_refuse_n_avait_pas_le_recap`, `test_il_reste_refuse_sans_le_refus_dans_le_transcript` et `test_il_reste_refuse_hors_de_la_relance_ou_d_une_autre_session`. Ils protègent une règle du 27 novembre : quand la fin de tour refuse une réponse pour un lien, la réponse corrigée n'a pas à redire le récap (le résumé de fin d'intervention, avec ses lignes « Pour toi » et « Ensuite »), que tu as lu dans la réponse refusée. Cette règle sert encore : un lien entre dans un refus quand un autre défaut relance le tour, la feuille de route résumée (la suite du projet, que l'agent doit coller telle que la commande la calcule) ou le rappel, une fois par session, que la conversation est assez longue pour qu'une session neuve coûte moins. C'est arrivé ce soir dans la session qui écrit cette demande : une réponse refusée pour une pull request citée sans son lien et pour ce rappel, corrigée sans redire le récap. Avant : le premier message de leur scénario était refusé pour son seul lien. Après : pour son lien et pour ce rappel, la conversation simulée passant de 50 000 à 300 000 jetons, assez pour qu'il vienne. Leurs assertions ne changent pas ; seule leur méthode commune `refuse_puis_corrige` met en scène ce rappel.
2. Six défauts injectés de l'auto-test (`engine/socle/selftest.py`), qui prouvent que le socle attrape chaque faute qu'on y introduit : `chemin-inexistant`, `chemin-nom-nu` (un nom de fichier sans son dossier), `lien-relatif`, `pr-sans-lien` (une pull request citée par son numéro sans son adresse), `lien-non-pousse` (un lien vers un fichier pas encore envoyé sur GitHub), `demande-sans-lien`. Avant : attrapés si la fin de tour relançait le tour avec le constat. Après : attrapés si la fin de tour ne relance pas, te liste les liens, et que l'appel d'outil suivant rend à l'agent le même constat. Le texte que l'auto-test cherche dans ce que le socle dit à l'agent ne change pas.
3. Le témoin sain de la règle du 27 novembre (un cas correct que l'auto-test doit laisser passer), dans le même fichier. Avant : une réponse refusée pour ses seuls liens. Après : pour ses liens et le rappel de la conversation longue, comme au point 1.

S'y ajoutent, sans validation à demander, neuf tests nouveaux (`TestLiensGardesPourLeTourSuivant`) et un témoin nouveau.

## Éléments cités

Les identifiants sont ceux de la mémoire du projet (B- un besoin, T- une tâche, D- une de tes décisions, ADR- une décision de conception) ; après @, l'empreinte de la version lue.

- B-0464@28c80d42 — le besoin : un lien de pure forme refusé en fin de tour coûte un tour entier ; sa spécification et son modèle de menace.
- D-0304@4c26ffa2 — ta décision du 16 décembre : ne plus bloquer, le constat signalé à l'agent au tour suivant.
- T-0314@b64be950 — la tâche qui fait ce changement, close.
- ADR-0144@a0c40dd6 — la décision qui fixe la conception : où les constats se gardent, par où l'agent les reçoit.
- B-0371@331c76dd — le besoin du 27 novembre : la réponse qui ne corrige que des liens refusés ne redit pas le récap.

## Où regarder

- [tests/test_liens.py](https://github.com/theodubus/memory/blob/674a16fcd2bd82aa70a0f696cdd2ceba7f5a5d03/tests/test_liens.py) : la classe `TestRecapLuAvantLaCorrectionDesLiens`, sa constante `LOURD` et sa méthode `refuse_puis_corrige` ; vérifier que les assertions des quatre tests nommés sont celles d'avant, et lire la classe nouvelle `TestLiensGardesPourLeTourSuivant`, qui éprouve le comportement nouveau.
- [engine/socle/selftest.py](https://github.com/theodubus/memory/blob/674a16fcd2bd82aa70a0f696cdd2ceba7f5a5d03/engine/socle/selftest.py) : l'étage `_etage_stop_puis_outil`, les six défauts du point 2 qui y passent, et les deux témoins qui portent B-0371 et B-0464 dans leur nom.
- [ADR-0144](https://github.com/theodubus/memory/blob/674a16fcd2bd82aa70a0f696cdd2ceba7f5a5d03/memory/decisions/ADR-0144-les-constats-des-liens-de-la-fin-de-tour-ne-bloque.md) : la conception que ces tests suivent.
- Le diff du lot entier (le groupe de tâches livré ensemble) : https://github.com/theodubus/memory/compare/main...claude/hopeful-galileo-41b492

## Options

- **Valider** : les tests et l'auto-test gardent leurs résultats attendus, leur scénario suit le comportement nouveau. Effort nul ; risque faible, tout passe ; réversible par un commit.
- **Retirer les quatre tests et le témoin de la règle du 27 novembre** : effort faible ; risque, la règle, qui sert encore (le cas de ce soir), ne serait plus vérifiée ; réversible. Je ne le recommande pas.
- **Refuser** : l'agent retire ces changements de scénario ; les quatre tests, les six défauts et le témoin échouent tant que le comportement que tu as choisi le 16 décembre reste, et le lot ne peut pas fusionner. Refuser revient à rouvrir cette décision, que l'agent te reposerait.

## Conséquences

Si tu valides : ta réponse se consigne, et la pull request du lot fusionne une fois sa vérification automatique sur GitHub passée ; la mise à jour suivante du socle apporte le comportement aux projets. Si tu refuses : le lot reste ouvert, sa pull request non fusionnée. Sans réponse : de même, et l'agent travaille sur autre chose.

## Recommandation

Valider. Vérifié : avec ces scénarios, les 43 tests de `tests/test_liens.py`, la suite de tests entière (que lance la vérification rapide, `verify --fast`) et l'auto-test entier passent ; deux tests nouveaux échouent sur le code d'avant, celui du critère de la tâche et celui de la correction de la revue (la relecture du lot par un agent sans contexte, qui a trouvé un défaut corrigé depuis). Supposé : aucun autre test du projet n'affirme le blocage sur des liens seuls, ce que la suite entière, passée, laisse penser.

## Réponses possibles

- `valider` — les scénarios changent comme dit ; le lot fusionne.
- `retirer` — l'agent supprime les quatre tests et le témoin de la règle du 27 novembre ; les six défauts changent de scénario comme dit ; le lot fusionne.
- `refuser` — l'agent retire ces changements de scénario et te repose la question du comportement.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
