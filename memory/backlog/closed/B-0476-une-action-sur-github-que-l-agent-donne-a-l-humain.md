<!-- socle: couche=backlog zone=publique -->
# B-0476 — Une action sur GitHub que l'agent donne à l'humain vient sans le lien du fichier qu'elle touche, que l'humain doit chercher

> statut : fait · origine : J-2026-12-20-U · ref : C-0043@a4dcc23b, C-0041@f39ac7aa, B-0472@010c33f1, T-0319, commit:31d52ba6 · lu : backlog@bc8578eb

Théo, mot pour mot, le 20 décembre, sur le récap qui lui faisait régler
la politique de l'atelier (T-0319) en nommant le fichier sans son lien :
« Tu m'as encore donné une action github a faire sans donner de lien,
c'est pénible pour moi d'aller chercher le fichier correspondant ». Une
gêne qu'il nomme, la même famille que la page des branches (B-0472).

La règle des liens de la section du socle d'`AGENTS.md` ne couvre qu'un
fichier à lire et une pull request : « Un fichier à lire, ou une pull
request, se donne par son lien ». Un fichier à modifier, que l'humain
seul peut écrire (la politique, un réglage), n'y est pas ; ni l'état ni
`socle url` ne donnent sa page de modification
(`https://github.com/<propriétaire>/<dépôt>/edit/<branche>/<chemin>`).
La consigne C-0043@a4dcc23b couvre l'agent de l'atelier ; un projet
installé n'a qu'elle, s'il l'écrit lui-même.

## Satisfait quand

- [x] Un fichier que l'agent d'un projet installé donne à modifier à l'humain sur GitHub vient avec le lien de sa page de modification
