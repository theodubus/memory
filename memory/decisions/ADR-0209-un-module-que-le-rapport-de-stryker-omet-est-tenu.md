<!-- socle: couche=decisions zone=publique -->
# ADR-0209 — Un module que le rapport de Stryker omet est tenu pour lu quand ses motifs `mutate` le désignent ; le cliquet ne change pas

> statut : acceptée · date : 2027-01-02 · source : B-0569@144249a8, ADR-0021@84c9cf72 · lu : decisions@e51ffa63

## Contexte

Un module du plafond absent des résultats casse le verdict : c'est ce qui empêche un balayage qui n'a pas tourné de passer pour une couverture
parfaite. Mais Stryker omet aussi de son rapport un fichier qu'il a lu sans y créer de mutant (B-0569, vu dans 3D-chess). Il faut distinguer les deux
sans croire le projet sur parole.

## Décision

La preuve vient du rapport. Stryker y écrit `config.mutate`, les motifs de ce qu'il devait muter, et ne l'écrit qu'au bout de son balayage : un module
qu'ils désignent en entier et que `files` omet a été lu, et n'a aucun mutant. Le verdict l'avertit, `--record` lui pose un plafond nul. Le moteur lit
ces motifs comme minimatch, la bibliothèque de Stryker (accolades, groupes `!(…)`, `+(…)`, plages de lignes), le dernier qui s'applique l'emportant.

Le cliquet ne change pas : le plafond nul reste, et garde le module le jour où il reçoit du code.

Écartés :

- laisser retirer un plafond nul dont le module « ne porte pas de code » : ce que dit `has_code`, un motif trop court pour l'affirmer. En JavaScript,
  une classe dont les méthodes n'ont ni `function` ni flèche y échappe ; son plafond se retirerait sans un mot ;
- avertir dès que le rapport a un résultat pour un autre module : un module que la configuration de Stryker exclut passerait au vert ;
- relancer Stryker sur le module seul (`--mutate <module>`) : exact, mais un essai complet des tests par module, et une commande de plus à l'adaptateur ;
- lire la liste des fichiers à muter dans le journal de Stryker : elle n'y est qu'au niveau `debug`, sous une forme que rien ne garantit.

## Conséquences

Seul Stryker est concerné. Les autres outils gardent le rouge, dont aucun projet n'a vu le cas ; l'un d'eux s'ajoute par une fonction de plus dans
`LUS_SANS_MUTANT` (`engine/socle/mutation.py`). Une forme de motif que le moteur lirait mal peut laisser le rouge, ou l'ôter à tort : la lecture a été
comparée à minimatch 10.2 sur 46 motifs et 351 chemins, sans écart, et `tests/test_mutation.py` en garde douze.

Se défait en retirant `lus_par_stryker` et son appel dans `verdict`.
