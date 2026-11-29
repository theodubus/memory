# Mise à jour du socle sur chess, 29 novembre 2026 : faite, et son tri

Le compte rendu de la session de chess, recopié par Théo dans la session
du socle, tel quel. La session a suivi le prompt de
`docs/fabrication/chess/prompt-mise-a-jour.md` dans sa version de
L-0064, avec le moteur de la fusion de la pull request #128.

```text
Compte rendu de chess : mise à jour du socle du 29 nov. 2026 (0.2.0 → 0.2.0, verrou sha256:f175409d1fdc9935 sur 106 fichiers), pull request 329.

Avant l'installeur
- Passation reprise : la garde l'a acceptée (origin/ccr-94c5c7a9-gvtsxx, chaîne 0). La PR 328 de la session d'avant, CI verte, fusionnée en merge (l'agent y est autorisé), pour partir de main ; la passation retirée au premier commit, poussé aussitôt.
- Clone non superficiel (git rev-parse --is-shallow-repository : false) : le hook de démarrage avait déjà lancé git fetch --unshallow.

Notes de version données en entier, et ce que j'en ai fait
- 2026-11-28-d : aucun lot en cours à la mise à jour, rien à clore. Le prochain lot passera par socle start et socle close, avec --usage.
- 2026-11-28-c : la feuille de route se colle telle quelle à la clôture d'un lot et quand Théo demande la suite. Ni clôture ni demande pendant la mise à jour.
- 2026-11-28-a : l'état ne dit aucun besoin « à fermer ». B-0083 paraissait bloqué dans l'état du démarrage, calculé sur une tête locale en retard sur la passation ; il était déjà clos.
- De titre seul : 2026-11-29-f, 2026-11-29-e, 2026-11-29-d, 2026-11-29-c, 2026-11-29-b, 2026-11-29-a, 2026-11-28-b.

Vérifications
- CODEOWNERS, mot pour mot : « CODEOWNERS : @theodubus sur la politique, les hooks et la CI ».
- socle state : 6 555 octets avant (mesuré sur la branche placée, après la fusion de la PR 328), 6 675 après ; aucune ligne « !! coupé ».
- Politique, adaptateur, garde-fous : identiques octet par octet à leur copie d'avant. [adoption] warn_only = [] inchangé ; chess n'a pas de liste [adoption.tolerated] (l'installeur : « aucun constat à tolérer : rien à inscrire »).

Fichiers protégés changés : 31. La demande D-0037 a été poussée seule d'abord (CI Socle verte avec le moteur d'avant, sans refus de budget), puis les fichiers ; Théo l'a validée.
- .claude/skills/socle-batch/SKILL.md sha256:488183fa88e0f3eb
- .claude/skills/socle-handoff/SKILL.md sha256:5c97db355b65c548
- .claude/skills/socle-request/SKILL.md sha256:224ecb95f2f82be7
- .socle/engine.lock sha256:0c520bc373692307
- .socle/engine/socle/CHANGES.en.md sha256:caa01d5b31fb9bc2
- .socle/engine/socle/CHANGES.md sha256:a8f70673f9d7a76f
- .socle/engine/socle/FORMAT.md sha256:32136a2626075f5c
- .socle/engine/socle/HELP.en.md sha256:65ad60c355d3a6f0
- .socle/engine/socle/HELP.md sha256:47cc6249259b10d9
- .socle/engine/socle/adapters/python.toml sha256:a468c2d3b91e3257
- .socle/engine/socle/archive.py sha256:8c29f4219e18556f
- .socle/engine/socle/checks_memory.py sha256:e1cf264094b0fec6
- .socle/engine/socle/cli.py sha256:0251b01845ca8ce0
- .socle/engine/socle/config.py sha256:b1a9a29b1f28f41f
- .socle/engine/socle/handoff.py sha256:38ffa5d1d01079dc
- .socle/engine/socle/hooks.py sha256:37b0d3f11eaeb0aa
- .socle/engine/socle/language.py sha256:d3977f9369e1f974
- .socle/engine/socle/memory.py sha256:82f1587d09143aba
- .socle/engine/socle/messages_en.py sha256:a850073b93c25f3a
- .socle/engine/socle/roadmap.py sha256:65038c8a9d32c84d
- .socle/engine/socle/selftest.py sha256:88fb31950fdb59cc
- .socle/engine/socle/state.py sha256:0762be551054ad8c
- .socle/engine/socle/templates/AGENTS.en.md sha256:5b298d9c7f163f44
- .socle/engine/socle/templates/AGENTS.md sha256:6908a2ffc2cdb036
- .socle/engine/socle/templates/skills/socle-batch/SKILL.en.md sha256:50242b15e78834b0
- .socle/engine/socle/templates/skills/socle-batch/SKILL.md sha256:488183fa88e0f3eb
- .socle/engine/socle/templates/skills/socle-handoff/SKILL.en.md sha256:498c381bd3471554
- .socle/engine/socle/templates/skills/socle-handoff/SKILL.md sha256:5c97db355b65c548
- .socle/engine/socle/templates/skills/socle-request/SKILL.en.md sha256:5d93df075c16cfd6
- .socle/engine/socle/templates/skills/socle-request/SKILL.md sha256:224ecb95f2f82be7
- .socle/engine/socle/verification.py sha256:881be51c67b3e124

Relevé d'après : besoin B-0086, tâche T-0012. Le texte de Théo n'est recopié en entier que dans la tâche (voir la gêne 2).

Refus des hooks pendant la mise à jour : aucun. Journal local des hooks : 0 ligne Refus sur 87 déclenchements ; le contrôle de fin de tour a tiré une fois, sans refus.

Clôtures : aucune pendant la mise à jour, donc rien à rapporter sur une clôture qui coûterait plus d'un geste.

La porte
- socle verify --fast --redo : passe, 135 s.
- socle ci : 418 s, en échec sur le seul protege.fichiers tant que D-0037 n'avait pas de réponse ; relancé après la réponse : résultat à suivre.
- tools/verify.sh --rapide : passe, 139 s.

État après le push des fichiers protégés
- CI       : Socle : failure sur 00338fa (protege.fichiers, avant la réponse à D-0037)
- branche  : main — CI du socle exigée avant fusion ; revue des propriétaires du code non exigée ; push forcé refusé ; suppression refusée
- Il donne deux choses à Théo : la décision D-0037 (validée depuis) et l'action B-0077.

Gênes, chacune avec ce que je demande
1. La pull request de la passation est sur une autre branche que celle de la session. La passation était dans la PR 328, sur ccr-94c5c7a9-gvtsxx, et la session neuve ne pousse que sur ccr-4f3734d2-sqpiqk. Le skill socle-handoff dit à la fois « le premier commit retire la passation, poussé aussitôt » et « continue la pull request ouverte de sa branche » : les deux étaient impossibles. J'ai fusionné la PR 328 à CI verte, puis retiré la passation sur la nouvelle branche ; la garde refuse ensuite bien une double reprise depuis main. Demande : que le skill dise cette voie quand la branche de la PR n'est pas celle de la session.
2. Le prompt demande que le besoin et la tâche recopient la section entière, mais docs.copie refuse un même paragraphe dans deux entrées (comme le 28 nov.). Une fois le texte mis dans la seule tâche, celle-ci dépassait le budget de 8 000 octets (8 420) au premier verify : un appel de plus, et mon préambule rogné, le texte de Théo pesant à lui seul environ 7 000 octets. Demande : que le prompt demande le texte dans la tâche seule, ou que le budget ne compte pas un texte de l'humain cité.
3. La porte demande que « socle ci passe », ce qui est impossible avant la réponse à la demande des fichiers protégés : protege.fichiers échoue par construction. Demande : que la porte dise « passe hors protege.fichiers, en attente de la demande », ou se lance après la réponse.
4. Le prompt fait vérifier une liste [adoption.tolerated] qui n'existe pas dans chess (seulement [adoption] warn_only = []). Demande : nommer la vérification sous une forme qui vaut aussi pour un projet sans tolérés.
5. La porte lance trois fois les mêmes étapes. socle verify --fast --redo (135 s) et tools/verify.sh --rapide (139 s) lancent les mêmes, l'adaptateur de chess faisant de l'une l'autre ; socle ci les relance avec celles du job Moteur et l'auto-test (418 s). Cela fait environ onze minutes, dont une bonne part redite. Demande : une porte qui ne lance chaque étape qu'une fois, ou qui dise laquelle suffit.
```

## Le tri

Revu de façon critique (C-0029), chaque gêne vérifiée contre le code et
le prompt ; ce dépôt ne lit pas celui de chess (C-0011) : le compte
rendu fait foi. Théo demande s'il y a un point bloquant qui demande une
remise à jour : aucun.

**Le moteur reçu est le bon.** L'empreinte du verrou, recalculée ici
comme l'installeur la calcule sur le moteur de `e0f31788`, dernier
commit qui change `engine/` avant la fusion de #128, donne
`sha256:f175409d1fdc9935` sur 106 fichiers ; celle de son parent
diffère. Chess a toutes les notes jusqu'à `2026-11-29-f`, la dernière
publiée. La constante `MOTEUR_DE_CHESS` de
`tests/test_mise_a_jour_rejouee.py` avance à ce commit dans le premier
lot qui change `engine/` (B-0368).

**Ce qui reste ouvert dans chess** : le résultat de `socle ci` relancé
après la réponse à D-0037, et la CI de la pull request 329 sur son
dernier commit ; Théo la fusionne, comme le prompt le dit. Le relevé
d'après (B-0086 et T-0012 de chess) se fera sur la première séance
ordinaire qui suit.

Les cinq gênes :

1. **La pull request de la passation sur la branche d'une autre
   session** : B-0400, dans JA-0006. Fondée, et plus large que chess ne
   le dit : sous la politique par défaut, où l'agent ne fusionne pas,
   chaque reprise d'une passation en session cloud la rencontre ;
   l'atelier l'a déjà prise le 26 novembre (#109, J-2026-11-26-AV), sans
   que le skill du produit l'apprenne. Elle ne demande pas de remise à
   jour : la voie de chess, la fusion à CI verte puis le retrait sur sa
   propre branche, est sans doute celle que le skill dira, et sa
   correction lui parviendra avec la prochaine mise à jour.
2. **Le relevé recopié dans deux entrées** : une faute du prompt, qui
   revient. Le skill `delegate-lot` portait la règle depuis le
   28 novembre (J-2026-11-28-A), et L-0064 l'a enfreinte en ajoutant la
   section du relevé (J-2026-11-29-AC) ; sa revue ne l'a pas vue.
   Corrigé : la tâche seule recopie, le besoin renvoie ; un texte à
   recopier tient en 5 000 octets, la section en faisant 6 597 pour un
   budget de 8 000 ; la revue d'un lot qui change le prompt le relit
   contre ces règles. La seconde demande s'écarte : le texte est celui de
   l'atelier, non de Théo, et le budget garde l'entrée lisible à chaque
   lecture ; elle a coûté un appel.
3. **La porte avant la réponse** : une faute du prompt. La porte se
   lance désormais une fois la réponse consignée et poussée.
4. **La liste des tolérés absente** : une faute du prompt. La
   vérification nomme la section `[adoption]` des garde-fous, ses
   constats tolérés compris s'il en a.
5. **La porte triple** : une faute du prompt. `socle ci` lance toutes
   les étapes de l'adaptateur, sans mode rapide ni cache, puis les
   contrôles contre la base et l'auto-test (`cmd_ci`,
   `engine/socle/cli.py`) : il couvre les deux autres commandes. La porte
   est `socle ci` seul, environ sept minutes au lieu de onze.

**La convergence.** Les retours qui ont suivi la mise à jour du
26 novembre avaient ouvert dix-sept besoins dans JA-0006 ; celle du 28
en a ouvert un, son relevé d'après quatre. Celle-ci en ouvre un au
produit, et montre quatre fautes du prompt de l'atelier, corrigées dans
ce tri.
