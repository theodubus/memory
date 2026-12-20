<!-- socle: couche=backlog zone=publique -->
# B-0470 — La feuille de route collée dans la conversation porte des retours à la ligne à 48 caractères, que l'application recoupe sur un téléphone : l'humain préfère la faire défiler

> statut : fait · origine : J-2026-12-19-J · ref : J-2026-12-19-H, J-2026-12-19-I, D-0228, T-0318 · lu : backlog@380ac451

Le constat 25 de chess (`docs/fabrication/chess/retours-2026-12-19.md`),
que Théo relève lui-même, chez chess et ici, le 19 décembre : une gêne
qu'il nomme (C-0036@1dd1e2aa). Chez chess, mot pour mot : « La roadmap
s'est affichée dans ton message mais avec les lignes wrappées alors que
sur telephone c'est moins lisible, c'est mieux de scroller
horizontalement — J'ai pourtant le "wrap long lines" désactivé dans les
paramètres claude ». Ici, sur la feuille de route de la clôture de
L-0087 (J-2026-12-19-I) : « hier encore je n'avais pas des choses comme
ça, ni sur chess ni sur memory ».

Vérifié : `socle roadmap --format markdown` est le texte du terminal
dans un bloc de code (`markdown`, `engine/socle/roadmap.py`), et ce
texte passe à la ligne à `LARGEUR`, 48 caractères, par
`textwrap.wrap`, chaque suite sous sa colonne : les retours à la ligne
sont dans le texte, et aucun réglage de l'application ne les défait. La
largeur date du 27 novembre (b2b2ec67, après D-0228, qui ne demandait
que le bloc de texte), un choix de l'agent que Théo n'avait pas
tranché. Sur la capture de Théo, l'application coupe en plus chaque
ligne une seconde fois, vers 35 colonnes : ce qui a changé est son
affichage, que le dépôt ne voit pas.

La spécification, tirée des mots de Théo (« c'est mieux de scroller
horizontalement ») et de sa précision (J-2026-12-19-I) : le format
`markdown`, celui que la conversation et le résumé de la CI montrent
dans un bloc de code, ne passe plus à la ligne ; une entrée tient sur
une ligne, ses retraits gardés, que l'application fait défiler, ou
qu'elle coupe une seule fois, sans retrait qui la recoupe. Le titre
reste coupé à sa tête (`TITRE`). Le rendu du terminal (`text`) garde sa
largeur. Le contrôle de la feuille de route recopiée (`roadmap.recopie`)
juge la sortie nouvelle comme l'ancienne. Une largeur réglable par le
projet, l'autre proposition de chess, n'entre pas : aucun humain ne l'a
demandée.

## Satisfait quand

- [x] La feuille de route au format `markdown` ne porte aucun retour à la ligne au milieu d'une entrée : chaque entrée tient sur sa ligne, que l'application fait défiler
- [x] Le rendu du terminal garde sa largeur
