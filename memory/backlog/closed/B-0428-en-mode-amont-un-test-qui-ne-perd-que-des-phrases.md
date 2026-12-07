<!-- socle: couche=backlog zone=publique -->
# B-0428 — En mode amont, un test qui ne perd que des phrases de la section du socle d'AGENTS.md, du guide ou des étapes de reprise de la garde passe tests.attendus sans validation, comme un gabarit de skill

> statut : fait · origine : J-2026-12-07-U · lu : backlog@0778d979 · ref : J-2026-12-07-AC

La suggestion 1 de la revue de cap 16, retenue par Théo (D-0279,
J-2026-12-07-Q). Depuis B-0353 (ADR-0110), en mode amont, un test qui ne
perd que des phrases d'un gabarit de skill passe `tests.attendus` sans
validation, la revue du lot les jugeant
(`engine/socle/checks_tests.py`, `juge_des_skills`). Le reste du texte
que l'agent lit en exige une : la section du socle du gabarit
d'`AGENTS.md` et le guide (`HELP.md`), qu'ADR-0110 dit de même nature
qu'un skill, et les étapes de reprise que la garde imprime
(`engine/socle/handoff.py`), où ADR-0131 a mis la procédure du skill
`socle-handoff`. Dans la fenêtre de la revue, cinq des neuf réponses de
Théo étaient de ces autorisations (D-0266, D-0267, D-0269, D-0274,
D-0277). La validation reste due pour les verdicts d'un contrôle, les
formats que Théo a validés, et en mode projet.

À trancher dans sa spécification : comment les étapes de la garde, des
phrases d'un module Python, se reconnaissent (un gabarit texte hors du
code, auquel le mécanisme d'ADR-0110 s'applique tel quel, ou une liste
de leurs phrases) ; une validation couvrant tout test qui affirme
l'ancienne forme du changement validé, l'option de la suggestion.
Un garde-fou s'assouplit : son modèle de menace s'écrit avant sa tâche,
puis une demande validée (politique, point 1).

## Spécification

Lu : ADR-0110@5263f8fb, ADR-0111@181e2ff2, ADR-0131@922a7754,
D-0279@36a80a54.

**Le gain, recompté.** Des cinq autorisations de la fenêtre de la revue,
deux tombent sous ce besoin, les étapes de la garde : D-0269 et D-0277.
D-0266 change le verdict d'un contrôle (la recopie de la feuille de
route), D-0267 et D-0274 un format que Théo a validé (la ligne de la
tâche prête) : elles restent dues. D-0265, juste avant la fenêtre, y
tombe aussi (la phrase de la reprise du gabarit d'`AGENTS.md`). Tout de
suite : T-0273, et le test du guide que B-0427 change (`tests/test_skills.py`,
« 150 000 jetons de contexte »).

**Le gabarit d'`AGENTS.md` et le guide.** Le juge d'ADR-0110
(`juge_des_skills`, `engine/socle/checks_tests.py`) prend pour textes de
l'agent, outre les gabarits de skills, `<moteur>/socle/templates/AGENTS*.md`
et `<moteur>/socle/HELP*.md`. Un test se juge sur eux s'il nomme un skill,
`AGENTS` ou `HELP` (la garde d'ADR-0111, point 1, élargie). Le reste de la
règle ne change pas : mode amont seul, phrases d'au moins douze
caractères, chacune dans un texte de l'agent que la plage change, l'une
au moins quittée, aucune dans une chaîne d'un module du moteur. S'y
ajoute : aucune dans un autre fichier texte du paquet (`FORMAT.md`, les
gabarits des demandes, de l'approbation, des questions, les notes de
version) : un format que Théo a validé n'est pas un texte de l'agent. Ni
dans les sections « Politique d'autonomie » et « Ne jamais » du gabarit
d'`AGENTS.md` (« Autonomy policy », « Never »), lues à la base : elles
disent les règles qu'aucun script n'applique, et des tests en figent des
phrases.

**Les étapes de la garde.** Elles sortent de `engine/socle/handoff.py` et
de `messages_en.py` vers un gabarit texte nouveau du dossier des
gabarits, handoff-steps.md et handoff-steps.en.md : une
section `## <clé>` par étape, son texte dessous, ses paramètres `{nom}` ;
`etapes()` les lit dans la langue de la mémoire. Leurs tests ne recopient
plus leur texte : ils attendent, cas par cas, la suite des clés et leurs
paramètres, et le texte qu'en rend le gabarit (une aide de
`tests/test_passation.py`). Changer le texte d'une étape ne change alors
aucun test ; changer l'étape que la garde choisit dans un cas change une
clé du test, sous la règle commune. Le verdict de la garde et l'en-tête
« Étapes de la reprise : » restent dans le module. Écarté : juger ces
tests sur leurs phrases, que les paramètres remplis (« travail est la
branche d'une autre session ») ne laissent pas retrouver dans le gabarit
sans une règle lâche.

**Écarté : une validation qui couvre tout test de l'ancienne forme.**
Elle n'aurait évité que D-0274, une fois en 280 demandes, et changerait
le format des demandes.

## Modèle de menace

Ce que l'agent pourrait faire : (a) changer, avec son test, une règle du
gabarit d'`AGENTS.md` ou du guide que Théo a décidée ; (b) affaiblir le
test d'un comportement sous couvert de ces textes ; (c) changer ce que
la garde fait dans un cas sous couvert du texte d'une étape.

Fermé :

- (b) Comme pour un skill (ADR-0111) : assertion par assertion, une
  phrase d'un module ou d'un format du moteur refuse ; une assertion sans
  phrase refuse ; un test qui ne nomme ni skill, ni `AGENTS`, ni `HELP`
  garde la règle commune.
- (a), pour les règles qu'aucun script n'applique : une phrase des
  sections « Politique d'autonomie » et « Ne jamais » refuse, comme une
  phrase du moteur.
- (c) Le choix de l'étape est une clé du test : le changer est refusé
  sans validation. Seul le texte d'une étape est libre.

Laissé ouvert, et pourquoi c'est accepté :

- (a), pour le reste du gabarit et le guide : le gabarit est déjà libre
  en mode amont, seuls quelques tests en figent des phrases. Une règle que
  Théo a décidée ne change que par sa décision, que le lot cite ; la
  revue du lot le vérifie. En mode projet, rien ne change.
- Le texte d'une étape peut dire autre chose que ce que fait la garde,
  comme le texte d'un skill : la revue du lot le juge (ADR-0110, (c)).

## Satisfait quand

- [x] En mode amont, un test qui ne perd que des phrases de la section du socle du gabarit d'`AGENTS.md` ou du guide passe `tests.attendus` sans validation
- [x] Le texte d'une étape de la garde change sans qu'aucun test ne change ; l'étape choisie dans un cas reste sous validation
- [x] Un test qui perd une phrase d'un verdict de contrôle, ou d'un format que Théo a validé, reste refusé sans validation
