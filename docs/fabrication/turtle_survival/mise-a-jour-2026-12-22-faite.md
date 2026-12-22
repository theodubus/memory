# La mise à jour de turtle_survival du 22 décembre 2026, faite, et son tri

Théo a relancé la mise à jour, bloquée le soir même
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-soir.md`), une fois
la 0.3.0 publiée, puis a collé ce compte rendu dans la conversation de
l'atelier. Le texte est celui de turtle_survival, tel quel, dans un bloc : ses
chemins et ses identifiants sont ceux de turtle_survival.

````text
Mise à jour

• « mise à jour : moteur 0.2.0 (dernière note 2026-12-21-o) → 0.3.0 (dernière note 2026-12-22-j) ».
• Une seule note demandait un geste, 2026-12-22-i : la ligne de gabarit de J-2026-12-22-Z est retirée.
• 28 fichiers protégés changés : le moteur, son verrou, socle-handoff et socle-update.

Ce qui a gêné

1. Deux contrôles contradictoires (bloquant). memoire.gabarit exigeait de corriger une entrée déjà poussée, memoire.ajout-seul l'interdisait. Plus rien ne pouvait se pousser. Tu l'as corrigé dans la 0.3.0.
2. Mise à jour coincée. L'agent ne pouvait ni la pousser ni la défaire : le hook protège les fichiers que cite une demande, même jamais poussée. Tout n'existait que dans le conteneur.
3. Fin de tour refusée pendant l'attente que tu avais demandée. Trois refus que je ne pouvais pas corriger, d'où mes messages répétés.
4. CI rouge sur 75032e7. La ligne retirée est partie avec la demande, avant le nouveau moteur, donc l'ancien l'a refusée. Sans conséquence.
5. Script refusé pour une simple lecture, parce qu'il citait un chemin du moteur. C'était déjà noté le 8 décembre.

Les gênes 2 à 4 sont ajoutées à docs/retours-socle.md, avec ce qui les corrigerait.

Refus du hook

• git push de la première demande.
• git reset --soft suivi de git restore.
• git checkout HEAD -- <fichiers du moteur>.
• Le script python3 << de la gêne 5.

Vérifications

• Avant ta réponse, la CI d'adeddd0 n'échouait que sur protege.fichiers, comme prévu.
• Ce contrôle passe maintenant en local. La porte complète du socle et la CI du dernier commit tournent encore.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier
(J-2026-12-22-AJ). L'entrée de `turtle_survival:docs/retours-socle.md` n'a pas
été lue (C-0011@2c259378).

1. **Les deux contrôles contradictoires** : corrigé par la 0.3.0. B-0501 est
   satisfait.
2. **La mise à jour coincée** : fondé. Le tri du soir l'avait écartée comme le
   comportement voulu ; l'impasse, elle, ne l'est pas. Entre dans JA-0006
   (B-0503).
3. **La fin de tour refusée pendant l'attente** : fondé. Le hook laisse passer
   une relance sans changement, mais bloque de nouveau au tour suivant. Entre
   dans JA-0006 (B-0504).
4. **La CI rouge sur un commit** : sans conséquence, l'agent le dit lui-même,
   et propre à cette mise à jour, qui apportait la correction. Écarté.
5. **Le script refusé pour une lecture** : le refus du 8 décembre portait sur
   une écriture, un autre cas. Un appel perdu à chaque fois. En réserve
   (B-0505).

Les refus du hook sont ceux des gênes 1, 2 et 5.
