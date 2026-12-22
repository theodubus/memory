# La mise à jour de chess du 22 décembre 2026 au soir, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier, avec celui
d'Alarme (J-2026-12-22-AK). Le texte est celui de chess, tel quel, dans un
bloc : ses chemins et ses identifiants sont ceux de chess.

````text
Compte rendu de la mise à jour du socle

La ligne de l'installeur

« mise à jour : moteur 0.2.0 (dernière note 2026-12-21-n) → 0.3.0 (dernière note 2026-12-22-j) »

Les notes reçues en entier

Une seule : 2026-12-22-i, « Le trou de gabarit d'une entrée déjà poussée se remplit ou se retire ». Elle n'a rien fait faire, car memoire.gabarit ne refuse aucune entrée de chess. Les dix autres (2026-12-21-o, puis 2026-12-22-a à h, et j) ne demandent rien.

Les fichiers protégés changés (28)

• Le verrou : .socle/engine.lock
• Les skills, dans .claude/skills/ : socle-handoff et socle-update
• Le code du moteur, 15 fichiers dans .socle/engine/socle/ : __init__, branches, checks_memory, checks_ratchet, cli, config, handoff, hooks, human, installer, messages_en, selftest, state et versions (nouveau), tous en .py, plus FORMAT.md
• L'aide et les notes, 4 fichiers au même endroit : HELP et CHANGES, en français et en anglais
• Les gabarits, 6 fichiers dans templates/ : handoff-steps, socle-handoff et socle-update, en français et en anglais

Les refus du hook

Un seul, de PreToolUse : « écriture d'un fichier protégé (.socle/engine/socle/CHANGES.md…) ». La commande était un script Python en ligne, qui ne faisait que lire les notes :

python3 - <<'E'
import re
t=open('.socle/engine/socle/CHANGES.md').read()
i=t.index('## 2026-12-22-j'); j=t.index('## 2026-12-21-n')
print(t[i:j])
E

Ce qui a gêné

• Le refus ci-dessus : le hook ne distingue pas une lecture d'une écriture dans un script en ligne. Je suis passé par sed.
• Le push des fichiers protégés : environ cinq minutes, parce qu'il rejoue les tests que verify --fast venait de passer sur le même moteur.
• La ligne « !! coupé » au démarrage : le skill demande qu'il n'y en ait pas, et l'état en imprime une. Elle y était déjà avant la mise à jour, à cause du nombre de tâches prêtes. Rien n'est perdu, socle state --short donne tout.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier
(J-2026-12-22-AL).

- **Le script qui ne faisait que lire les notes, refusé** : fondé, au prix d'un
  appel. Le skill de mise à jour dit maintenant par quoi les lire (B-0507) ; le
  hook reste en réserve (B-0505).
- **La ligne « !! coupé » que le skill refuse** : fondé, la consigne du skill
  était fausse pour un projet dont l'état se coupe d'ordinaire. Entre dans
  JA-0006 (B-0507).
- **Les tests rejoués au push** : le moteur ne les rejoue pas sur un contenu
  déjà vérifié, hors de la mémoire (B-0086). Un autre fichier avait donc changé
  entre les deux, ou la vérification n'était pas complète ; le compte rendu ne
  le dit pas. Écarté ; il revient avec la sortie du push.
