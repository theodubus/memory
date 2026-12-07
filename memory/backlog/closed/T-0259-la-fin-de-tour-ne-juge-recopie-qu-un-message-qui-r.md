<!-- socle: couche=backlog zone=publique -->
# T-0259 — La fin de tour ne juge recopie qu'un message qui reprend la forme de la feuille : ses rangs numérotés ou ses comptes

> statut : fait · origine : J-2026-12-05-A · besoin : B-0421 · lu : backlog@c68c35ac · après : D-0266 · ref : ce commit

`recopie` ne juge qu'un message qui reprend la forme de la sortie : des
lignes de rang numérotées qui nomment des étapes, ou des comptes `[n/m]`.
`test_suite_du_projet.py`, vers sa ligne 804, affirme recopie un message
qui nomme trois jalons sans cette forme : sa valeur attendue change, une
demande l'autorise avant le lot.

## Fait quand

- [x] Un test : le message qui discute l'ordre de cinq jalons passe ; celui qui les range en lignes numérotées reste refusé
