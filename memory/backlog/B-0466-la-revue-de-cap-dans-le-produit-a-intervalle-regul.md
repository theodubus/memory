<!-- socle: couche=backlog zone=publique -->
# B-0466 — La revue de cap dans le produit : à intervalle régulier, un relecteur sans contexte juge si le projet va vers son but, sur une part calculée et les entrées propres au projet

> statut : ouvert · origine : J-2026-12-16-J · ref : C-0037@c9dc4351, C-0006@9442eb95, D-0183, D-0145, B-0310 · lu : backlog@ac377a9d

Le constat 11 de chess du 16 décembre
(`docs/fabrication/chess/retours-2026-12-16.md`), écarté à tort au tri
de J-2026-12-16-E et rouvert par Théo (C-0037@c9dc4351, J-2026-12-16-H), qui le
juge pertinent pour chess. Chess propose au socle la revue de cap que
l'atelier tient tous les trois lots (le skill `direction-review` de ce
dépôt, D-0145) : allons-nous vers les objectifs fixés, tournons-nous en
rond, quelles propositions libres. Le mécanisme est générique : un
rendez-vous (tous les N lots ou chaque semaine), un dossier, un
relecteur sans contexte, et ce qui en sort (une entrée de journal, des
déplacements dans le backlog, des demandes à l'humain). Une part se
calcule pour tout projet : les besoins rouverts, les lots découpés ou
repoussés plusieurs fois, la réserve qui grossit (chez chess, 65 entrées
ouvertes dont 33 en réserve), la part des lots au résultat mesuré.
Seule, elle ne pilote pas le fond : il lui faut les entrées propres au
projet (chez chess, la trajectoire d'Elo, le calibrage des attendus, un
registre gain-coût par chantier), qu'un projet fournirait par son
adaptateur, un relecteur instruit du domaine, et un objectif écrit
contre lequel juger. Son coût se mesure comme le reste (constat 10,
B-0391).

D-0183 gardait la revue de cap hors du produit « pour l'instant », une
possibilité si Théo constatait que les projets convergent mal ou
dévient ; B-0310 l'avait abandonnée sur ce motif. Sa conception n'est pas
tranchée. Théo la place dans le jalon en cours (D-0307) ; sa forme reste
à lui poser : la revue de l'atelier rendue générique d'abord, les
entrées propres au projet ensuite, que l'agent recommande.

La forme est tranchée (D-0323, J-2026-12-20-N) : d'abord la revue de
cap de l'atelier rendue générique, un skill posé par l'installeur, tous
les N lots, réglable, un relecteur sans contexte, une part calculée pour
tout projet (les entrées ouvertes et fermées, les besoins rouverts, les
lots repoussés, la réserve qui grossit) et au plus trois suggestions
que l'humain retient ou écarte ; les entrées propres au projet, que
fournirait son adaptateur, dans un second temps. Le lot qui le prend
écrit sa spécification d'abord.

## Satisfait quand

- [ ] Un projet installé tient, au rythme qu'il règle, une revue de cap qui juge le cap contre son objectif écrit, sur une part calculée et ses propres entrées, et en sort des suggestions que l'humain retient ou écarte
