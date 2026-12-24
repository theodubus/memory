# La mise à jour de JustCook du 24 décembre 2026, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-24-B). Le texte est celui de JustCook, tel quel, dans un bloc : ses
chemins et ses identifiants sont ceux de JustCook.

````text
COMPTE RENDU : mise à jour du socle, JustCook

mise à jour : moteur 0.3.0 (dernière note 2026-12-22-j) → 0.3.3 (dernière note 2026-12-23-p)

Notes reçues en entier : aucune. Les 19 notes (2026-12-22-k à 2026-12-23-p)
disent « À faire : rien » ; je les ai lues, aucune n'a demandé de geste.

Fichiers protégés changés : 66
- .claude/settings.json (fusion autorisée d'avance)
- .claude/skills : socle-handoff, socle-update ; socle-private-memory supprimé
- .github/workflows/socle.yml
- .socle/engine.lock
- .socle/engine/socle : 60 fichiers, dont 4 supprimés (move.py,
  private_setup.py, les 2 gabarits de socle-private-memory)
Inchangés : politique, garde-fous, adaptateurs.
Liste complète avec empreintes : D-0068.

Refus du hook, tous dans la copie jetable de l'essai :
1. cd $S/essai/copie && … python3 -m socle install --target .
   Chemin avec une variable. La commande débranchait aussi les hooks de la
   copie ; refaite en toutes lettres, sans les débrancher.
2. git commit -q -m "fix: les quatre bloquants de la revue de la vue du stock (L-0012)"
3. git commit -q -m "Les assertions qui lisent ce que ce correctif a ajouté" -m "Dispense-doc: essai jetable"
   2 et 3 : les hooks de l'agent ne sont pas chargés dans un clone hors projet.

Ce qui a gêné :
- À cause des refus 2 et 3, le correctif redécoupé n'a pas été renvoyé dans
  la copie. Sa version de main avait passé la CI le 23 décembre.
- L'installeur avertit toujours à tort que les commandes Kotlin ne servent
  pas un module multiplateforme.
- La reprise demande toujours prune-branches malgré la consigne C-0007. Le
  socle propose le réglage prune_branches = false, que l'humain seul écrit.

Pas essayé : débloquer un commit déjà poussé par une demande validée.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier. Le dépôt de
JustCook n'a pas été lu (C-0011@2c259378).

1. **Le commit refusé dans un clone jetable** (refus 2 et 3) : le refus est
   juste au sens du socle, son texte non. Le clone a sa propre trace des hooks,
   où ceux de la session n'écrivent pas ; il ne peut pas les savoir chargés.
   Rien n'a été perdu : le correctif avait passé la CI la veille. Un essai qui
   doit commiter se fait dans un worktree du projet, dont la trace est commune.
   Écarté ; revient s'il arrête un vrai travail. Voisin de B-0379, que ce
   compte rendu ne revoit pas : il parlait d'un push.
2. **La fausse alerte Kotlin** : la même que le 22 décembre au soir. Elle ne
   bloque rien, l'agent la sait fausse, et rien ne l'a fait agir. La faire taire
   demanderait de deviner, sans lire JustCook, la forme de son build ; se tromper
   tairait la vraie alerte chez un autre projet. Écarté de nouveau ; revient si un
   agent la suit et demande à Théo un changement inutile.
3. **`prune-branches` contre une consigne** : corrigé depuis la 0.3.2 (B-0511),
   que JustCook a maintenant. Reste le réglage, que Théo seul écrit dans la
   politique de JustCook ; tant qu'il manque, la reprise continue de demander.

Le premier refus est fondé : débrancher les hooks est interdit partout.

Ce que ce compte rendu montre des besoins en usage :

- **B-0506** : il est arrivé entier, en un bloc. Reste à savoir de Théo s'il a dû
  le réclamer.
- **B-0507** : les dix-neuf notes ont été lues sans refus du hook. Il ne dit rien
  d'un état coupé : la mise à jour de chess le dira.
- **B-0521** : pas encore vu, l'essai s'étant arrêté au commit.
