<!-- socle: couche=backlog zone=publique -->
# T-0376 — Étudier de nouveau où doit vivre la mémoire privée d'un projet, en partant du besoin d'Alarme, les minutes de CI

> statut : fait · origine : J-2026-12-23-Y · besoin : B-0513 · ref : D-0364, D-0366 · lu : backlog@73bdace6

Théo, avant d'essayer GitLab, demande si la voie choisie est toujours la meilleure (J-2026-12-23-Y).
Une étude, sans code : une page sous `docs/fabrication/`, puis une demande neuve qui remplace
D-0361 et donne au plus trois voies.

**Partir du besoin.** Alarme ne devient public que pour des exécutions de CI gratuites
(D-0355) ; la mémoire privée n'en est que la conséquence. Le code déjà écrit pour elle ne
compte pas dans le choix, seulement ce qui reste à écrire et ce que chaque voie laisse à tenir.

**La contrainte de Théo** (D-0364) : la voie retenue fonctionne sans frais sur un compte GitHub
gratuit. Payer des minutes ou GitHub Pro sort donc du choix. Un compte gratuit n'a, dans un dépôt
privé, ni branche protégée ni fusion automatique : à compter dans chaque voie.

**Les voies à comparer**, au moins :

- tout garder dans un dépôt GitHub privé, dans les minutes gratuites du compte, ou la CI lancée
  sur une machine à Théo ;
- travailler dans le seul dépôt privé, mémoire comprise, et copier le code dans un dépôt public
  où tourne la CI, comme `distribution.yml` le fait pour le socle ;
- deux dépôts, le privé hors de GitHub, lu par un secret réseau (D-0361) ;
- un seul dépôt public, la mémoire chiffrée ;
- les hooks posés dans l'environnement cloud, pour garder deux dépôts GitHub.

**Les critères** : les hooks en session cloud à un seul dépôt ; ce qui peut fuir en public, et si
cela se répare ; Théo lit la mémoire par un lien, au téléphone ; ses gestes, une fois puis dans
la durée ; aucun frais ; ce qui casse si un des deux côtés manque ; le code à écrire.

Chaque fait vient d'une source primaire (GitHub, Claude Code) ; le reste se dit supposé. La
consommation de CI d'Alarme est demandée à Théo : elle dit si les minutes gratuites suffisent.

## Fait quand

- [x] La page compare chaque voie sur les mêmes critères, ses sources données et ce qui n'est pas vérifié dit
- [x] Une demande neuve pose le choix à Théo, avec une recommandation, et dit ce que devient le code de la 0.3.3
