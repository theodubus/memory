<!-- socle: couche=demandes zone=publique -->
# D-0315 — T-0316 suit la voie (a) de chess : la session qui reprend ouvre sa propre pull request, qui porte les commits de la session d'avant, et la fusionne

> date : 2026-12-20 · forme : séance

## Question posée

Question 4 du récap du 20 décembre. Quand une session reprend et trouve ouverte la pull request de la session d'avant, que doit-elle faire (T-0316) ? Aujourd'hui, elle te demande de la fusionner.
- (a) La voie de chess, que je recommande : la session ouvre sa propre pull request, qui contient les commits de l'autre, et la fusionne. GitHub tient alors l'autre pour fusionnée, et la règle « jamais la pull request d'une autre session » reste intacte. En échange, deux pull requests restent ouvertes le temps de la CI, et l'agent fusionne le travail d'une autre session sans que tu l'aies relu.
- (b) Rien ne change : tu fusionnes toi-même ces pull requests.
