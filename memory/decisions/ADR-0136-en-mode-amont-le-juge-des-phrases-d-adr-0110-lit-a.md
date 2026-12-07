<!-- socle: couche=decisions zone=publique -->
# ADR-0136 — En mode amont, le juge des phrases d'ADR-0110 lit aussi le gabarit d'AGENTS.md et le guide, hors de ses deux sections gardées et des autres fichiers du paquet ; les étapes de la reprise lisent leur texte dans un gabarit, que leurs tests attendent par clé

> statut : acceptée · date : 2026-12-07 · source : B-0428@bd7e51c6, D-0281@5a8e9022, J-2026-12-07-Z@8465789d, T-0275@ede1ef4b, ADR-0110@5263f8fb, ADR-0111@181e2ff2, ADR-0131@922a7754, ADR-0078@a50bf2ef · lu : decisions@d544e666

## Contexte

B-0428 étend l'exception d'ADR-0110 au reste du texte que l'agent lit :
le gabarit d'`AGENTS.md`, le guide, et les étapes de la reprise que la
garde de la passation imprime (ADR-0131). Sa spécification et son modèle
de menace, qui font foi, sont validés par Théo (D-0281, `valider`,
J-2026-12-07-Z), avec le changement une fois des huit tests de la garde
et de la constante `CHAINE` de `tests/test_passation.py`. Cette décision
dit comment T-0275 l'applique, et les choix que la spécification laissait
ouverts.

## Décision

1. **Les textes de l'agent.** `juge_des_skills`
   (`engine/socle/checks_tests.py`) prend pour textes de l'agent
   `templates/skills/*/SKILL*.md`, `templates/AGENTS*.md` et `HELP*.md`
   du paquet (`TEXTES_DE_L_AGENT`). Chaque phrase perdue doit être, à la
   base, dans l'un d'eux que la plage change, et l'une au moins n'être
   plus dans aucun à la révision jugée. La garde d'ADR-0111 juge un test
   qui nomme `SKILL`, `skills`, `AGENTS` ou `HELP` (`lit_un_skill`, qui
   garde son nom, comme `juge_des_skills`, que des tests nomment ; le
   message « il suit le gabarit `…` » de même, guide compris).
2. **Les refus nouveaux**, lus à la base, après ceux d'ADR-0111 :
   - une phrase dans une section gardée d'un gabarit d'`AGENTS.md`,
     changé ou non : la section dont le titre commence par « Politique
     d'autonomie », « Ne jamais », « Autonomy policy » ou « Never »,
     jusqu'au titre suivant de même niveau ou plus haut
     (`sections_gardees`). Ces sections sont aussi ôtées du texte où une
     phrase cherche sa source, une coupure à leur place : une phrase qui
     en enjambe le bord n'a pas de source ;
   - une phrase contenue, blancs réduits, dans un autre fichier du paquet
     que ses modules Python et ses textes de l'agent : `FORMAT.md`, les
     gabarits des demandes, de l'approbation, des questions, de la
     mémoire, de la politique et des garde-fous, les adaptateurs, les
     notes de version, et le gabarit des étapes de la reprise.
3. **Les étapes de la reprise.** Leur texte sort de `etapes()`
   (`engine/socle/handoff.py`) et de `messages_en.py` vers
   `templates/handoff-steps.md` et `handoff-steps.en.md` : une section
   `## <clé>` par étape, son texte dessous, ses lignes jointes par une
   espace, ses paramètres `{nom}` ; ce qui précède la première section ne
   compte pas. Les onze clés : `retard`, `branche-par-defaut`,
   `sa-pull-request`, `autre-branche-fusion`, `partir-de-la-reference`,
   `autre-branche`, `premier-commit`, `prune-apres-fusion`, `prune`,
   `chaine`, `reveils`. `etapes()` choisit les clés et leurs paramètres,
   puis lit le gabarit à chaque appel, dans la langue des messages, celle
   de la mémoire du projet (`textes_des_etapes`). Restent dans le module,
   sous la règle commune : l'en-tête « Étapes de la reprise : », le
   verdict de la garde, et les paramètres qui sont du texte (« la branche
   par défaut », « {fenetre} à {heure} », le nom des fenêtres, le
   séparateur des réveils).
4. **Leurs tests.** Les huit tests et `CHAINE` attendent la suite des
   clés et leurs paramètres (`etape`), et comparent la sortie au texte
   qu'en tire du gabarit une aide du fichier (`texte_des_etapes`), qui le
   lit sans le module et exige chaque paramètre ; ceux qui passent par la
   commande comparent aussi, en anglais, la sortie de la fonction
   (`attendre`). Un test change le texte de chaque étape dans une copie
   des gabarits et rejoue ces tests : ils passent tels quels.
5. **Le paquet.** Le gabarit part avec lui : l'installeur, la
   distribution et l'empreinte prennent le paquet entier ; un test
   installe un projet et y lit le gabarit par son moteur.
6. **L'auto-test** prépare une fois une origine en mode amont (son verrou,
   des phrases d'essai dans le gabarit d'`AGENTS.md`, le guide et
   `FORMAT.md` de son moteur, et le test qui les lit). Deux défauts : un
   test qui suit une phrase de « Ne jamais » que le guide redit, et une
   phrase que `FORMAT.md` porte aussi ; un témoin, une phrase libre
   quittée, qui passe la CI. Ses phrases s'assemblent de mots courts :
   écrites d'un bloc dans `selftest.py`, un module du moteur, elles
   seraient du moteur.

## Modèle de menace

Celui de B-0428, appliqué tel quel. Fermé : (a) pour les deux sections
gardées, (b) une phrase d'un module, d'un autre fichier du paquet ou d'une
section gardée refuse, assertion par assertion, et une assertion sans
phrase aussi, (c) le choix d'une étape est une clé du test. Laissé ouvert,
comme B-0428 l'accepte : (a) pour le reste du gabarit et le guide, et le
texte d'une étape qui dirait autre chose que ce que fait la garde, que la
revue du lot juge. S'y ajoutent :

- Renommer le titre d'une section gardée la ferait perdre au juge : un
  test exige les deux sections dans chaque langue du gabarit, et ce titre
  est lui-même une phrase gardée.
- Le gabarit des étapes est un autre fichier du paquet, pas un texte de
  l'agent : un test qui en perd une phrase reste sous validation, du côté
  strict ; ses propres tests ne la recopient plus.
- Une phrase qu'une plage ajoute à une section gardée n'y était pas à la
  base : elle n'y est pas gardée, mais n'y était pas non plus perdue.

## Conséquences

En mode amont, un lot qui change une phrase du gabarit d'`AGENTS.md` (hors
des deux sections) ou du guide change les tests qui la recopiaient sans
demande ; changer le texte d'une étape de la reprise ne change aucun test.
En mode projet, rien ne change, et la garde imprime les mêmes étapes,
mot pour mot, dans les deux langues : aucune note de version (ADR-0078).
Pour défaire : retirer `templates/AGENTS*.md` et `HELP*.md` de
`TEXTES_DE_L_AGENT` ; le gabarit des étapes peut rester.
