<!-- socle: couche=demandes zone=publique -->
# D-0400 — Revue de cap 31 : retenir les trois suggestions, aller chercher ce qui bloque le jalon en cours, protéger les tests paramétrés, et faire monter le deuxième chiffre d'une version qui répare un contrôle muet

> date : 2027-01-01 · forme : séance

## Question posée

Retenir ou écarter chacune des trois suggestions de la revue de cap 31 (J-2027-01-01-E), telles que réexpliquées à Théo :

- **Suggestion 1, aller chercher ce qui bloque le jalon en cours, au lieu de l'attendre.** Fermer le besoin de la fusion par l'agent en session programmée, selon la règle des deux projets : chess et turtle_survival ont la version corrigée et n'en ont plus reparlé ; une issue le rouvrirait. Préparer pour Théo un seul message à coller chez Alarme, pour que son agent rapporte le résultat de l'essai de la copie publique. L'import du fichier qui protège la branche principale reste à essayer par Théo.
- **Suggestion 2, protéger aussi les tests paramétrés.** En JavaScript, avec `test.each`, on peut changer la valeur, changer l'assertion ou supprimer le test sans refus ni avertissement. En Python et en Kotlin, les valeurs d'une table écrite sur plusieurs lignes changent sans avertissement. Aucun projet ne l'a signalé. Ce serait un petit lot.
- **Suggestion 3, mieux signaler les versions qui comptent.** Le deuxième chiffre monte aussi quand une version répare un contrôle qui laissait passer des erreurs en silence, et la prochaine version est la 0.8.0.
