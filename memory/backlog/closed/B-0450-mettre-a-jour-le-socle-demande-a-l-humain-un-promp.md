<!-- socle: couche=backlog zone=publique -->
# B-0450 — Mettre à jour le socle demande à l'humain un prompt écrit pour chaque projet : un skill du produit, socle-update, le fait sur « mets à jour le socle »

> statut : fait · origine : J-2026-12-15-Q · ref : D-0297@41221a5b, C-0030@4d07d603, J-2026-12-16-B · lu : backlog@d8567510

Chaque mise à jour d'un projet équipé passe aujourd'hui par un prompt
que l'atelier écrit pour lui (`docs/fabrication/chess/prompt-mise-a-jour.md`,
celui de turtle_survival), dont l'humain colle le texte. Théo propose, le
15 décembre, un skill du socle qui mène la mise à jour, pour n'avoir qu'à
dire « mets à jour le socle » ; une fois le socle stable, ses mises à
jour doivent rester faciles (C-0030@4d07d603). Il le veut maintenant,
avant la mise à jour unique des pilotes (D-0297).

L'intention, tranchée dans l'échange (J-2026-12-15-Q) : la liste des
différences ne se construit pas, ni par le moteur ni par un agent ;
l'installeur imprime déjà les notes de version que la copie du projet
n'avait pas, en entier celles qui demandent un geste (ADR-0078). Ce qui
manque est la marche à suivre, la même pour tout projet, que le prompt
porte aujourd'hui : compléter un clone superficiel, cloner le dépôt
public du socle hors du projet, lancer l'installeur sur la bonne branche
sans redonner l'adaptateur ni le propriétaire, lire les notes et faire
ce que chacune demande, suivre « Et maintenant » (la demande des
fichiers protégés en session cloud), ouvrir la pull request, faire
passer `socle ci`, et rendre compte. La partie « Ce qui change » du
prompt, qui redit les notes, disparaît ; seul un supplément propre à
l'atelier peut rester, la forme du compte rendu qu'il attend.

Le skill arrive avec la mise à jour : celle des pilotes qui suit ce
besoin se fait encore par un prompt de quelques lignes (cloner,
installer, puis suivre le skill que l'installeur vient de poser) ; les
suivantes, sur « mets à jour le socle ». Sa place et ses octets se
fixent avant la tâche (D-0289), et sa description dit quand Claude Code
le charge.

## Satisfait quand

- [x] Dans un projet équipé, « mets à jour le socle » suffit à l'agent pour mener la mise à jour jusqu'à la pull request et son compte rendu, sans prompt écrit pour le projet ; la mise à jour des pilotes qui suit se fait par un prompt de quelques lignes qui renvoie au skill
