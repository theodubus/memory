<!-- socle: couche=backlog zone=publique -->
# T-0386 — L'essai sur Alarme : la copie publique mise en place, et son premier push lu en entier depuis une session cloud

> statut : fait · origine : J-2026-12-23-AQ · besoin : B-0518 · pour : humain · lu : backlog@7329f432 · ref : J-2027-01-01-G

Alarme est à jour, en 0.7.4, et sa CI a copié 148 fichiers dans la copie publique (issue 253). Les critères se
lisent là-bas, où C-0011@2c259378 interdit d'aller : Théo colle dans une session d'Alarme le message plus bas, puis
envoie l'issue que son agent lui prépare (D-0400@73f3cd2f).

L'agent d'Alarme suit la page du guide, « Une copie
publique pour la CI d'un projet privé » ; les trois gestes sont à Théo. C'est là que se vérifient les deux
suppositions d'ADR-0181 : qu'une clé de déploiement pousse un workflow, et ce que montre GitHub quand les
minutes privées sont épuisées.

Alarme est en C++ sous l'adaptateur Python (B-0494), et la copie ne reconnaît un test oublié que si un adaptateur le
désigne : sa liste se compare à la main à ses tests, avant que Théo ne l'approuve. La première revue de L-0120 le
renvoyait ici ; la revue de cap 27 a vu que rien ne le disait (J-2026-12-23-AZ).

## Le résultat

Rendu par l'issue 256, le 1er janvier, sur le socle 0.7.4 : les cinq critères sont tenus, chacun avec sa preuve
(J-2027-01-01-G). La première supposition d'ADR-0181 est vue juste : la CI tourne dans la copie, son workflow y est
donc arrivé par la clé. La seconde, ce que montre GitHub quand les minutes sont épuisées, n'est pas dans l'issue, et
n'était pas un critère.

## Le message à coller dans une session d'Alarme

```text
Le dépôt memory, qui fabrique le socle, a besoin du résultat de l'essai de la copie publique ici. Réponds à ces cinq points, chacun par oui, non ou pas encore vu, avec sa preuve en une ligne :
1. Un push a eu le verdict de ses deux moitiés, le dépôt privé et la copie publique, lu depuis une session cloud par : python3 .socle/socle public-copy result --wait
2. Chaque dossier de tests que le projet lance, le C++ compris, est dans la liste de : python3 .socle/socle public-copy files. Nomme ceux qui manquent.
3. Un test C++ rendu rouge exprès rend la copie rouge, et la fin de son journal se lit depuis ta session. Si ce n'est pas encore vu, fais-le sur ta branche de travail, puis annule ce commit.
4. La liste des fichiers de la copie, lue sur GitHub, ne porte rien de la mémoire.
5. Combien de minutes privées un push consomme.
Ne corrige rien au passage : dis ce que tu vois. Prépare ta réponse en un lien prérempli vers https://github.com/theodubus/memory/issues/new, titre « Alarme — l'essai de la copie publique », que j'enverrai. Ce dépôt est public : ni code, ni nom privé.
```

## Fait quand

- [x] Le premier push d'Alarme a son verdict des deux moitiés, lu par `socle public-copy result --wait` dans une session cloud
- [x] Chaque dossier de tests qu'Alarme lance est dans la liste de `socle public-copy files`, le C++ compris
- [x] Un test rouge exprès, en C++, rend la copie rouge et y laisse la fin de son journal
- [x] La liste des fichiers de la copie, relue sur GitHub, ne porte rien de la mémoire
- [x] Les minutes privées d'un push sont mesurées
