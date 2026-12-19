<!-- socle: couche=backlog zone=publique -->
# B-0464 — Un lien de pure forme refusé en fin de tour coûte un tour entier relu, même pour un chemin que le message dit à écrire ou retiré

> statut : fait · origine : J-2026-12-16-E · lu : backlog@61369264 · ref : T-0314, D-0304

Le constat 8 de chess (J-2026-12-16-E) : le contrôle des liens de la fin de tour
(`links.problemes`) bloque un message qui nomme entre accents graves un
fichier que la phrase dit à écrire (« le script tools/seance-c5.sh »,
entre accents graves) ou retiré (« memory/handoff.md retiré », de même), puis, le 16 décembre, un
compte rendu qui citait une pull request par son numéro sans son lien,
et un autre qui recopiait le refus d'un hook où `CHANGES.md` paraissait
sans son dossier. Chaque blocage coûte un tour entier, le contexte relu
(environ 330 000 jetons ce soir-là) : trois des cinq blocages de la
session de chess du 15 décembre au soir portaient sur des liens. Écarté
au tri de J-2026-12-16-B (« des fautes de l'agent que le contrôle
attrape ») ; il revient, revu, avec son coût mesuré.

Chess propose qu'un constat de pure forme des liens ne bloque pas le
tour mais s'attache au suivant, ou ne bloque qu'au récap de clôture, et
qu'un chemin dit à écrire ou retiré ne soit pas un lien. La conception
n'était pas tranchée : moins de blocages, c'est aussi un lien mort qui
peut parvenir à l'humain. Théo a choisi de ne plus bloquer, le constat
signalé à l'agent au tour suivant (D-0304) ; sa tâche est T-0314.

## Spécification

Écrite le 16 décembre (J-2026-12-16-AC), pour T-0314 ; la session qui
l'implémente la reprend, et une ADR la fixe.

- **Ce qui ne bloque plus.** Les constats de `links.problemes`, liens
  morts et demandes en attente citées sans leur lien. Les autres
  contrôles de la fin de tour ne changent pas : récap, branches à
  supprimer absentes de l'origine, feuille de route (D-0308), langue,
  contexte.
- **À la fin du tour.** Sans autre refus, la fin de tour ne bloque pas :
  elle garde les constats et les dit à l'humain dans son message
  (`systemMessage`), qu'il voie tout de suite qu'un lien ne mène nulle
  part. Quand un autre contrôle bloque, les constats se joignent à sa
  raison, comme aujourd'hui : le tour relancé les corrige sans coût de
  plus, et rien ne se garde.
- **Où ils se gardent.** Dans le dossier de trace du socle, que git
  ignore, un fichier par session, nommé de son identifiant, qui porte
  les constats ; chaque fin de tour de la session le remplace par les
  siens, ou le retire s'il n'en a pas.
- **Par où le tour suivant les reçoit.** Le hook avant outil, déjà posé
  dans chaque projet : au premier appel d'outil de la session après
  cette fin de tour, il les rend à l'agent
  (`hookSpecificOutput.additionalContext`, que la documentation des
  hooks de Claude Code donne pour PreToolUse : « String added to
  Claude's context alongside the tool result »), avec la consigne de
  redonner ces liens corrigés dans sa réponse, puis retire le fichier.
  Aucun hook nouveau, donc aucun réglage de Claude Code à changer dans
  les projets installés. L'appel d'un sous-agent ne les prend pas : il
  porte la session de l'agent qui l'a lancé, et `agent_id` (F-0029,
  J-2026-12-19-A), et ces liens sont ceux du message de l'agent
  principal. Le premier appel est le premier que voit le hook avant
  outil, dont le `matcher` ne prend ni les lectures ni `Agent`. Un hook `UserPromptSubmit`, qui les rendrait au
  début du tour même sans appel d'outil, demanderait de changer les
  réglages de Claude Code de chaque projet, un fichier protégé.
- **Quand ils s'effacent.** Rendus une fois ; remplacés à la fin de tour
  suivante de la session. Un tour sans appel d'outil ne les reçoit pas :
  l'humain les a lus dans le message de la fin de tour.
- **À vérifier dans la session qui l'implémente.** Que
  `additionalContext` d'un hook avant outil parvient bien à l'agent
  dans cette version de Claude Code : le hook de ce dépôt exécute le
  moteur de l'arbre, une écriture du fichier des constats suivie d'un
  appel d'outil le montre ; sinon, la spécification se rouvre.
  Vérifié le 17 décembre, sous Claude Code 2.1.351 (J-2026-12-17-A,
  F-0028) : le texte parvient à l'agent, joint au résultat de l'outil.
- **Les valeurs attendues.** Les tests qui affirment le blocage sur des
  liens seuls (au moins `TestRecapLuAvantLaCorrectionDesLiens`, dans
  `tests/test_liens.py`, et le défaut injecté `lien-relatif` de
  l'auto-test) changent : une demande à Théo les nomme un à un, une fois
  le code écrit (J-2026-12-16-W).

## Modèle de menace

Le garde-fou s'assouplit, sur la décision de Théo (D-0304). Il arrêtait
tout dernier message qui donne à l'humain un lien qu'il ne peut pas
suivre ; il laisse maintenant passer ce message, une fois. Ce qu'il
garde : l'humain lit à la même fin de tour la liste des liens morts,
dans le message du hook ; l'agent les reçoit au tour suivant, et la fin
de ce tour rejuge son nouveau message. Ce qu'il laisse passer : un lien
mort que l'agent ne corrige pas, s'il ignore le constat ou si son tour
suivant n'appelle aucun outil ; un fichier des constats retiré ou
récrit par l'agent lui-même, qui ne trompe que lui. Le contenu rendu à
l'agent vient du seul moteur, d'un dossier que git ignore : un dépôt
cloné ne peut pas l'y poser pour une session dont il ne connaît pas
l'identifiant.

## Satisfait quand

- [x] Un défaut de forme d'un lien ne coûte plus un tour entier relu, de la façon que Théo a choisie (T-0314, D-0304)
