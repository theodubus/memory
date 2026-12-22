# La mise à jour d'Alarme du 22 décembre 2026, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier, avec celui de
chess (J-2026-12-22-AK). Le texte est celui d'Alarme, tel quel, dans un bloc :
ses chemins et ses identifiants sont ceux d'Alarme.

````text
Mise à jour

« mise à jour : moteur 0.2.0 (dernière note 2026-12-21-n) → 0.3.0 (dernière note 2026-12-22-j) »

Notes reçues en entier, et ce que chacune a fait faire

• 2026-12-22-i, « Le trou de gabarit d'une entrée déjà poussée se remplit ou se retire » : j'ai cherché une entrée de mémoire restée vide. Il n'y en a aucune, donc rien à corriger.
• Les dix autres, de 2026-12-21-o à 2026-12-22-j, sont marquées « À faire : rien ». Je les ai lues, elles n'ont rien fait faire.

Fichiers protégés changés (28)

• Skills : .claude/skills/socle-handoff/SKILL.md et .claude/skills/socle-update/SKILL.md.
• Verrou : .socle/engine.lock.
• Moteur : 25 fichiers dans .socle/engine/socle/, dont un nouveau, versions.py. La liste complète est dans D-0024.

Refus du hook (1)

Motif : « attente au premier plan (une boucle qui dort 20 secondes à chaque tour) ». Je l'ai relancée en arrière-plan. La commande :

cd /home/user/Alarme && for i in $(seq 1 27); do r=$(gh api 'repos/theodubus/Alarme/commits/81a63d5249/check-runs?per_page=50' --jq '[.check_runs[]|select(.status!="completed")]|length'); [ "$r" = 0 ] && break; sleep 20; done; date -u; gh api 'repos/theodubus/Alarme/commits/81a63d5249/check-runs?per_page=50' --jq '.check_runs[]|[.name,.status,.conclusion,.details_url]|@tsv'

Ce qui a gêné

• Auto-test long : il prend 4 minutes ici, et la CI le refait à chaque push.
• CI en double : chaque push sur la branche la lance deux fois, pour le push et pour la pull request. Avec trois push rapprochés, les exécutions se sont empilées.
• Journal plein : socle new journal a ouvert un second fichier pour décembre. Mon script visait encore le premier et a échoué ; je l'ai corrigé avant le commit.
• Départ en double : la session a reçu un message de la précédente, puis sa tâche programmée. Le travail n'a été fait qu'une fois.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier
(J-2026-12-22-AL).

- **La CI lancée deux fois, l'auto-test rejoué à chaque push** : fondé. Entre
  dans JA-0006 (B-0508).
- **Le journal ouvert dans un second fichier** : le comportement voulu, le
  premier étant plein ; `socle new journal` imprime le chemin. Écarté.
- **Le départ en double** : le travail n'a été fait qu'une fois. Écarté ; il
  revient s'il coûte un travail refait.
- **L'attente au premier plan refusée** : le refus est fondé, et dit sa voie.
  Écarté.
