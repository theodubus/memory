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
  sa cause à établir sur les faits de chess : B-0492.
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
