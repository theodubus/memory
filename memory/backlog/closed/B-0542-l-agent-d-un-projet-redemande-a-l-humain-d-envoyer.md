<!-- socle: couche=backlog zone=publique -->
# B-0542 — L'agent d'un projet redemande à l'humain d'envoyer un défaut du socle qu'il a déjà envoyé, tant qu'il ne le lui dit pas

> statut : fait · origine : J-2026-12-26-A · ref : ADR-0197, ADR-0192@5e8699e2, C-0036@1dd1e2aa, ce commit · lu : backlog@c6045062

Une gêne que Théo nomme lui-même : l'agent d'un projet redonne le lien d'une issue déjà envoyée quand Théo ne le prévient pas. Vu le
25 décembre : le défaut turtle_survival-B-0047 envoyé deux fois, à 10 h 27 puis à 17 h 21 UTC (issues 225 et 227). La spécification
de B-0532 le savait : « une session d'un projet ne voit pas les issues d'ici : Théo dit qu'il l'a envoyé ».

Elle ne voit pas les issues, mais elle lit par git tout dépôt public : l'état de turtle_survival a lu ainsi les étiquettes de
theodubus/socle (ADR-0164), et Théo l'a vu annoncer la 0.4.0.

## Spécification

1. Une issue du compte du propriétaire, ouverte ici, laisse en quelques secondes une marque que `git ls-remote` lit, une par défaut
   qu'elle porte, avec le numéro de l'issue. L'issue fermée, la marque reste.
2. Un projet qui a des défauts à envoyer lit ces marques, au démarrage et quand l'agent demande le lien. Un défaut reçu ne revient
   plus à l'humain et n'entre plus dans le lien : l'agent le clôt sans rien demander.
3. Sans réponse de GitHub, sans origine en ligne, ou quand le nom du projet est privé, rien ne change : la parole de l'humain clôt.
4. Un défaut trop long pour un seul lien se clôt encore par la parole de l'humain : une seule marque ne dit pas que ses deux moitiés
   sont arrivées.

## Satisfait quand

- [x] Un défaut envoyé sans que Théo le dise n'est plus redemandé par la session suivante du projet
- [x] Un défaut pas envoyé lui est toujours redonné, GitHub joignable ou non
- [x] Sur GitHub, `git ls-remote` montre les marques des issues déjà reçues, celles de chess et de turtle_survival comprises
