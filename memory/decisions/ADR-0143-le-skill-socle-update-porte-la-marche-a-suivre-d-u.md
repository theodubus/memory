<!-- socle: couche=decisions zone=publique -->
# ADR-0143 — Le skill socle-update porte la marche à suivre d'une mise à jour du socle, la même pour tout projet ; sa place et ses octets

> statut : acceptée · date : 2026-12-15 · source : B-0450@946502bc, D-0297@41221a5b, D-0289@d16b6147, C-0030@4d07d603, ADR-0078@a50bf2ef, ADR-0034@abef67cd, ADR-0110@5263f8fb, J-2026-12-15-Q@4983d888 · lu : decisions@2911d6c4

## Contexte

Chaque mise à jour d'un projet équipé passe par un prompt que l'atelier
écrit pour lui et que Théo colle (B-0450). Théo veut un skill du socle
qui la mène sur « mets à jour le socle », avant la mise à jour des
pilotes (D-0297). L'intention est tranchée (J-2026-12-15-Q) : la liste
des différences ne se construit pas, l'installeur imprimant les notes que
la copie n'avait pas (ADR-0078) ; manque la marche à suivre, que le
prompt porte. Sa place et ses octets se fixent avant la tâche (D-0289).

## Décision

Un skill du produit, `socle-update`, que l'installeur pose et protège
comme les autres (ADR-0034) : son gabarit dans
`engine/socle/templates/skills/socle-update/`, en français et en anglais.
Il dit les étapes, la même pour tout projet : compléter un clone
superficiel, cloner le dépôt public du socle hors du projet, lancer
l'installeur sur la branche de la pull request ouverte ou une branche
neuve, sans redonner l'adaptateur ni le propriétaire, faire ce que
demande chaque note imprimée en entier, vérifier ce qu'une mise à jour
garde, suivre « Et maintenant », ouvrir la pull request, faire passer
`socle ci` après la réponse de l'humain, rendre compte. Il ne redit
aucune note. Sa description le fait charger quand l'humain demande de
mettre à jour le socle.

Les octets : le skill, environ 4 500 par langue, sous le plafond de
10 000 ; la section du socle d'`AGENTS.md` le nomme dans sa liste des
skills, une cinquantaine d'octets par langue (l'`AGENTS.md` de ce
dépôt : 15 391 sur 16 000) ; le guide remplace son prompt de session
cloud, environ 900 octets, par la phrase à dire et le prompt court d'un
projet qui n'a pas encore le skill : le guide ne grossit pas. Une note
de version le dit.

La mise à jour qui pose le skill ne le trouve pas dans le projet : le
prompt court fait lire son gabarit dans le clone du socle
(`/tmp/socle/socle/templates/skills/socle-update/SKILL.md`). Ce qu'un
projet attend de plus, l'atelier la forme de son compte rendu, son
message le dit.

## Conséquences

Les prompts de mise à jour des pilotes se réduisent à quelques lignes
qui renvoient au skill, plus le supplément de l'atelier ; leur partie
« Ce qui change » disparaît. Les deux valeurs attendues de
`tests/test_skills.py` qui listent les skills posés gagnent
`socle-update` : un changement mécanique de valeurs que Théo valide
(ADR-0110 ne couvre que les phrases d'un skill). Défaire : retirer le
dossier du gabarit, son nom de la section du socle et des deux valeurs
attendues, et rendre au guide son prompt.
