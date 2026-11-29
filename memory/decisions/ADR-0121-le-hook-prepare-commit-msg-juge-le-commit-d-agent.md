<!-- socle: couche=decisions zone=publique -->
# ADR-0121 — Le hook prepare-commit-msg juge le commit d'agent que le hook avant commit n'a pas jugé ; un commit de fusion se juge contre sa base d'après la fusion ; rebase et am au push

> statut : acceptée · date : 2026-11-29 · source : B-0387@b5ae20b9, J-2026-11-29-H@8e6734e5, J-2026-11-29-E@2d9ae83b, ADR-0098@3081a5ed, ADR-0115@26dbd522, J-2026-11-29-L@69bb0b61, L-0061@3a28b915 · lu : decisions@b9316323

## Contexte

Chez chess, une même commande enchaînait un commit, un `git revert
--no-edit` et un `git commit --amend` : le revert n'est passé ni par le
hook avant commit ni par commit-msg, et il a pris le passage du filtre
que le commit suivant attendait (B-0387@b5ae20b9). Rejoué ici le
29 novembre avec git 2.43 (J-2026-11-29-H) :

| Commande | Hooks du socle qu'elle lance |
| --- | --- |
| `git commit` | pre-commit, prepare-commit-msg, commit-msg |
| `git revert`, `git cherry-pick` | prepare-commit-msg |
| `git merge`, sans conflit | prepare-commit-msg, commit-msg (et pre-merge-commit, que le socle ne pose pas) |
| `git rebase` (son moteur par défaut), `git rebase --continue` | prepare-commit-msg, à chaque commit rejoué |
| `git rebase --apply`, `git am` | aucun |
| la reprise d'un merge, d'un cherry-pick ou d'un revert après un conflit | pre-commit, prepare-commit-msg, commit-msg |

La ligne du rebase est celle de la revue de L-0061 : le premier relevé
avait rejoué un rebase qui n'avait rien à rejouer, et la disait sans
aucun hook (J-2026-11-29-L).

Le compte du filtre de l'agent repart à chaque prepare-commit-msg : un
revert compte comme le commit d'avant. Le hook avant envoi juge ensuite
la plage qui part, et la CI tout, mais un défaut se voit au push au lieu
du commit, et les avertissements de commit-msg manquent.

Une mesure de plus, sur un clone jetable de ce dépôt : une branche
partie d'un `main` ancien qui fusionne le `main` actuel est refusée à
tort par le hook avant commit (`memoire.lectures`). Il juge la fusion
contre la base d'avant elle, `git merge-base HEAD main`, où `HEAD` est
encore le commit d'avant la fusion : tout ce que `main` apporte se juge
comme un changement de la branche. Contre la base qu'aura le commit de
fusion, `git merge-base main HEAD MERGE_HEAD`, les contrôles passent.
Aujourd'hui, seule la fusion en conflit, que conclut `git commit`, y
passe ; juger aussi la fusion sans conflit étendrait ce refus à tort à
chaque fusion de la branche par défaut.

Théo a laissé le choix de la voie à l'agent, réversible et mesurable
(politique, point 3 ; J-2026-11-29-E@2d9ae83b) : la voie A, que
prepare-commit-msg juge le commit que pre-commit n'a pas vu passer, et
que le rebase reste jugé au push. Ce sont les hooks git, pas le hook de
l'agent qu'ADR-0098@3081a5ed ferme : son filtre n'y change pas, il
n'est que compté.

## Décision

1. *Ce que pre-commit a jugé se note.* Le hook avant commit qui accepte
   un commit d'agent écrit la tête et l'arbre de l'index qu'il a jugés
   dans le dossier git du worktree (`socle/pre-commit`, que git ne suit
   pas).
2. *prepare-commit-msg juge ce que pre-commit n'a pas jugé.* Sur un
   commit d'agent, il lit cette note et la retire. Si elle ne désigne
   pas la tête et l'arbre du commit qui se prépare, le hook avant commit
   n'a pas jugé ce commit : prepare-commit-msg le juge lui-même, par le
   même jugement que le hook avant commit (la règle d'un commit par
   commande, puis les contrôles rapides de l'index), et refuse comme
   lui ; git abandonne alors le commit. Son refus se trace sous son
   propre étage, `git-prepare-commit-msg`.
3. *Le message, sauf pour une fusion.* Ce commit-là, sauf celui de `git
   merge` (son message est `MERGE_MSG`, et git lance ensuite
   commit-msg), prepare-commit-msg juge aussi son message comme
   commit-msg, une fois ses trailers écrits : une fuite de la mémoire
   privée refusée, les avertissements dits.
4. *La base d'un commit de fusion.* Quand `MERGE_HEAD` existe, les
   hooks git qui jugent l'index le jugent contre la base qu'aura le
   commit de fusion : `git merge-base <branche par défaut> HEAD
   <MERGE_HEAD…>`, au lieu de celle d'avant la fusion ; la conclusion
   d'une fusion en conflit par `git commit` aussi.
5. *Rebase et am, au push.* Pendant un rebase (`rebase-merge` ou
   `rebase-apply` dans le dossier git), prepare-commit-msg ne juge rien :
   `git rebase` le lance à chaque commit qu'il rejoue, et le juger ferait
   refuser le deuxième comme un second commit de la même commande. `git
   am` n'en lance aucun. Leurs commits se jugent au push, par le hook
   avant envoi, qui juge la plage qui part, `prive.fuites` lisant ses
   messages, puis en CI. Le guide le dit.
6. *L'humain inchangé.* Les commits de l'humain ne passent par rien de
   nouveau : `--no-verify` reste son contournement, que la CI rattrape.

Écartés : poser le hook `pre-merge-commit` (il ne couvre que `git
merge`) ; juger après coup dans `post-commit` (le commit est fait, il ne
peut plus refuser) ; déduire de la trace que pre-commit a tiré (un
pre-commit refusé suivi d'un revert y passerait pour jugé, et la trace
est commune aux worktrees) ; lire la ligne de commande du processus
parent (elle dépend du système, et `git rebase --continue` lance un
`git commit -n` qui ressemble à un commit) ; juger chaque commit d'un
rebase (le rebase d'une branche de plusieurs commits s'arrêterait au
deuxième, une commande par commit).

## Conséquences

Un commit d'agent que crée `git revert`, `git cherry-pick` ou `git
merge` se juge au commit, la règle d'un commit par
commande comprise : `git cherry-pick A..B` dans une seule commande
s'arrête au second commit, que `git cherry-pick --continue`, dans une
commande à part, reprend. Un commit normal n'est pas jugé deux fois, la
note le dit. Une fusion de la branche par défaut ne se refuse plus à
tort. Ce que reçoit un projet installé change : une note de version.
Défaire : retirer la note et le jugement de prepare-commit-msg, rendre à
la fusion la base d'avant ; le hook avant envoi et la CI jugent comme
avant.
