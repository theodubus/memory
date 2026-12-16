<!-- socle: couche=backlog zone=publique -->
# B-0459 — Le contrat des demandes prend pour un trou du gabarit tout texte entre chevrons, et pour un identifiant à décrire un exemple comme L-NNNN

> statut : ouvert · origine : J-2026-12-16-E · ref : B-0453 · lu : backlog@61369264

Le constat 17 de chess du 16 décembre (J-2026-12-16-E), qui complète B-0453 : le
contrat des demandes prend pour un trou du gabarit tout texte entre
chevrons qui contient une espace (`requests.TROU`), comme « <le lot en
cours> » écrit dans le texte d'une demande, et un `L-NNNN` cité en
exemple pour un identifiant à décrire dans « Éléments cités » : trois
écritures refusées, sur deux demandes de 6 et 7 Ko, chacune réécrite
d'un bloc. Le premier cas était écarté au tri de J-2026-12-16-B ; il
revient, revu.

## Satisfait quand

- [ ] Une demande dont le texte cite entre chevrons autre chose qu'un trou de son squelette, ou un identifiant d'exemple aux chiffres remplacés par des lettres, n'est pas refusée pour cela ; un trou du squelette laissé tel quel l'est toujours
