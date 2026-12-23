<!-- socle: couche=decisions zone=publique -->
# ADR-0182 — Un correctif se juge avant son envoi, une fois ; déjà poussé, une demande validée qui le nomme l'admet toujours

> statut : acceptée · date : 2026-12-23 · source : B-0521@faab03ba, J-2026-12-23-AP@bfb6c952, D-0047@58341bcf, D-0088@bf8c3a4b · lu : decisions@099e0680

## Contexte

`tests.regression` ne tournait qu'en CI, lent par nature : il rejoue le test de chaque correctif sur le
commit d'avant. Un refus arrivait donc après le push, quand le commit ne se refait plus sans un push forcé,
refusé à l'agent. L'humain n'admettait un correctif que pour deux fautes sur cinq (D-0047@58341bcf,
D-0088@bf8c3a4b). JustCook y a une pull request bloquée (B-0521).

## Décision

1. **Le hook avant push rejoue les correctifs qui partent**, ceux qu'aucune branche distante connue ne
   contient, après ses autres contrôles et s'ils passent. Un correctif refusé retient le push, avec la
   commande qui le rejuge.
2. **Une fois par commit.** Repoussé tel quel, il part, et la CI tranche. Un test qui n'échoue sur le parent
   que dans la CI, une demande encore sans réponse, un outil capricieux : rien de cela ne se distingue ici, et
   un refus sans fin remplacerait une impasse par une autre.
3. **Trois minutes au plus en tout.** Au-delà, le hook dit la commande au lieu d'attendre : le refus vaut
   avertissement, lu avant que le commit ne parte. Un outil de test absent de la machine n'est qu'un
   avertissement.
4. **Une demande validée qui nomme le commit l'admet, quelle que soit la faute.** La CI continue d'avertir. Un
   test qui ne finit pas sur le parent, celui d'une boucle sans fin, y échoue : il prouve le correctif s'il
   finit sur lui, au lieu de faire planter le contrôle.
5. **Le refus dit l'issue qui reste** : refaire le commit s'il n'est sur aucune branche distante, sinon la
   demande.

Écartés : un avertissement au commit, donné à chaque correctif, juste ou non, qu'on cesse de lire ; un
avertissement au push, lu une fois le commit parti ; laisser l'agent apporter la preuve par un commit
suivant, du code de plus pour un cas que le hook rend rare, à rouvrir s'il revient.

Modèle de menace : l'agent honnête qui écrit un test inutile sur le parent, et l'apprend trop tard. Repousser
sans lire laisse la CI refuser, comme avant : elle seule est incontournable.

## Conséquences

Un push qui porte un correctif dure plus longtemps, du temps de ses tests joués deux fois. Un projet dont les
tests dépassent trois minutes pousse deux fois chaque correctif. Se défait en retirant
`correctifs_qui_partent` du hook ; l'admission, dans `_refuser_ou_admettre`.
