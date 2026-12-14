<!-- socle: couche=backlog zone=publique -->
# T-0291 — socle-handoff range sous « Ensuite », jamais sous « Pour toi », la façon d'arrêter la session programmée

> statut : fait · origine : J-2026-12-14-S · besoin : B-0443 · lu : backlog@07bfc71c · ref : ce commit

Un commit. Où va la règle, et ses octets (D-0289) : `socle-handoff`,
« Programmer », étape 3, récrite : « `Ensuite :`, jamais `Pour toi :`,
donne le lien de la session créée, son heure et comment l'arrêter. » :
+3 octets ; l'anglais de même. La note de version.

## Fait quand

- [x] `socle-handoff` dit que la façon d'arrêter la session programmée va dans `Ensuite :`, jamais dans `Pour toi :` ; un test lit la phrase
