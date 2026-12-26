<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Aucun lot. L-0130 est clos : un défaut du socle déjà envoyé ne se redemande plus (ADR-0197), une parole de session n'est plus une
consigne, un commit par commande. Ses notes sont sous « À venir », avec celles de L-0127 à L-0129.

## Prochaines étapes

1. Après la fusion de L-0130 : `git ls-remote origin 'refs/socle-defects/*'` montre les marques, et B-0542 se clôt ; sinon, corriger.
2. Théo tranche D-0385 (le hook autorise la fusion vérifiée) et D-0386 (la fusion avec un commit d'avance) : le lot suivant réunit
   T-0415 et T-0416, ou leurs besoins se ferment.
3. Ensuite, la version suivante, si deux projets ont mené un lot sur la 0.5.0 (D-0353@d5e6e896).
4. Alarme : la fusion et l'essai (T-0386) attendent le 1er janvier à 1 h, heure de Paris (J-2026-12-24-P).
5. Ouverts jusqu'à être vus en usage (D-0381) : B-0507, B-0520, B-0521, B-0527, B-0528, B-0532.
6. JA-0006 clos : la question du socle stable (C-0035@3e1f2526).
7. Passé le 4 janvier (C-0045@842343b8) : `handoff write` reçoit `--cost` au double, jusqu'à trois lots clos après.
