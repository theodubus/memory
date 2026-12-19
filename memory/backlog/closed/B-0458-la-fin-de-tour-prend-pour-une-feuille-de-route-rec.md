<!-- socle: couche=backlog zone=publique -->
# B-0458 — La fin de tour prend pour une feuille de route recopiée les rangs numérotés d'un bloc de code, un texte à copier qui cite des jalons

> statut : fait · origine : J-2026-12-16-E · lu : backlog@61369264 · ref : T-0307

Le constat 19 de chess du 16 décembre (J-2026-12-16-E) : la fin de tour a refusé
un texte à copier, les retours de chess sur le socle dans un bloc de
code, dont les constats numérotés 11 et 12 nommaient trois jalons de
chess, ses 4, 9 et 10, (« Ton dernier message donne la feuille de route sous
une autre forme que sa sortie ») ; il a fallu coller la feuille de route,
un tour de 320 000 jetons relus. Vérifié : `roadmap.recopie` lit les
lignes de rang numérotées dans tout le message, blocs de code compris
(`_rangs`), et trois étapes nommées suffisent (`NOMMEES`). C'est le
message que le tri de J-2026-12-16-B attendait pour reprendre ce cas.

## Modèle de menace

Le garde-fou : la fin de tour refuse un message qui donne la feuille de
route sous une autre forme que sa sortie, que Théo veut entière pour
piloter (D-0308). Il arrête toujours une ligne qui porte un compte
d'avancement avec un identifiant du backlog, où qu'elle soit, blocs de
code compris, et trois étapes nommées sur des rangs numérotés hors d'un
bloc de code. Il laisse passer des rangs numérotés dans un bloc de code,
la forme d'un texte à copier ; une feuille de route récrite là, sans ses
comptes d'avancement, passerait. C'est l'option (a) que D-0308 garde :
le blocage, avec l'exception des blocs de code.

## Satisfait quand

- [x] Un message dont les rangs numérotés qui nomment des étapes sont dans un bloc de code passe la fin de tour ; les mêmes rangs hors d'un bloc restent refusés (T-0307)
