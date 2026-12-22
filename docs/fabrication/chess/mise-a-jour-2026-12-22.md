# La mise à jour de chess du 22 décembre 2026, et son tri

Théo a lancé la mise à jour par « mets à jour le socle » dans une session
de chess (D-0337), puis a collé son compte rendu dans la conversation de
l'atelier le 22 décembre (J-2026-12-22-A), avec celui de turtle_survival
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22.md`). Le texte
est celui de chess, tel quel, dans un bloc : ses chemins et ses
identifiants sont ceux de chess.

````text
La mise à jour du socle

• Ligne de l'installeur, mot pour mot : « mise à jour : moteur 0.2.0 (dernière note 2026-12-21-d) → 0.2.0 (dernière note 2026-12-21-n) ».
• Dix notes sont nouvelles, dont deux demandaient un geste :
  ◦ 2026-12-21-l : les réglages de Claude Code gagnent la fenêtre de compactage d'un million de jetons pour les modèles 5.6 et à venir. Ce fichier est compté parmi ceux à approuver.
  ◦ 2026-12-21-g : l'état signale que la mémoire canonique est à 19 988 octets sur 20 000. Avant le prochain fait, il faudra en archiver un au journal ; c'est noté dans le chantier actif et dans la passation.
• 2026-12-21-n corrige le constat 30 que tu avais transmis au socle : il ne prend plus tout le bloc impl Search pour du code de test. Les sept autres ne demandent rien.
• La politique, l'adaptateur et les garde-fous n'ont pas changé. [direction_review] every_batches reste non déclaré, à 5 par défaut.
• verify --fast passe toutes les étapes de l'adaptateur ; seul protege.fichiers échoue, en attendant ta réponse.
• Fichiers protégés changés (21) : le verrou, les réglages de Claude Code, deux skills (passation, demandes) et 17 fichiers du moteur du socle.
• Le hook a refusé trois fois, et chaque refus était fondé :
  1. Un script Python en ligne remplissait la demande et citait le chemin des réglages de Claude Code. La règle l'interdit ; j'ai réécrit la demande avec l'outil d'écriture.
  2. J'avais écrit de tête un identifiant de journal, J-2026-12-21-AR, qui n'existait pas encore. Le bon était J-2026-12-22-A.
  3. Au push, la passation citait C-0025 sans son empreinte. Je l'ai récrite avant qu'elle parte.
• Ce qui a gêné : la session d'avant reste non archivée à chaque reprise programmée. Je ne l'ai pas encore noté dans .socle/retours.md.

Le match de T-0095 : les quatre runs tournent depuis 22 h 13, heure de Paris. Le balayage de mutation du mardi n'était pas encore parti à 1 h 03 ; GitHub retarde souvent ce planifié de plusieurs heures.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier.

- **La session d'avant non archivée à chaque reprise programmée** : la
  gêne que Théo avait nommée lui-même, corrigée trois fois (B-0441,
  B-0469, B-0480). Dans l'atelier, chaque reprise programmée depuis le 21
  décembre a archivé la session d'avant : la cause est propre à ce que
  chess y trouve, et le compte rendu ne la dit pas. Entre dans JA-0006,
  sa cause à établir sur les faits de chess : B-0492. Établie depuis, sur
  sa réponse, plus bas.
- **La mémoire canonique à 19 988 octets sur 20 000** : l'état l'a dit
  avant le refus, ce que B-0405 devait apporter. Rien à faire.
- **Le constat 30** : corrigé (B-0490), et chess l'a reçu.
- **Les trois refus du hook** : fondés, chess le dit lui-même. Le
  troisième, une consigne citée sans son empreinte, est le constat 16
  revu : un appel, comme les deux fois d'avant. Écartés.
- **`[direction_review] every_batches`** : écarté, comme le 21 décembre.
- **La note `2026-12-21-o`**, publiée après cette mise à jour : chess ne
  l'a pas (les consignes passent avant les titres des faits au
  démarrage). Il la recevra à sa prochaine mise à jour.

## La réponse de chess sur la session non archivée

Demandée par l'atelier dans B-0492, collée par Théo le même jour
(J-2026-12-22-D), telle quelle.

````text
1. get_session(session_01Mr1cCfNvKFQf55Vs4ZFNaD), lu le 22/12/2026 après 07:28 UTC
   session_status     : SESSION_STATUS_IDLE
   status_bucket      : SESSION_STATUS_BUCKET_BLOCKED
   unpushed_work      : false
   parent_session_id  : session_01Mr1cCfCjP2boaH9pYKMafa
   titre              : ✅ 22/12 00h44 · chess · socle à jour, #423 attend D-0098 → 03h25
   (autres champs utiles : connection_status disconnected ; post_turn_summary.status_category need_input ; open_ask présent, posé à 2026-12-22T00:12:00.736Z : « Approuves-tu les 21 fichiers protégés de la mise à jour du socle (D-0098) ? »)

2. list_triggers (limit 100, activés ou non) : aucune tâche ne vise session_01Mr1cCfNvKFQf55Vs4ZFNaD.
   Le compte en a trois, toutes désactivées, et toutes visent session_01Mr1cCgY9iLk13oGwBWf9fe.

3. archive_session : non appelé, ni sur elle ni sur une autre session.
   Étape appliquée : l'étape 4 de la garde, puisque la session avait été réveillée par la tâche programmée (chaîne 2). Son texte : « Réveillée par elle, archiver (`archive_session`) les sessions terminées de sa chaîne : de créatrice en créatrice (`parent_session_id` de `get_session`), jusqu'à la première archivée ou sans créatrice, chacune dont `status_bucket` est `completed`, sans travail non poussé (`unpushed_work`), qu'archiver perdrait avec son conteneur, et qu'aucune tâche programmée ne vise (`list_triggers`) »
   Condition qui a bloqué : `status_bucket` est `completed`.
   Valeurs lues vers 02:26 UTC :
     - session_01Mr1cCfNvKFQf55Vs4ZFNaD : status_bucket SESSION_STATUS_BUCKET_BLOCKED, session_status SESSION_STATUS_IDLE, unpushed_work false, aucune tâche programmée.
     - sa créatrice session_01Mr1cCfCjP2boaH9pYKMafa : status_bucket SESSION_STATUS_BUCKET_REVIEW_READY, unpushed_work false, donc non archivée non plus.
     - la créatrice suivante, session_01Mr1cCe7gkkLANpcRsScfdM : déjà SESSION_STATUS_ARCHIVED, fin de la remontée.
   L'étape 5 admet aussi `blocked`, mais seulement pour une reprise demandée par l'humain.
   Je n'ai pas non plus appliqué l'étape 6, pour deux raisons :
     - elle ne renomme que les titres en ✋ ou ▶️, et celui-ci est déjà en ✅ ;
     - je l'ai lue comme réservée aux sessions « que la chaîne n'atteint pas, quand une session de la remontée est introuvable ou sans créatrice ». Or la chaîne atteignait ces deux sessions.

Si tu veux une lecture large, ma lecture de l'étape 6 est à discuter : « aux mêmes conditions » y inclut blocked, et rien n'y exclut explicitement les sessions que la chaîne atteint. Avec cette lecture, les deux sessions auraient été archivées.
````

Le texte est donc en cause, pas la plateforme. L'étape de la chaîne ne
prend que `completed` ; celle qui balaie le projet prenait ces deux
sessions, mais son texte se lisait comme réservé à une chaîne cassée. Il
nomme maintenant les sessions que l'étape de la chaîne a laissées (T-0343,
ADR-0158).
