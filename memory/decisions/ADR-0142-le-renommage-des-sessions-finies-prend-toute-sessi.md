<!-- socle: couche=decisions zone=publique -->
# ADR-0142 — Le renommage des sessions finies prend toute session du projet qui ne travaille pas, celles que la plateforme classe blocked comprises

> statut : acceptée · date : 2026-12-15 · source : B-0446@b6f573a7, ADR-0141@dd856537, T-0295@2bc5dd0c, ADR-0139@403b0c63, J-2026-12-14-Y@4b76f1cc · lu : decisions@4690e20f

## Contexte

La spécification de B-0446 traduisait les « anciennes sessions terminées »
de Théo (J-2026-12-14-Y) par `status_bucket` à `completed`, et l'étape
`renommer` de la garde (ADR-0141) l'a reprise. À la première reprise
qui l'éprouve, le 15 décembre, trois sessions du compte portent encore
✋ et « · memory · » : celle du 14 décembre au soir est `completed`, mais
les deux du 15, qui finissaient sur « écris « reprends » dans une
session neuve », sont `blocked`, la plateforme lisant dans leur dernier
résumé un geste attendu de l'humain. C'est le cas même que vise le
besoin : l'étape n'en aurait renommé qu'une sur trois.

## Décision

Une session est terminée pour le renommage quand elle ne travaille pas :
`status_bucket` autre que `working`, `blocked` compris. Les autres
critères ne changent pas : non archivée, autre que la session qui
reprend, qu'aucune tâche programmée ne vise, son nom en ✋ ou ▶️ avec
« · <dépôt> · », son dépôt vérifié dans ses sources. L'étape ne
s'imprime qu'à la reprise d'une passation : le projet a avancé, et le ✋
d'une session qu'elle remplace est périmé.

L'archivage de la chaîne (ADR-0139) garde `completed` : il libère un
conteneur, ce qui ne se défait pas, quand le renommage ne change qu'un
signe.

## Conséquences

Une session `blocked` du projet dont l'attente vaudrait encore, une
discussion à côté que Théo n'a pas finie par exemple, passe à ✅ à la
reprise suivante : ce qui revient à l'humain reste dit par l'état et
les demandes, que la mémoire porte. Défaire : rendre à l'étape
`renommer` du gabarit des étapes, dans les deux langues, le critère
`completed`, et au test sa chaîne.
