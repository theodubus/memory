<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Le développement du socle est en pause depuis le 29 novembre, pour que
Théo continue chess, sauf bloquant majeur sur chess (D-0258,
J-2026-11-29-AE). Une exception, décidée le 30 novembre (D-0259) :
B-0406, l'agent qui ne peut plus fusionner sa pull request sans le
serveur GitHub des sessions cloud ; chess y passera à sa prochaine
session neuve. Mode : le prompt à copier (C-0003@b3e65851).

JA-0006 reste ouvert sur B-0400 à B-0403 et B-0406. Question posée à
Théo le 29 novembre, sans réponse : le critère 5 de JA-0006 se juge-t-il
en nombre d'appels du socle par lot plutôt qu'en part ? Recommandé : en
nombre. Sa réponse se consigne en séance.

## Prochaines étapes

1. Un lot de B-0406, dans une session neuve : spécification et modèle
   de menace d'abord (la fusion par `gh api` aux conditions de l'outil
   `merge_pull_request`), défaut injecté, revue sans contexte, note de
   version ; puis le prompt de mise à jour de chess.
2. Ensuite, la pause reprend : rien ne se mène, sauf un bloquant majeur
   que Théo rapporte de chess (C-0029@4ec7bc8f).
3. À la reprise du socle : un lot de B-0400 à B-0403 (T-0244, T-0245 ;
   B-0400 et B-0402 ensemble), et B-0407, le retour de chess du
   30 novembre (verify --fast ne prédit pas le refus avant push). Puis la clôture de JA-0006 selon la
   réponse sur le critère 5, et une mise à jour de chess.
4. Après JA-0006 : B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188,
   B-0369.
