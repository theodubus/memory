<!-- socle: couche=backlog zone=publique -->
# B-0459 — Le contrat des demandes prend pour un trou du gabarit tout texte entre chevrons, et pour un identifiant à décrire un exemple comme L-NNNN

> statut : fait · origine : J-2026-12-16-E · ref : B-0453, T-0308 · lu : backlog@61369264

Le constat 17 de chess du 16 décembre (J-2026-12-16-E), qui complète B-0453 : le
contrat des demandes prend pour un trou du gabarit tout texte entre
chevrons qui contient une espace (`requests.TROU`), comme « <le lot en
cours> » écrit dans le texte d'une demande, et un `L-NNNN` cité en
exemple pour un identifiant à décrire dans « Éléments cités » : trois
écritures refusées, sur deux demandes de 6 et 7 Ko, chacune réécrite
d'un bloc. Le premier cas était écarté au tri de J-2026-12-16-B ; il
revient, revu.

## Modèle de menace

Le garde-fou : le contrat refuse une demande dont une section garde un
trou de son squelette, qui passerait pour remplie, et un identifiant
interne qu'aucune puce d'« Éléments cités » ne décrit. Il arrête
toujours un trou des squelettes de `socle new request` et des questions,
en français ou en anglais, laissé tel quel, même replié sur deux lignes,
et tout identifiant qui porte des chiffres. Il laisse passer un texte
entre chevrons qui n'est pas un trou du squelette, dont un trou à peine
retouché, et un identifiant aux chiffres remplacés par une lettre
répétée, qui ne désigne rien. Une demande ainsi mal remplie reste
jugée par ses autres règles (longueurs, paragraphes du contexte, liens
d'« Où regarder ») et lue par l'humain avant sa réponse.

## Satisfait quand

- [x] Une demande dont le texte cite entre chevrons autre chose qu'un trou de son squelette, ou un identifiant d'exemple aux chiffres remplacés par des lettres, n'est pas refusée pour cela ; un trou du squelette laissé tel quel l'est toujours (T-0308)
