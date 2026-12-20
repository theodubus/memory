<!-- socle: couche=decisions zone=publique -->
# ADR-0148 — Une reprise que l'humain demande archive la chaîne qui a écrit la passation, que nomme le trailer Claude-Session de son commit

> statut : acceptée · date : 2026-12-20 · source : B-0469@12c660af, T-0317@23a7ec6c, D-0313@a61e42d2, ADR-0139@403b0c63 · lu : decisions@327f3159

## Contexte

La session réveillée par sa passation programmée archive les sessions
terminées de sa chaîne, de créatrice en créatrice (ADR-0139@403b0c63).
Une session que l'humain ouvre pour écrire « reprends » n'a pas de
créatrice : elle n'archive rien, et la chaîne qui a écrit la passation
reste dans sa liste, la session qui attendait son geste comprise. Chez
chess, le 18 décembre, Théo l'a relevé (B-0469@12c660af, constat 24). La
reprise au prompt à copier, la fin la plus courante d'une chaîne,
échappait ainsi à l'archivage que B-0441@7babfec6 voulait à la fin d'une chaîne.

Deux choix restaient : par où la garde connaît la session qui a écrit
la passation, et si celle qui attendait l'humain (`status_bucket` à
`blocked`) s'archive.

## Décision

La garde lit la session dans le trailer `Claude-Session` que Claude
Code met au commit qui a écrit la passation (`sessions.du_commit`, sur
le commit que `_ecrite_par` trouve depuis la tête du verdict, la
passation sur sa branche comme dans la branche par défaut après sa
fusion) ; la passation ne gagne aucun champ. Avec elle, la garde imprime
après l'étape de la chaîne une étape de plus, `chaine-d-avant`, qui
nomme cette session : demandée par l'humain, la reprise l'archive si
elle ne travaille pas, `completed` ou `blocked`, puisque l'humain vient
de faire ce qu'elle attendait, sans travail non poussé ni tâche
programmée qui la vise ; puis ses créatrices, aux conditions de la
chaîne. La session en cours, que `CLAUDE_CODE_REMOTE_SESSION_ID` nomme
sous le même suffixe, n'est jamais nommée. Sans trailer, sous un autre
agent ou hors d'une session cloud, rien ne change. Les autres voies
(l'identifiant dans le texte de l'étape de la chaîne ; la session dans
la ligne d'en-tête de la garde) laissaient l'agent relire le commit, ou
liaient deux sorties : la clé de plus valait la question à Théo, qui l'a
validée (D-0313@a61e42d2).

## Conséquences

La liste des sessions de l'humain ne garde, après une reprise au prompt
à copier, que la session qui reprend. Une session qui travaille, a du
travail non poussé ou qu'une tâche programmée vise reste. Le moteur lit
un format de Claude Code, le trailer de ses commits : s'il change, la
garde ne nomme plus rien, et l'archivage redevient manuel. Se défait en
retirant l'étape du gabarit et de `etapes`, et sa clé du test des
étapes.
