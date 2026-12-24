<!-- socle: couche=backlog zone=publique -->
# B-0516 — La règle d'autorisation de la fusion ne suffit pas toujours : le mode automatique de Claude Code a encore refusé une fusion que la politique permet à l'agent

> statut : fait · origine : J-2026-12-23-A · ref : B-0502, ADR-0166@011a5b4e, J-2026-12-24-N · lu : backlog@7546f524

Le blocage de B-0502, clos le 22 décembre, revenu le 23 dans une session cloud
programmée de l'atelier : le mode automatique a refusé la fusion de la pull
request 203, motif « Destructive or Unwanted Actions », sans Théo pour répondre. La
règle d'ADR-0166@011a5b4e était dans `.claude/settings.json` de `main` d'où la session
est partie, et la commande avait sa forme exacte.

Deux fusions étaient passées avec la règle, la 201 et la 202 : elles ne montraient
donc pas qu'elle joue en session cloud. Pas établi : si Claude Code y lit les
autorisations d'un projet, que sa documentation réserve à un dossier de confiance, ou
si son juge les passe outre. À chercher avant tout code. ADR-0166@011a5b4e garde en
réserve une autre voie, le hook qui répondrait « autorisé » pour la fusion qu'il vient
de juger ; elle donne au moteur un droit, et se demande à Théo.

**Le 23 décembre au matin**, Théo demande la fusion dans la conversation : la même
commande passe du premier coup. Il écrit : « Fusionne la 203 : pourquoi tu ne l'as pas
deja fait, depuis quand tu fusionne pas toi meme ?? ». La gêne est la sienne
(C-0036@1dd1e2aa) : il attend que l'agent fusionne seul. Ce qui a changé entre les deux
essais est sa demande ; que ce soit la cause n'est pas établi.

**Établi le 23 décembre** (J-2026-12-23-X), dans la documentation de Claude Code : une session
cloud ne lit pas les règles `allow` du dépôt, faute de dossier de confiance ; celle
d'ADR-0166@011a5b4e n'y a jamais joué. Le juge du mode automatique laisse passer une action
que nomme un message de l'humain, ou qu'autorise `autoMode.allow` dans les réglages de
l'utilisateur, jamais dans ceux du projet.

**La voie proposée à Théo : la fusion automatique de GitHub** (J-2026-12-23-Y). La règle
du juge, « Merge Without Review » (`claude auto-mode defaults`), refuse par défaut une fusion
qu'aucun humain n'a approuvée. Elle excepte `gh pr merge --auto` sur un dépôt protégé, où
GitHub attend lui-même les contrôles, mais son texte nomme les revues obligatoires, et ce
dépôt n'exige que la CI : à essayer. L'agent l'armerait une fois le lot relu et rien en
attente, sans rester là pour la CI ; une demande posée ensuite la désarme. En session cloud,
la commande est `gh api -X PUT repos/<dépôt>/pulls/<n>/ccr/auto_merge`, que le hook refuse
aujourd'hui ; ici, « Allow auto-merge » est à cocher dans les réglages du dépôt. Gratuite pour
un dépôt public ; un dépôt privé demande GitHub Pro. À vérifier : que les workflows de `main`
partent après une telle fusion, la distribution surtout. L'autorisation dans l'environnement
cloud ne reste qu'en secours, pour les dépôts privés.

**L'essai du 23 décembre** (J-2026-12-23-AG) : dans une session programmée, sans Théo, le mode
automatique refuse aussi d'armer la fusion automatique. 

**Théo, le même jour** (J-2026-12-23-AI) : il attend que l'agent fusionne lui-même, ou que cela se fasse
seul, comme avant. La règle ne change donc pas : l'agent fusionne, en son absence aussi ; seule une
fusion que Claude Code refuse lui revient, et l'agent ne la tente pas autrement. L'autoriser d'avance dans
son environnement cloud (`autoMode.allow`) reste possible : seul lui peut l'écrire.

**L'issue, le même jour** (J-2026-12-23-AK) : armée après la parole de Théo, la 206 s'est fusionnée seule.
Vu deux fois, sur la 203 puis la 206 : Claude Code refuse dans une session où Théo n'a rien écrit, et
laisse passer la même demande après un message de lui. Un lot qui attend déjà sa réponse se fusionne donc
ensuite sans geste de sa part ; un lot qui n'attend rien de lui se heurte encore au refus.

**Le 24 décembre** (J-2026-12-24-L) : la 212 s'est fusionnée du premier coup, par la commande directe, dans une session programmée où
Théo n'avait rien écrit. Une seule fois, et un message de lui, relayé par une autre session, venait d'arriver. Le besoin se
ferme si la fusion suivante passe de même.

## Modèle de menace

La porte est celle d'ADR-0126, étendue à la fusion automatique (ADR-0177), sous une politique qui
permet la fusion à l'agent.

Ce qu'elle arrête : armer la pull request d'une autre session, ou la sienne à un commit qu'il n'a pas
poussé (le hook lit la tête auprès de GitHub et la compare au commit local) ; armer dans un autre
dépôt ; glisser un autre champ dans la commande ; armer quand GitHub ne répond pas.

Ce qu'elle laisse passer : un commit poussé après l'armement, par l'agent ou par quelqu'un qui a le
droit d'écrire, part avec la fusion si la CI exigée est verte ; l'agent désarme avant de pousser, sa
consigne le lui dit. Ni la revue faite ni l'absence de demande en attente ne se jugent ici, comme pour
la fusion directe. Désarmer la pull request d'une autre session passe : rien ne fusionne, et cela se
réarme.

## Satisfait quand

- [x] Une session cloud programmée fusionne sa pull request sans rien demander à l'humain, ou dit dès son début
      que la fusion lui reviendra
