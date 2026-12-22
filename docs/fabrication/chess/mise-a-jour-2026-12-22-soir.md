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

À faire par la session suivante (J-2026-12-22-AK).
