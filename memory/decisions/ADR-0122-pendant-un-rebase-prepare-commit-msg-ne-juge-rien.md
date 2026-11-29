<!-- socle: couche=decisions zone=publique -->
# ADR-0122 — Pendant un rebase, prepare-commit-msg ne juge rien : les commits que git rebase rejoue se jugent au push ; ADR-0121 corrigée sur le rebase

> statut : acceptée · date : 2026-11-29 · source : ADR-0121@859fc56c, J-2026-11-29-L@2eb18b7e, L-0061@3a28b915, B-0387@35b5a42f · lu : decisions@c6750d7f

## Contexte

ADR-0121@859fc56c fait juger par prepare-commit-msg le commit d'agent
que le hook avant commit n'a pas vu passer, et laisse le rebase au push.
Son relevé se trompe sur le rebase : il dit que `git rebase` sans
conflit ne lance aucun hook du socle, et que `git rebase --continue` ne
lance que prepare-commit-msg. Le relevé de ce jour avait rejoué un
rebase qui n'avait rien à rejouer. La revue de L-0061 l'a mesuré avec git
2.43 (J-2026-11-29-L) : le moteur par défaut de `git rebase`, et `git
pull --rebase`, lancent prepare-commit-msg à chaque commit qu'ils
rejouent, sans le hook avant commit ; seul `git rebase --apply` n'en
lance aucun. Juger chacun de ces commits, comme le faisait le lot, ferait
refuser le deuxième comme un second commit de la même commande : le
rebase d'une branche de plusieurs commits, qui passait avant, resterait
en cours, une commande par commit restant.

## Décision

1. *Le rebase au push.* Pendant un rebase (`rebase-merge` ou
   `rebase-apply` dans le dossier git du worktree), prepare-commit-msg ne
   juge rien ; la note du hook avant commit se lit et se retire quand
   même. Les commits que rejoue `git rebase`, `git rebase --continue`
   compris, se jugent au push, par le hook avant envoi, qui juge la plage
   qui part, puis en CI, comme le point 5 d'ADR-0121 le voulait.
2. *ADR-0121 corrigée.* Son relevé, ses points 2 et 5 et ses conséquences
   se lisent avec cette correction : `git rebase` et `git rebase
   --continue` lancent prepare-commit-msg à chaque commit rejoué, et ne
   sont pas jugés au commit. Le reste d'ADR-0121 tient.
3. *La reprise d'une suite de reverts.* Le refus dit `git commit` d'abord,
   puis `git cherry-pick --continue` ou `git revert --continue` pour les
   commits suivants : git ne pose `REVERT_HEAD` qu'en conflit, et `git
   revert --continue` seul échoue après un refus.

Écarté : juger chaque commit d'un rebase sans la règle d'un commit par
commande. Les commits d'une branche ont déjà été jugés à leur création,
et le push juge la plage rejouée.

## Conséquences

Le rebase d'agent d'une branche de plusieurs commits passe d'une seule
commande, comme avant L-0061 ; un défaut que le rebase fait apparaître se
voit au push. Défaire : retirer `rebase_en_cours` de prepare-commit-msg.
