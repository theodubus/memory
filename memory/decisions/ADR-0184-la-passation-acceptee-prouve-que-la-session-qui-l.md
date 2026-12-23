<!-- socle: couche=decisions zone=publique -->
# ADR-0184 — La passation acceptée prouve que la session qui l'a écrite a tout remis : elle s'archive même en attente, et ses commits ne passent plus pour ceux d'une autre (amende ADR-0139 et ADR-0148)

> statut : acceptée · date : 2026-12-23 · source : B-0522@6174b85f, B-0523@8440a79b, ADR-0139@403b0c63, ADR-0148@bb512df0, ADR-0158@2da80654, J-2026-12-23-AY@1433ace5 · lu : decisions@6353d672

## Contexte

Théo a vu deux fois une session qui avait passé la main rester dans sa liste (B-0522@6174b85f). ADR-0139@403b0c63
et ADR-0148@bb512df0 la tiennent aux conditions de toute session : terminée, sans `unpushed_work`, qu'aucune tâche
programmée ne vise. Or `unpushed_work` se relit en retard, et une session qui attend encore une CI passe pour une session
qui travaille. Et la garde a refusé une passation saine sur turtle_survival (B-0523@8440a79b) : un commit que la session
avait fait entre `handoff write` et le commit de la passation passait pour celui d'une autre, une fois la branche
fusionnée et supprimée.

Les deux défauts oublient la même chose : `socle-handoff` commite la passation en dernier, tout étant poussé. Son commit
dit ce que la session a remis, et ce qu'elle avait sous les yeux.

Mesuré le 23 décembre par `get_session`, sur deux sessions que la plateforme classe `working` : celle dont un tour
tournait avait `session_status` à `SESSION_STATUS_RUNNING` ; celle qui avait fini son tour et attendait une CI,
à `SESSION_STATUS_IDLE`.

## Décision

1. **La session qui a écrit la passation acceptée s'archive sans les conditions des autres** : ni `unpushed_work`, ni une
   attente, ni un rappel ou un réveil qui la vise ne la retiennent. La session qui reprend prend l'attente à son compte,
   l'archive, puis désactive ses rappels et réveils à une fois. Les autres sessions de la remontée et du balayage gardent
   leurs conditions.
2. **Trois choses la retiennent encore**, parce qu'archiver libère son conteneur : un tour qui tourne
   (`session_status`), un calcul lancé là et pas fini, une tâche récurrente que l'humain lui a donnée. Les deux premières
   se relisent à la fin du premier tour, sans l'humain.
3. **`socle-handoff` range avant d'écrire** : les branches locales de brouillon supprimées, aucun calcul laissé dans le
   conteneur, l'attente dite dans `--waiting`.
4. **La garde ne juge les ancêtres du commit de la passation que s'il est posé sur la branche par défaut même**, par un
   squash ou un rebase. Apporté par un commit de fusion, il est celui de la session, comme quand sa branche existe encore.
   Après un rebase, les commits qui nomment la même session que lui (`Claude-Session`) sont les siens.

Écartés : attendre que `unpushed_work` soit juste, sans savoir quand il se relit ; faire réécrire la passation à la session
qui part dès qu'un commit de mémoire la précède, un aller-retour de plus à chaque fois pour un cas que la garde sait
reconnaître ; relever le seuil à la date du commit de la passation, qui laisserait passer, après un squash, la mémoire
d'une autre session.

## Conséquences

La liste de l'humain ne garde que la session qui reprend. Un commit poussé après la passation la rend caduque, et la garde
la refuse : rien ne s'archive alors. Restent ouverts : après un rebase, sous un agent qui ne nomme pas sa session, le
refus demeure, du côté strict ; un squash dans une branche intermédiaire, elle-même fusionnée par un commit de fusion, ne
fait plus juger ses ancêtres, un montage qu'aucun projet n'a. Se défait dans `handoff-steps.md` et dans `trouver`.
