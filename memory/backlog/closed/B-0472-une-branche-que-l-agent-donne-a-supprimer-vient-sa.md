<!-- socle: couche=backlog zone=publique -->
# B-0472 — Une branche que l'agent donne à supprimer vient sans le lien de la page des branches du dépôt, que l'humain doit chercher

> statut : fait · origine : J-2026-12-20-F · ref : C-0041@f39ac7aa, C-0018@9386292f, C-0025@76701895, B-0112, C-0036@1dd1e2aa, commit:31d52ba6 · lu : backlog@0c558718

Théo, mot pour mot, le 20 décembre, sur le récap qui lui donnait deux
branches à supprimer par leur nom seul : « Tu as (encore) oublié de me
donner la page des branches en me disant de supprimer, c'est une gene
deja signalée chez chess (et ici aussi je crois) ». Une gêne qu'il nomme
(C-0036@1dd1e2aa), vue chez chess et ici.

Vérifié : ni l'état, ni `socle prune-branches`, qui donne à l'humain la
branche que l'origine refuse de supprimer, ni le skill `socle-batch`
n'impriment l'adresse de la page des branches
(`https://github.com/<propriétaire>/<dépôt>/branches`), que l'agent
recopierait ; B-0112 la voulait déjà pour une branche inactive. La
consigne C-0041@f39ac7aa couvre l'agent de l'atelier ; un projet installé n'a
qu'elle, s'il l'écrit lui-même.

Corrigé par la revue de cap 21 (J-2026-12-20-L), que Théo retient
(D-0322) : la phrase « Vérifié : ni l'état… » est fausse pour l'état.
L'état imprime déjà la page des branches sous chaque branche à
supprimer (`engine/socle/human.py`, `page = f"{depot}/branches"`), livrée
le 31 octobre par B-0112 ; le 20 décembre, les deux branches étaient
« contenues dans `main` », le cas même de `branches_a_supprimer`. Le
lien se perd entre l'état et le récap de l'agent : la tâche vise la
règle des liens de la section du socle d'`AGENTS.md`, qui ne nomme pas
les branches, ou le contrôle des liens de la fin de tour, et non une
sortie de plus du moteur ; la section d'`AGENTS.md` n'a plus que
603 octets de marge (J-2026-12-19-K).

## Satisfait quand

- [x] Une branche que l'agent d'un projet installé donne à supprimer à l'humain vient avec le lien de la page des branches du dépôt
