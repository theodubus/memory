<!-- socle: couche=decisions zone=publique -->
# ADR-0141 — La session cloud se nomme à la première action de son premier tour, dans socle-resume à octets constants ; le renommage des sessions finies, une étape de la garde imprimée quand l'adresse du dépôt se déduit

> statut : acceptée · date : 2026-12-15 · source : B-0447@aed66517, B-0446@b6f573a7, T-0295@e755408a, D-0289@d16b6147, D-0294@f479ea77, ADR-0138@4d378b48, ADR-0139@403b0c63, B-0428@37691b19, D-0295@dc2b02c3 · lu : decisions@fac6e3a6

## Contexte

`socle-resume` fait nommer la session à la fin de chaque tour qui agit
(ADR-0138) : un premier tour long reste sans nom tant qu'il dure, et un
tour que l'humain interrompt ne la nomme jamais. Théo veut le nom dès
qu'on commence à travailler (D-0294). D-0289 fixe la place et les
octets d'une règle avant sa tâche : le gabarit français du skill fait
9 398 octets, 2 sous la marge de 600 qu'exige
`test_chaque_skill_du_produit_laisse_sa_marge_sous_son_plafond`. La
garde d'une reprise pourrait imprimer le nom, sans octet de skill, mais
une session qui ne reprend rien n'a que le skill.

Le renommage des sessions finies (B-0446) a reçu sa place au découpage
de T-0295 : une étape `renommer` de la garde, après `chaine`, dont le
moteur remplit le dépôt. Une clé de plus change la liste qu'attend
`test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres`,
une valeur attendue (B-0428) ; ADR-0139 avait logé l'archivage de la
chaîne dans le texte de `chaine` pour l'éviter, faute de paramètre à
remplir. Ici, deux paramètres se calculent.

## Décision

Le nom au premier tour : une étape 3 de « Au début de chaque tour où
l'agent agit », dans `socle-resume` : au premier tour, nommer la session
par la sortie de `socle session-title running "<sujet>"`, l'outil et la
commande cités là seulement ; la phrase de la fin de tour ne garde que
le renommage, son statut, son lot ou son sujet changés. Une règle pour
toute session, qu'elle reprenne une passation ou non ; la garde
n'imprime pas de nom ▶️, qui la redirait. Le gabarit français reste à
9 398 octets, l'anglais passe à 8 981.

Le renommage des sessions finies : l'étape `renommer`, son texte dans le
gabarit des étapes, ses paramètres `depot` (`sessions.depot`, le morceau
que portent les noms) et `adresse` (`links.url_depot`), que les sources
de chaque candidate doivent porter. La garde ne l'imprime que si
l'adresse se déduit : sans elle, aucune session cloud n'a le dépôt pour
source, et la vérification n'aurait rien à comparer. Les tests de la
garde, sur des dépôts d'essai sans adresse, gardent leurs étapes ; la
liste des clés du gabarit change, sous la demande D-0295.

## Conséquences

Un premier tour qui agit coûte un appel de plus ; les suivants, comme
avant. La marge de `socle-resume` reste de 2 octets : la prochaine règle
du skill se paie d'une phrase retirée, ou de la demande de relever le
plafond (D-0289). Une reprise coûte, en session cloud, la liste des
sessions, une lecture par candidate et un renommage chacune. Un projet
dont l'adresse ne se déduit pas ne renomme rien. Défaire : retirer
l'étape 3 et rendre sa phrase à la fin de tour ; retirer la clé
`renommer` du module, du gabarit et du test.
