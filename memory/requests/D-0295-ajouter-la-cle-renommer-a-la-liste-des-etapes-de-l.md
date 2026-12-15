<!-- socle: couche=demandes zone=publique -->
# D-0295 — Ajouter la clé renommer à la liste des étapes de la reprise qu'attend test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres

> date : 2026-12-15

## Décision demandée

Autoriser, dans `tests/test_passation.py`, le test
`test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres` à
attendre une étape de reprise de plus, `renommer`, entre `chaine` et
`reveils`.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique pour qu'un
agent de code travaille seul dans un projet : sa mémoire, ses contrôles,
ses hooks et ses skills ; chess et turtle_survival le reçoivent à chaque
mise à jour.

**Le chantier.** Le 14 décembre, tu as relevé qu'une session cloud finie
garde dans son nom le signe ✋ (« rien ne repart sans toi ») ou ▶️
(« le travail continue ») après qu'une session suivante a repris le
projet, et tu as choisi la règle : la session qui reprend passe ces
sessions à ✅ (« terminée »), en ne changeant que le signe, après avoir
vérifié qu'elles sont bien de ce projet. Le lot en cours la livre.

**La question.** La règle s'imprime à la reprise, comme une étape de plus
de la garde, sans coûter un octet aux skills presque pleins ; or un test
attend la liste exacte des étapes, et la changer revient à toi.

La garde de la reprise est la commande `socle handoff check` : quand une
session neuve reprend le travail laissé par une autre (la passation),
elle imprime les étapes à suivre, numérotées, chacune tirée d'une section
du gabarit `engine/socle/templates/handoff-steps.md` (et de sa version
anglaise), sous une clé : `chaine` fait archiver les sessions finies
d'une chaîne programmée, `reveils` arme les réveils de reprise. La
nouvelle section, `renommer`, dit : en session cloud, passer à ✅ les
sessions terminées du compte dont le nom commence par ✋ ou ▶️ et porte
le nom du dépôt, autres qu'elle-même, non archivées, qu'aucune tâche
programmée ne vise, chacune une fois l'adresse du dépôt lue dans ses
sources ; le reste du nom ne change pas. Le moteur remplit le nom du
dépôt (celui que portent les noms des sessions) et son adresse ; il
n'imprime l'étape que si cette adresse se déduit, sans quoi aucune
session cloud n'a le dépôt pour source.

Le test vérifie que les deux langues du gabarit ont les mêmes étapes et
les mêmes paramètres, et attend leur liste dans l'ordre. Seule cette
liste change : `"chaine", "reveils"` devient
`"chaine", "renommer", "reveils"`. Aucun autre test de la garde ne
change, leurs dépôts d'essai n'ayant pas d'adresse ; un test nouveau
joue l'étape sur un dépôt qui en a une, en français et en anglais.

## Éléments cités

- B-0446@b6f573a7 — le besoin : les sessions finies du projet passent à ✅ à la reprise, avec la règle que tu as choisie le 14 décembre.
- T-0295@e755408a — la tâche qui livre l'étape `renommer` de la garde et son test.
- ADR-0141@dd856537 — la décision de l'agent sur la place de la règle : une étape imprimée seulement si l'adresse du dépôt se déduit.
- ADR-0139@403b0c63 — la décision du 14 décembre qui avait logé l'archivage de la chaîne dans le texte d'une étape existante, faute d'un paramètre à remplir.

## Où regarder

- Le test, ligne 1012 : [tests/test_passation.py](https://github.com/theodubus/memory/blob/d5a865b32e4641f5ee1419caa6701317d3a8fa04/tests/test_passation.py#L1012)
  — la liste des clés qu'il attend.
- Le gabarit des étapes, avant l'ajout : [engine/socle/templates/handoff-steps.md](https://github.com/theodubus/memory/blob/d5a865b32e4641f5ee1419caa6701317d3a8fa04/engine/socle/templates/handoff-steps.md#L63)
  — `chaine` puis `reveils` ; `renommer` se placera entre les deux, son texte résumé ci-dessus.

## Options

- **Valider** : la liste du test gagne `"renommer"` ; l'étape part avec le
  lot. Effort : une ligne. Risque : faible, la liste reste exacte et
  l'étape a son propre test. Réversible : retirer la clé du gabarit, du
  module et de la liste.
- **Refuser** : l'étape ne s'ajoute pas ; la règle se plie dans le texte
  de l'étape `chaine`, sans paramètre : l'agent tire alors lui-même le
  nom du dépôt et ses sources de sa propre session. Effort : moyen.
  Risque : une étape `chaine` plus longue, qui mêle deux règles, et un nom
  de dépôt que le moteur ne garantit plus. Réversible.

## Conséquences

Si tu valides, le lot se livre tel quel : à la prochaine reprise, en
session cloud, les sessions finies du projet passent à ✅. Si tu refuses,
l'agent réécrit la règle dans l'étape `chaine` et le lot part ensuite.
Sans réponse, le renommage attend ; la tâche du nom de la session dès le
premier tour part seule.

## Recommandation

Valider. Vérifié : avec l'étape ajoutée, seul ce test échoue dans
`tests/test_passation.py`, sur cette liste ; le test nouveau passe en
français et en anglais ; les sources de cette session portent
`https://github.com/theodubus/memory`, l'adresse que le moteur déduit du
dépôt. Supposé : celles des autres sessions cloud la portent de même.

## Réponses possibles

- `valider` — la liste de `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres` gagne `"renommer"`, et le lot livre l'étape.
- `refuser` — la règle se plie dans le texte de l'étape `chaine`, sans clé nouvelle.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
