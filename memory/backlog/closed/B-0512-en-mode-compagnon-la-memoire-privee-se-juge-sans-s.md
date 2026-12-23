<!-- socle: couche=backlog zone=publique -->
# B-0512 — En mode compagnon, la mémoire privée se juge sans sa base : une citation y est rejugée à chaque contrôle, une validation déjà fusionnée y vaut de nouveau

> statut : fait · origine : J-2026-12-22-BB · ref : D-0355, ce commit · lu : backlog@b22cc2e4

Points 1, 2 et 8 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`, rejoués
(J-2026-12-22-BB). Une mémoire privée en dépôt compagnon ne se lit qu'à son état
présent : à une révision du dépôt public, plusieurs lectures ne rendent que la
mémoire publique. Il en sort trois défauts :

- une citation d'un fichier privé est rejugée comme neuve à chaque contrôle ; dans
  un journal en ajout seul, rien ne la corrige quand l'entrée citée change ;
- le hook avant push, qui juge un commit, ne voit aucune validation privée : une
  mise à jour du socle validée en privé ne part pas ;
- une validation privée déjà fusionnée compte toujours parmi celles que la plage
  ajoute : elle couvre de nouveau un assouplissement. C'est un trou de garde-fou.

De même, l'index du backlog tout privé a l'empreinte du texte vide, toujours valable.

## Spécification

1. À une révision du dépôt public, la zone privée est celle du commit que son
   verrou désigne (`private.memoire_privee_a`, `private.lire_prive`) : la base des
   citations, les demandes et leurs réponses, l'index du dernier commit la lisent.
2. Quand elle ne se lit pas (dépôt non cloné, commit absent du clone), rien n'est
   accepté ni refusé à tort : une citation privée n'est pas jugée, ce qui se dit
   « indisponible », et aucune validation privée ne compte comme ajoutée.
3. Le mode chiffré suit les mêmes règles.
4. En public, rien ne change.

## Modèle de menace

Il arrête une validation privée ancienne, déjà fusionnée, qui couvrirait un
assouplissement nouveau, sans rien demander à l'humain. Il laisse passer
l'historique du dépôt privé réécrit par un push forcé, que GitHub refuse si l'humain
l'y règle.

## Satisfait quand

- [x] Une citation privée déjà commitée n'est plus rejugée quand l'entrée citée change
- [x] Une validation privée ne couvre que ce que couvrirait la même en public, avant le push comme en CI
- [x] L'index cité d'un backlog privé change avec lui
