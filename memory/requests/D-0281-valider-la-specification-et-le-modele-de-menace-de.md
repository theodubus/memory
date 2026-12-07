<!-- socle: couche=demandes zone=publique -->
# D-0281 — Valider la spécification et le modèle de menace de B-0428 : en mode amont, le contrôle des valeurs attendues laisse changer sans validation un test qui ne perd que des phrases du gabarit d'AGENTS.md ou du guide ; les étapes de la reprise passent dans un gabarit texte, et huit tests de la garde les attendent par leur clé

> date : 2026-12-07

## Décision demandée

Valider la spécification et le modèle de menace du besoin B-0428, qui assouplissent un contrôle, et autoriser le changement des huit tests de la garde de la passation nommés plus bas.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un agent de code travaille seul sur un projet, comme chess ou turtle_survival, deux projets qui l'utilisent : sa mémoire, ses procédures (les skills), les contrôles qui jugent son travail, et la section qu'il écrit dans le fichier d'instructions `AGENTS.md` d'un projet. Son moteur est le code Python de ces contrôles ; ses gabarits, les textes qu'il pose dans un projet.

**Le chantier.** Le 5 décembre, tu as fait reprendre le socle sur les retours de ces deux projets. Le 7 décembre, à la revue de cap (un bilan, tous les trois lots de travail, de ce qui avance vers le but), tu as retenu la suggestion de ne plus valider toi-même les changements de phrases que l'agent lit, comme tu l'avais voulu le 25 novembre pour le texte des skills, dont tu disais que l'expérience juge mieux que toi. Assouplir un contrôle passe par une spécification, son modèle de menace (ce que l'agent pourrait en abuser, ce qui l'en empêche), puis cette demande.

**La question.** La spécification est écrite ; elle s'écarte de la suggestion sur deux points (plus bas), et une partie change huit tests une fois : il te revient de la valider.

**Aujourd'hui.** Le contrôle des valeurs attendues (`tests.attendus`) refuse, sans ta validation, un test supprimé ou une assertion changée. Depuis le 25 novembre, dans ce dépôt seul (le mode amont, où l'agent écrit le moteur ; chess est en mode projet), une exception : l'assertion d'un test qui lit le texte d'un skill peut changer si les phrases qu'elle perd ont quitté le gabarit du skill, sauf une phrase que le moteur imprime, qui est un comportement.

**La spécification.**

1. L'exception s'étend au gabarit d'`AGENTS.md` et au guide (`HELP.md`, le manuel du socle), en français et en anglais. Le gabarit a dix sections ; huit y entrent (le démarrage, la mémoire, les demandes, la lecture de la mémoire, les skills, la livraison, avant de conclure, ce qui tourne seul). Premier écart avec la suggestion : deux restent sous ta validation, « Politique d'autonomie » et « Ne jamais », qui disent les règles qu'aucun script n'applique, et dont des tests figent des phrases. Comme la suggestion le prévoyait, une phrase d'un format que tu as validé (`FORMAT.md`, les gabarits des demandes et des questions, les notes de version) fait aussi refuser le test, comme une phrase du moteur.
2. Les étapes de la reprise sortent du code vers un gabarit texte. Elles sont ce qu'imprime la garde de la passation, la commande qui vérifie, quand une session neuve reprend le travail d'une autre, qu'il n'est pas repris deux fois. Second écart : leurs tests ne sont pas jugés sur leurs phrases, que leurs paramètres remplis (« travail est la branche d'une autre session ») ne laissent pas retrouver dans le gabarit ; ils ne recopient plus le texte. Exemple, `test_sur_la_branche_d_une_autre_session_la_voie_d_adr_0129` : aujourd'hui, il attend quatre lignes recopiées, dont « 2. Premier commit : retirer memory/handoff.md, puis le pousser aussitôt. » ; ensuite, il attendra une suite de clés, par exemple `autre-branche`, `premier-commit`, `prune-apres-fusion`, `chaine`, avec leurs paramètres (`branche="travail"`), et comparera la sortie au texte qu'une aide du test tire du gabarit pour ces clés. Changer le texte d'une étape ne change alors aucun test ; faire choisir à la garde une autre étape dans un cas change une clé du test, refusé sans ta validation.
3. Écartée : l'option de la revue, qu'une validation couvre tout test qui affirme encore la forme qu'elle remplace. Elle n'aurait évité qu'une demande sur les 280 du projet.

**Le modèle de menace.** L'agent pourrait (a) changer, avec son test, une règle du gabarit ou du guide que tu as décidée ; (b) affaiblir le test d'un comportement en le faisant passer pour du texte ; (c) changer ce que fait la garde sous couvert du texte d'une étape. Fermé : (b), assertion par assertion, une phrase du moteur ou d'un format refuse, une assertion sans phrase aussi ; (c), le choix de l'étape est une clé ; (a), pour les deux sections gardées. Ouvert et accepté : (a) pour les huit autres sections et le guide, que l'agent peut déjà modifier dans ce dépôt, seuls quelques tests en figeant des phrases : une règle que tu as décidée ne change que par ta décision, que le lot cite ; et le texte d'une étape peut dire autre chose que ce que fait la garde, comme un skill. Les deux se jugent à la revue du lot : un relecteur sans contexte, un autre agent, pour un lot qui change un contrôle ou passe 150 lignes ; l'agent lui-même sinon. Aucun contrôle mécanique. Chez chess, rien ne change.

**Le gain, recompté.** La revue citait cinq autorisations de valeurs attendues, demandées du 5 au 7 décembre. Deux tombent sous ce besoin, sur les étapes de la garde (les 6 et 7 décembre), dont l'une a coûté une relecture à froid de 74 000 jetons et une correction. Les trois autres restent dues : l'une change le verdict d'un contrôle, deux un format que tu avais validé. Une autre, du 5 décembre, sur la phrase de la reprise du gabarit d'`AGENTS.md`, y tombe aussi. Ensuite, deux tâches en profitent : une autre phrase du gabarit à remplacer (« partie d'une passation que sa garde accepte, elle y continue »), la seconde suggestion de la revue ; et, dans le guide, le seuil fixe de 150 000 jetons au-delà duquel une session passe la main, que ta décision du 7 décembre remplace par la taille du lot suivant. L'option « sans les étapes » n'aurait évité aucune des cinq : seulement celle du 5 décembre et ces deux tâches.

**Les tests qui changent une fois** (`tests/test_passation.py`), du texte recopié aux clés, la sortie restant la même :

- `test_la_commande_ecrit_la_passation_puis_la_trouve_et_juge_sa_garde`
- `test_les_messages_dans_la_langue_de_la_memoire`
- `test_sur_la_branche_de_travail_la_pull_request_devient_la_sienne`
- `test_sur_la_branche_d_une_autre_session_la_voie_d_adr_0129`
- `test_sur_la_branche_d_une_autre_session_sans_pull_request_ouverte_la_session_ouvre_la_sienne`
- `test_fusionnee_la_branche_de_la_session_repart_de_la_branche_par_defaut`
- `test_la_tete_locale_en_retard_lit_d_abord_ce_qui_change`
- `test_les_reveils_sur_les_remises_a_zero_encore_a_venir`

et la constante `CHAINE` du même fichier, le texte d'une étape.

## Éléments cités

- B-0428@bd7e51c6 — le besoin, avec sa spécification et son modèle de menace.
- T-0275@5efe0146 — la tâche qui fera le changement, une fois cette demande validée.
- D-0279@36a80a54 — la suggestion de la revue de cap que tu as retenue le 7 décembre.
- ADR-0110@5263f8fb — la décision du 25 novembre qui exempte le texte des skills.
- ADR-0111@181e2ff2 — sa précision : un test qui lit un skill, assertion par assertion, hors des phrases du moteur.
- D-0269@caabae1e et D-0277@01643c65 — les deux autorisations sur les étapes de la garde que la règle aurait évitées.
- D-0265@c1e77bec — l'autorisation du 5 décembre sur la phrase de la reprise du gabarit.
- B-0427@f27bacd3 — le seuil de 150 000 jetons à remplacer, dont un test du guide attend cette règle.

## Où regarder

- [B-0428, « Spécification » et « Modèle de menace »](https://github.com/theodubus/memory/blob/98826748bcde0842ec573ed4bb2e8f518c5a2126/memory/backlog/B-0428-en-mode-amont-un-test-qui-ne-perd-que-des-phrases.md#L28-L104) : que les deux sections gardées sont celles qu'il te faut garder.
- [Le gabarit d'AGENTS.md](https://github.com/theodubus/memory/blob/d19de3484ffe86886021f1794d5f452a90dab697/engine/socle/templates/AGENTS.md) : ses dix sections, titrées `###`.
- [tests/test_passation.py, lignes 655 à 930](https://github.com/theodubus/memory/blob/d19de3484ffe86886021f1794d5f452a90dab697/tests/test_passation.py#L655-L930) : les huit tests, qui recopient aujourd'hui le texte des étapes.

## Options

- **Valider** : la spécification entière. Effort : environ 200 lignes de code et de tests, une revue par un relecteur sans contexte. Risque : celui de (a), ouvert. Réversible : retirer les textes ajoutés à l'exception ; le gabarit des étapes peut rester.
- **Sans les étapes** : le gabarit d'`AGENTS.md` et le guide seuls ; les étapes restent dans le code, sous ta validation, et les huit tests ne changent pas. Effort : une quarantaine de lignes. Même risque. Réversible de même.
- **Refuser** : rien ne change ; B-0428 s'abandonne.

## Conséquences

- Si tu valides : T-0275 entre au prochain lot ; les deux tâches qui en profitent suivent sans autre demande.
- Sans les étapes : T-0275 se réduit ; le critère des étapes de B-0428 s'abandonne, cette réponse pour raison.
- Si tu refuses : B-0428 s'abandonne ; les deux tâches demandent chacune leur autorisation.
- Sans réponse : T-0275 et la phrase à remplacer attendent ; le reste du lot avance.

## Recommandation

Valider. Vérifié : le recompte, sur les demandes elles-mêmes ; les phrases figées des deux sections gardées (6 et 14 passages de 30 caractères retrouvés tels quels dans les tests) ; les paramètres remplis des huit tests. Supposé : l'effort ; et que le texte des étapes changera encore, comme les 6 et 7 décembre, ce qui fait la valeur de leur partie.

## Réponses possibles

- `valider` — la spécification entière ; T-0275 se fait, les huit tests et `CHAINE` changent une fois
- `sans-les-etapes` — le gabarit d'`AGENTS.md` et le guide seuls ; les huit tests ne changent pas
- `refuser` — B-0428 s'abandonne
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
