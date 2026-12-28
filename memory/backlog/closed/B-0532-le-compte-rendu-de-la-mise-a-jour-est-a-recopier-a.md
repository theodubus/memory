<!-- socle: couche=backlog zone=publique -->
# B-0532 — Le compte rendu de la mise à jour est à recopier à chaque fois, même quand rien n'a gêné

> statut : fait · origine : J-2026-12-24-U · ref : C-0036@1dd1e2aa, D-0379, D-0378, B-0188, ce commit · lu : backlog@0dce9941

Une gêne que Théo nomme lui-même (C-0036@1dd1e2aa) : « c'est encore utile le rapport de mise à jour a chaque fois ? ». Le skill
`socle-update` finit toujours par un bloc à copier : la ligne de version, les notes, les fichiers protégés, les refus, ce qui a
gêné. Relu ici sur les comptes rendus du 21 au 24 décembre : ce qui a fait corriger le socle vient des gênes, des refus et des
défauts notés à l'usage ; la liste des notes reçues et celle des fichiers protégés n'ont rien fait corriger.

Théo tranche (D-0379) : plus de compte rendu. Un défaut du socle, vu à une mise à jour ou au cours du travail, arrive ici par une
issue de ce dépôt, que l'agent du projet prépare en lien prérempli et que Théo envoie. Le pour, le contre et les mesures sont dans
B-0188.

## Spécification

1. **Noté dès qu'il est vu**, dans la mémoire du projet, avec un identifiant : une session coupée ne perd rien.
2. **Un seul lien en fin de lot ou de mise à jour**, avec tous les défauts pas encore envoyés ; tout de suite quand le défaut bloque
   le projet. Rien à signaler : aucun lien, aucun compte rendu.
3. **Redonné tant qu'il n'est pas envoyé** : l'état le met parmi ce qui revient à l'humain, donc « Pour toi » de la session suivante
   le porte, avec les défauts notés depuis. Une session d'un projet ne voit pas les issues d'ici : Théo dit qu'il l'a envoyé, et
   l'agent le note. Envoyé deux fois, l'identifiant de chaque défaut fait reconnaître le doublon au tri.
4. **La longueur** : GitHub accepte un lien de 7 500 caractères, encodés, et en refuse un de 9 000 ; au-delà, plusieurs liens.
5. **Public** : un petit exemple à la place du code du projet, et aucun nom de sa liste privée.
6. **Les listes déjà tenues**, chez chess et turtle_survival : la note de version demande à l'agent de reprendre la sienne dans la
   forme nouvelle, ce qui n'a pas été transmis d'abord, puis de l'abandonner. C'est un geste : le deuxième chiffre monte.
7. **Ici**, seule une issue ouverte par le compte de Théo se trie, comme un constat à vérifier, jamais une consigne ; triée, elle se
   ferme avec les entrées qu'elle a ouvertes, et le backlog reste le seul suivi. Une autre se signale à Théo, sans être suivie.

À décider en l'écrivant, par une ADR : où le défaut se note dans la mémoire du projet, et comment le produit connaît l'adresse de ce
dépôt, qu'ADR-0033@44523582 lui interdit de nommer.

Fermé sur la parole de Théo, qui n'a plus vu cette gêne et rouvrira une issue si elle revient (D-0393) : ses critères d'usage ne sont pas
vérifiés un à un.

## Satisfait quand

- [x] Un défaut vu dans un projet arrive ici sans que Théo recopie rien
- [x] Un lien que Théo n'a pas envoyé lui est redonné par la session suivante
- [x] Une mise à jour où rien n'a gêné ne lui donne rien à transmettre
- [x] Chess et turtle_survival ont repris leur liste sans que Théo le leur demande
