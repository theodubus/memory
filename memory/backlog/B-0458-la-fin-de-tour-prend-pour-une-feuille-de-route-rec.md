<!-- socle: couche=backlog zone=publique -->
# B-0458 — La fin de tour prend pour une feuille de route recopiée les rangs numérotés d'un bloc de code, un texte à copier qui cite des jalons

> statut : ouvert · origine : J-2026-12-16-E · lu : backlog@61369264

Le constat 19 de chess du 16 décembre (J-2026-12-16-E) : la fin de tour a refusé
un texte à copier, les retours de chess sur le socle dans un bloc de
code, dont les constats numérotés 11 et 12 nommaient trois jalons de
chess, ses 4, 9 et 10, (« Ton dernier message donne la feuille de route sous
une autre forme que sa sortie ») ; il a fallu coller la feuille de route,
un tour de 320 000 jetons relus. Vérifié : `roadmap.recopie` lit les
lignes de rang numérotées dans tout le message, blocs de code compris
(`_rangs`), et trois étapes nommées suffisent (`NOMMEES`). C'est le
message que le tri de J-2026-12-16-B attendait pour reprendre ce cas.

## Satisfait quand

- [ ] Un message dont les rangs numérotés qui nomment des étapes sont dans un bloc de code passe la fin de tour ; les mêmes rangs hors d'un bloc restent refusés
