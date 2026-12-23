<!-- socle: couche=backlog zone=publique -->
# T-0386 — L'essai sur Alarme : la copie publique mise en place, et son premier push lu en entier depuis une session cloud

> statut : bloqué · origine : J-2026-12-23-AQ · besoin : B-0518 · lu : backlog@7329f432

Attend la version qui publie L-0120, puis Alarme à jour. L'agent d'Alarme suit la page du guide, « Une copie
publique pour la CI d'un projet privé » ; les trois gestes sont à Théo. C'est là que se vérifient les deux
suppositions d'ADR-0181 : qu'une clé de déploiement pousse un workflow, et ce que montre GitHub quand les
minutes privées sont épuisées.

Alarme est en C++ sous l'adaptateur Python (B-0494), et la copie ne reconnaît un test oublié que si un adaptateur le
désigne : sa liste se compare à la main à ses tests, avant que Théo ne l'approuve. La première revue de L-0120 le
renvoyait ici ; la revue de cap 27 a vu que rien ne le disait (J-2026-12-23-AZ).

## Fait quand

- [ ] Le premier push d'Alarme a son verdict des deux moitiés, lu par `socle public-copy result --wait` dans une session cloud
- [ ] Chaque dossier de tests qu'Alarme lance est dans la liste de `socle public-copy files`, le C++ compris
- [ ] Un test rouge exprès, en C++, rend la copie rouge et y laisse la fin de son journal
- [ ] La liste des fichiers de la copie, relue sur GitHub, ne porte rien de la mémoire
- [ ] Les minutes privées d'un push sont mesurées
