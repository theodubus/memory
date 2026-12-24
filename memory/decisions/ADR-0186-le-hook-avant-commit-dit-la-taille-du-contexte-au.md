<!-- socle: couche=decisions zone=publique -->
# ADR-0186 — Le hook avant commit dit la taille du contexte au-delà du seuil d'ADR-0140, en une ligne, sans refuser ; il nomme la conversation principale, faute de reconnaître un sous-agent (complète ADR-0140)

> statut : acceptée · date : 2026-12-24 · source : B-0526@0fe5a0f5, T-0393@9f7c1b50, ADR-0140@ef24a788, ADR-0098@3081a5ed, F-0029@9d18bda8, J-2026-12-24-D@d1e71341 · lu : decisions@d935fe16

## Contexte

Chez turtle_survival, le 24 décembre, une session est passée de 85 000 à 700 000 jetons en un lot (J-2026-12-24-D@d1e71341).
L'alerte d'ADR-0140@ef24a788 vient à la fin du tour, et un lot mené sans l'humain tient en un seul : elle arrive quand il n'y a
plus rien à épargner. ADR-0098@3081a5ed ne laisse changer le hook de l'agent que sur une preuve d'usage ; celle-ci en est une,
et c'est le hook git avant commit qui change, sans rien refuser de plus.

Deux inconnues : ce que coûte la lecture d'une longue transcription à chaque commit, et ce qui distingue le commit d'un
sous-agent, qui porte la session de l'agent qui l'a lancé (F-0029@9d18bda8).

Mesuré le 24 décembre, dans une session de ce dépôt à 407 076 jetons, 87 279 à son premier appel : sa transcription, de
2,6 Mo, se lit en 0,015 s. Recopiée bout à bout, elle se lit en 0,14 s à 26 Mo, 0,35 s à 66 Mo et 0,74 s à 132 Mo.

L'environnement d'une commande de sous-agent, lu dans la même session sous Claude Code 2.1.358 : `CLAUDE_CODE_SESSION_ID` y est
celui de la conversation principale, et aucune variable ne nomme le sous-agent. `CLAUDE_CODE_CHILD_SESSION` y vaut 1, mais les
messages du programme de Claude Code la décrivent comme la marque de toute commande qu'il lance.

## Décision

1. **Le hook avant commit, le commit accepté, dit le contexte en une ligne** au-delà du seuil d'ADR-0140, à chaque commit : la
   taille au dernier appel, celle au premier, et quoi faire, confier la suite à un sous-agent, ou finir la tâche, ranger et
   passer la main.
2. **La transcription est celle que nomme `CLAUDE_CODE_SESSION_ID`**, dans le dossier de Claude Code pour ce projet, et aucune
   autre : la plus récente du dossier pourrait être celle d'une autre session. Absente ou étrange, le hook se tait.
3. **Elle se lit en entier** : une lecture des deux bouts du fichier n'épargnerait rien de sensible en deçà de 100 Mo.
4. **La ligne parle de « la conversation principale » et dit qu'un sous-agent n'est pas concerné.** Dans une copie isolée, la
   façon de faire de `socle-batch`, le chemin du projet n'est pas celui de la session : aucune transcription, rien n'est dit.

Écartés : ne le dire qu'une fois par session, quand un lot peut encore doubler de taille ensuite ; reconnaître le sous-agent en
cherchant quelle transcription porte la commande en cours, sur un format que Claude Code change sans prévenir.

## Conséquences

Une conversation principale qui travaille elle-même dans un autre worktree ne lit rien avant sa fin de tour. Un agent lancé
dans la copie principale lit une ligne qui ne le concerne pas, et qui le dit. Se défait en retirant l'appel de
`ligne_du_contexte` dans `git_pre_commit`.
