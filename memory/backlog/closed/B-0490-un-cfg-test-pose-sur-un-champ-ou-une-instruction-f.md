<!-- socle: couche=backlog zone=publique -->
# B-0490 — Un #[cfg(test)] posé sur un champ ou une instruction fait prendre le bloc suivant entier pour du test : tests.regression refuse à tort un correctif Rust, sans exemption possible

> statut : fait · origine : J-2026-12-21-AX · priorité : haute · lu : backlog@73a2e636 · ref : ce commit

Retour bloquant de chess, rapporté par Théo le 21 décembre (son texte
exact au journal, J-2026-12-21-AX) : deux pull requests de chess, 422 et
423, sont arrêtées. Vérifié dans le code : `zones_de_test`
(`engine/socle/tests_reader.py`) ouvre une zone à chaque ligne que
`test_module` reconnaît, jusqu'à la fin du premier bloc d'accolades qui
suit, sans regarder l'item marqué. Sur un champ de structure ou une
instruction, c'est le bloc suivant entier, du code, qui passe pour du
test : `tests.regression` greffe sur le parent des lignes de code sans la
fonction qu'elles appellent, et refuse un correctif juste.

## Modèle de menace

`tests.regression` arrête un correctif sans test qui échoue sur son parent ;
cela ne change pas. Une zone trop large greffe du code sur le parent et
refuse à tort ; une zone trop courte laisse une aide derrière, et refuse
aussi. Il ne protège pas contre qui écrirait exprès du code illisible au
lecteur de blocs, qui ne connaît pas la grammaire du langage.

## Satisfait quand

- [x] Un correctif Rust dont le fichier porte un `#[cfg(test)]` sur un champ ou une instruction passe `tests.regression` quand ses tests échouent sur le parent
