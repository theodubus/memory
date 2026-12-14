<!-- socle: couche=backlog zone=publique -->
# B-0444 — La session créée par une passation rend compte à sa créatrice, qui se réveille pour rien

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · ref : ce commit

Le retour 5 de chess du 14 décembre (J-2026-12-14-A) : la plateforme
demande à toute session créée par `create_session` d'envoyer un message
à sa créatrice quand elle a fini (« Unless it asks otherwise, send that
session one short message when its request is done or you can't go
on »). Après une passation, la créatrice a fini, et personne ne lit ce
message ; il la réveille pourtant. Mesuré chez chess le 12 décembre : un
tour, son cache expiré, environ 511 000 jetons récrits en cache, 4,35 $
au prix public, puis un second échange que sa fin de tour a exigé ; à
chaque passation. Théo : « ça fait quelques sessions que chaque session
fait un compte rendu à la session précédente, pourquoi ? À quoi ça
sert ? ». La consigne de la plateforme est rapportée par chess, non lue
ici.

Vérifié : `socle-handoff` (« Programmer », étape 1) crée la session sans
`append_system_prompt`, que l'outil accepte et qui lui dirait de ne pas
rendre compte ; son travail se lit dans la mémoire et son récap.

## Satisfait quand

- [x] La session que crée une passation programmée reçoit la consigne de ne pas rendre compte à sa créatrice
