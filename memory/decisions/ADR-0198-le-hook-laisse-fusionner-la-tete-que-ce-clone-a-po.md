<!-- socle: couche=decisions zone=publique -->
# ADR-0198 — Le hook laisse fusionner la tête que ce clone a poussée, même quand l'agent a commité depuis

> statut : acceptée · date : 2026-12-26 · validation : D-0386@90dfdad1 · source : B-0545@b5508377, T-0416@19cc272b, ADR-0126@5547db05, ADR-0098@3081a5ed · lu : decisions@03e18419

## Contexte

ADR-0126@5547db05 exige que le `sha` d'une fusion par `gh api` soit la tête locale du projet. Le skill
`socle-batch` demande à l'agent de continuer son travail pendant la CI : quand elle est verte, sa tête locale a
souvent un commit de plus, et la fusion est refusée. Chez chess, huit fois en vingt et un lots, toujours à tort
(B-0545@b5508377). Rien n'y est bloqué, ce qu'ADR-0098@3081a5ed exigeait pour rouvrir le hook ; Théo l'a rouvert
pour ce seul refus (D-0386).

## Décision

ADR-0126 est amendée sur un point : le `sha` est l'un des commits que ce clone a poussés en tête d'une branche,
ceux que le hook avant push garde, la tête locale ou non. Tout le reste tient : la politique, le dépôt de
l'origine, un seul `sha` en entier, aucun corps lu d'un fichier. La fusion automatique (ADR-0177@f37545e7) garde la tête
locale : elle ne donne aucun commit à GitHub, et fusionnerait ce qui se pousse ensuite.

Ce que cela arrête encore : un commit que ce clone n'a pas poussé, donc la pull request d'une session d'un autre
clone, GitHub ne fusionnant que celle dont la tête est ce `sha`. Ce que cela laisse passer de plus : une pull
request que l'agent a poussée puis laissée derrière lui, si sa branche n'a pas reçu d'autre commit ; celle qu'une
session d'un autre worktree du même clone a poussée, dont le hook garde aussi la tête.

## Conséquences

Un seul message de refus dit la condition, au lieu de deux. Aucune valeur attendue ne change. Se défait en
remettant la comparaison à `git rev-parse HEAD` dans `fusion_par_l_api`.
