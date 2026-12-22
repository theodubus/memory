# La mise à jour de turtle_survival du 22 décembre 2026 au soir, et son tri

Théo a lancé la mise à jour par « mets à jour le socle », la seconde du
jour, puis a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-22-AE). Le texte est celui de turtle_survival, tel quel, dans un
bloc : ses chemins et ses identifiants sont ceux de turtle_survival.

````text
La mise à jour du socle est installée dans cette session, mais je n'ai pas pu la pousser. Un contrôle nouveau du socle en contredit un autre, et il me faut ton accord sur une seule ligne pour continuer.

La mise à jour

• « mise à jour : moteur 0.2.0 (dernière note 2026-12-21-o) → 0.2.0 (dernière note 2026-12-22-h) ».
• Les huit notes reçues ne demandent aucun geste.
• 24 fichiers protégés changent : le moteur, son verrou et deux skills (socle-handoff, socle-update). Ta politique, l'adaptateur, la CI et les réglages de Claude Code n'ont pas bougé.
• Les tests du jeu et l'essai dans le navigateur passent avec le nouveau moteur.
• Je suis parti de la branche de la passation, qui contient déjà la mise à jour de ce matin, et non de main. C'est la voie que tu avais choisie en D-0131.

Ce qui bloque

• Le contrôle memoire.gabarit refuse les entrées de journal laissées vides. Il en a trouvé deux, poussées aujourd'hui par erreur : J-2026-12-22-W et J-2026-12-22-Z. Aucune de tes paroles n'y est perdue.
• J'ai corrigé la première. Dans la seconde, la ligne vide est suivie du vrai texte, et le contrôle d'ajout seul interdit de la retoucher une fois poussée.
• Il faut donc tolérer cette ligne. Mais la tolérance ne se commite que sous une demande déjà poussée, et le nouveau moteur refuse de pousser cette demande.

Refus du hook

• git push de la demande : refusé par memoire.gabarit.
• git reset --soft avec git restore, puis git checkout HEAD -- <les 24 fichiers>, pour défaire la mise à jour en attendant : refusés, cela te revient.
• Un script python3 << qui lisait le moteur : refusé, refait autrement.
• Je n'ai pas remis l'ancien moteur le temps du push : ç'aurait été contourner le hook.

Pour toi :

• Répondre à la question ci-dessous, ici et pas dans une session neuve : deux commits et la mise à jour n'existent que dans ce conteneur. S'il disparaît, il suffira de me redemander la mise à jour.
• Planche 11, inchangé : tes retours sur 04 bis, 05 et les pieds de 06, puis les doublons (D-0125).

Ensuite : si tu dis oui, je pousse, j'ouvre la pull request et je te donne le lien de D-0139, qui te demandera de valider les 24 fichiers. Si tu préfères corriger la contradiction dans le dépôt du socle, dis-le : je referai la mise à jour après, sans tolérance.

Acceptes-tu que j'ajoute aux garde-fous (clé adoption.warn_only, contrôle memoire.gabarit) une tolérance pour la seule ligne de gabarit restée dans l'entrée J-2026-12-22-Z du journal, à retirer une fois cette entrée dans main ?

Je ne peux ni commiter ni pousser ces changements sans toi : la demande D-0139 est bien posée, mais seulement en local, car le nouveau moteur refuse de la pousser tant que la ligne n'est pas tolérée. Cette tolérance attend ton accord, et le hook te réserve aussi la remise en état des 24 fichiers.

Pour toi : répondre à la question ci-dessous, ici, dans cette session.

Ensuite : si c'est oui, je pousse, j'ouvre la pull request et je te donne le lien de D-0139.

Acceptes-tu que j'ajoute aux garde-fous (clé adoption.warn_only, contrôle memoire.gabarit) une tolérance pour la seule ligne de gabarit restée dans l'entrée J-2026-12-22-Z du journal, à retirer une fois cette entrée dans main ?
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier.

- **`memoire.gabarit` et l'ajout seul se contredisent** : fondé, et
  bloquant. Entre dans JA-0006 (B-0501), corrigé le jour même (T-0354,
  ADR-0165).
- **La remise en état des 24 fichiers, refusée** : le comportement voulu
  (D-0098). Une demande en attente les cite, et c'est peut-être ce que
  l'humain doit y lire. JustCook l'a vu aussi le même jour ; dans les deux
  cas, l'agent ne défaisait la mise à jour que pour contourner un autre
  blocage, corrigé depuis. Écarté.
- **Le script `python3 <<` refusé** : un appel perdu, refait autrement.
  Écarté.
- **Deux entrées vides poussées dans la journée** : ce que
  `memoire.gabarit` arrête désormais. Rien à faire.
