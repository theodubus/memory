<!-- socle: couche=backlog zone=publique -->
# B-0473 — La passation programmée est refusée quand le lot en cours n'attend plus que sa revue et sa livraison : la borne « aucune tâche prête » le prend pour un lot qui attend l'humain

> statut : fait · origine : J-2026-12-20-G · ref : D-0316@5544e347, L-0089, T-0320 · lu : backlog@5053746c

Vu le 20 décembre : Théo demande de programmer la session suivante
(D-0316@5544e347). `socle handoff write --scheduled` refuse : « le
prochain lot n'a aucune tâche prête dans l'état ». Le prochain lot est
L-0089, en cours, dont les deux tâches sont closes ; il n'attend que sa
revue adversariale, sa pull request, sa fusion et sa clôture, que la
session suivante mène sans l'humain, et T-0316 est prête hors de lui. La
borne, faite pour ne pas réveiller une session qui attendrait une
décision de l'humain, prend ce lot pour un lot qui l'attend. Le cas est
courant : une session qui range près d'une limite avant la revue de son
lot le rencontre. L'agent a programmé la session à la main, sur la
parole de Théo.

## Satisfait quand

- [x] Une passation programmée part quand le lot en cours n'attend plus que sa revue et sa livraison, ou qu'une tâche est prête hors de lui ; elle reste refusée quand rien ne peut avancer sans l'humain
