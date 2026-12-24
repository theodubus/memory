<!-- socle: couche=backlog zone=publique -->
# B-0523 — La garde refuse une passation saine quand un commit de la même session suit de quelques secondes son écriture, une fois sa branche fusionnée et supprimée

> statut : fait · origine : J-2026-12-23-AW · lu : backlog@d788ab6a · ref : ce commit

Vu sur turtle_survival le 23 décembre, rapporté par Théo (J-2026-12-23-AW) : `handoff check` refuse la passation de la
session d'avant, comme si une autre avait travaillé depuis. Sa passation est datée de 20 h 54 min 33 s ; le dernier commit
de contenu de la même session, de 20 h 55 min 11 s, est le parent de celui qui la porte. La pull request était fusionnée,
et la branche supprimée. Sans une session de chess qui a su l'expliquer, un simple « reprends » de Théo s'arrêtait là.

Lu dans `juger` de `engine/socle/handoff.py` : quand la branche n'existe plus, `ancetres` refuse tout ancêtre du commit de
la passation qui touche la mémoire et dont la date d'auteur suit l'heure `écrite`. Il cherche la mémoire d'une autre
session, fusionnée avant un squash ou un rebase ; il prend aussi le commit que la session fait entre `handoff write` et le
commit de la passation. Tant que la branche existe, rien ne le dit : la session qui part croit sa passation bonne.

## Satisfait quand

- [x] Une passation dont la session a commité après l'avoir écrite, puis fusionné, se reprend par « reprends »
- [x] La mémoire d'une autre session, fusionnée avant un squash ou un rebase, fait toujours refuser
