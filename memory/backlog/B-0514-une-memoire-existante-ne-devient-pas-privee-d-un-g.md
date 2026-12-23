<!-- socle: couche=backlog zone=publique -->
# B-0514 — Une mémoire existante ne devient pas privée d'un geste : une entrée à la fois, sous un numéro neuf, sans les demandes ni les consignes

> statut : ouvert · origine : J-2026-12-22-BB · ref : D-0355 · lu : backlog@b22cc2e4

Point 3 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`, lu dans le code
(`engine/socle/move.py`), pas rejoué. Alarme a dû convertir par un script 170
fichiers et 30 demandes répondues.

Ce qui y a marché : un `P` devant chaque identifiant, le numéro gardé ; la zone de
chaque fichier ; un commit de l'ancien dépôt, cité comme preuve, devenu du texte ;
l'empreinte de chaque réponse recalculée, puisque sa demande cite des identifiants ;
les mots de l'humain intacts.

## Spécification

Proposée le 23 décembre (J-2026-12-23-D) ; le point 3 attend la réponse de Théo.

1. `socle private convert` met toute la mémoire publique dans la zone privée, à la
   même place, chaque identifiant précédé d'un `P`, son numéro gardé, dans les titres,
   les citations et les noms de fichier. Elle ne laisse en public que ce que les
   contrôles y exigent encore (B-0515).
2. Elle ne garde rien de l'ancien dépôt que le nouveau n'a pas : un commit cité comme
   preuve devient du texte. L'empreinte de chaque citation est recalculée sur le texte
   converti quand elle désignait la version présente ; sinon la citation perd la
   sienne, et reste.
3. **Les réponses de l'humain.** La demande change, ses identifiants avec elle, donc
   l'empreinte que porte chaque réponse aussi. La commande récrit cette seule ligne, et
   refuse d'écrire quoi que ce soit si la réponse, la citation, la date ou l'auteur en
   sortent changés. La question posée à Théo : l'agent peut-il la lancer, ou lui seul ?
   Conseillé : l'agent, une seule fois, sous une demande validée qui la nomme.
4. Une validation se reconnaît à son identifiant (`requests.identite`) : renommée, une
   ancienne passerait pour ajoutée par la branche de conversion, et couvrirait de
   nouveau. La conversion se fait donc sans autre changement, ou garde l'ancien nom.
5. Elle se fait dans un dépôt neuf comme dans un dépôt qui a son historique ; dans le
   second, elle dit que l'historique public garde l'ancien texte.

## Modèle de menace

Elle arrête une conversion qui perdrait ou changerait un mot de l'humain sans le dire.
Elle laisse passer ce que l'historique public contient déjà.

## Satisfait quand

- [ ] Une commande rend privée toute la mémoire d'un projet, les mots de l'humain intacts, et les contrôles passent aussitôt
