<!-- socle: couche=backlog zone=publique -->
# B-0387 — Un commit que crée git revert, cherry-pick, merge ou rebase échappe au hook avant commit, et sauf merge à commit-msg

> statut : fait · origine : J-2026-11-28-D · lu : backlog@68df6bf7 · ref : ce commit

Le constat 2 du relevé d'après de chess
(`docs/fabrication/chess/cout-et-frictions-2026-11-28.md`). Une même
commande y enchaînait un commit, un `git revert --no-edit`, puis un
`git commit --amend` : le journal des hooks ne montre, pour le revert,
qu'un prepare-commit-msg, et seul l'amend a été refusé, au nom de la
règle d'un commit par commande.

Rejoué ici le 28 novembre, sur un dépôt jetable, avec git 2.43 :
`git revert` et `git cherry-pick` ne lancent que prepare-commit-msg et
post-commit ; `git merge` lance pre-merge-commit, que le socle ne pose
pas, puis prepare-commit-msg et commit-msg ; `git rebase` ne lance aucun
de ces hooks. Le compte du filtre de l'agent repart à chaque
prepare-commit-msg (`compter_depuis_le_commit` de
`engine/socle/hooks.py`) : le revert prend le passage que le commit
suivant attend.

Rien ne part pourtant sans jugement : le hook avant push rejuge le
dernier commit et la plage qui part, `prive.fuites` compris, qui lit les
messages de ses commits, puis la CI. Le trou est local : un défaut se
voit au push au lieu du commit, et les avertissements de commit-msg
(fonction sans test, correctif sans test, hooks absents) manquent.

## Modèle de menace

Écrit à la conception (ADR-0121, J-2026-11-29-H) ; le rebase corrigé par ADR-0122. L'agent est coopératif
(ADR-0098) : il se trompe, il ne contourne pas.

- *Arrêté au commit* : un commit d'agent que le hook avant commit n'a pas
  jugé (`git revert`, `git cherry-pick`, `git merge`) passe le même
  jugement que lui (des hooks non chargés, un
  second commit dans la même commande, les contrôles rapides de l'index)
  et, sauf `git merge`, que commit-msg (une fuite de la mémoire privée
  dans son message ; les avertissements).
- *Peut attendre le push* : `git rebase`, qui lance prepare-commit-msg à
  chaque commit rejoué, mais dont juger chaque commit arrêterait le
  rebase au deuxième (la revue de L-0061), `git am`, qui n'en lance
  aucun, et un message édité dans l'éditeur après
  prepare-commit-msg : le hook avant envoi juge la plage qui part,
  `prive.fuites` lisant ses messages, puis la CI.
- *Ne doit pas casser* : un commit normal, jugé une fois ; le rebase
  d'une branche de plusieurs commits ; une fusion
  légitime de la branche par défaut, que la base d'avant la fusion
  refusait à tort ; les commits de l'humain, inchangés.
- *Hors du modèle* : un agent qui écrirait lui-même la note du hook avant
  commit, ou changerait `core.hooksPath` ; la CI juge tout.

## Satisfait quand

- [x] un commit d'agent que crée `git revert`, `git cherry-pick` ou `git merge` passe les contrôles rapides du hook avant commit et ceux de commit-msg, ou est refusé, et un test le montre pour chacun
- [x] la règle d'un commit par commande compte aussi les commits de ces commandes
- [x] ce que fait `git rebase`, qui ne lance aucun de ces hooks, est dit, et jugé au plus tard avant le push
