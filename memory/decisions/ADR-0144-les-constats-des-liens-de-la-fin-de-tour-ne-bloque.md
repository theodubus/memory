<!-- socle: couche=decisions zone=publique -->
# ADR-0144 — Les constats des liens de la fin de tour ne bloquent plus seuls : dits à l'humain, gardés par session, rendus à l'agent principal par le hook avant outil

> statut : acceptée · date : 2026-12-19 · source : B-0464@28c80d42, D-0304@4c26ffa2, T-0314@b64be950, F-0028@684b0cc1, F-0029@9d18bda8, ADR-0098@3081a5ed, B-0371@331c76dd, J-2026-12-16-E@13fe07c6 · lu : decisions@884e08ba

## Contexte

Le contrôle des liens de la fin de tour (`links.problemes`) relançait le
tour pour tout lien que l'humain ne pourrait pas suivre et toute demande
en attente citée sans son lien. Chez chess, trois des cinq blocages d'une
soirée portaient sur de tels liens de pure forme, chacun un tour entier
relu, environ 330 000 jetons (B-0464, J-2026-12-16-E). Théo a choisi de ne
plus bloquer, le constat signalé à l'agent au tour suivant (D-0304). La
spécification de B-0464 dit comment ; ADR-0098 borne ce qui touche le hook
de l'agent, et D-0304 en est la raison.

## Décision

1. **La fin de tour ne relance plus le tour pour ses seuls liens.** Quand
   aucun autre contrôle ne le relance (récap, branches à supprimer,
   feuille de route, langue, contexte), elle dit les liens à l'humain dans
   son message (`systemMessage`) et garde leurs constats pour la session.
   Quand un autre contrôle relance le tour, les constats se joignent à sa
   raison, comme avant, et rien ne se garde : le tour relancé les corrige.
   À la relance, les liens qui restent se disent et se gardent de même.
2. **Où ils se gardent.** Dans le dossier de trace du socle, que git
   ignore (`.socle/trace/liens/<session>`), un fichier par session, nommé
   de son identifiant ; chaque fin de tour de la session le remplace par
   les siens ou le retire. Un identifiant qui ne peut pas nommer un
   fichier (vide, avec une barre, commençant par un point) ne garde rien.
3. **Par où l'agent les reçoit.** Le hook avant outil, déjà posé partout :
   au premier appel qu'il laisse passer, il rend leur texte en
   `hookSpecificOutput.additionalContext`, sans décision, joint au
   résultat de l'outil (F-0028), et retire le fichier, qu'il renomme
   d'abord pour qu'un seul de deux appels parallèles le reçoive. Un appel
   refusé ne les prend pas. L'appel d'un sous-agent, qui porte la session
   de l'agent qui l'a lancé et `agent_id` (F-0029), ne les prend pas : ces
   liens sont ceux du message de l'agent principal. Le texte rendu est
   borné à 8 000 caractères.
4. **L'auto-test.** Les défauts de liens (`chemin-inexistant`,
   `chemin-nom-nu`, `lien-relatif`, `pr-sans-lien`, `lien-non-pousse`,
   `demande-sans-lien`) sont attrapés par la fin de tour qui les dit à
   l'humain sans relancer le tour, puis par l'appel d'outil suivant qui les
   rend à l'agent ; un témoin vérifie qu'ils ne sont rendus qu'une fois,
   jamais à un sous-agent, ni après une fin de tour aux liens sains. Le
   témoin de B-0371 refuse le message pour ses liens et le contexte de la
   session, le seul cas où un lien entre encore dans un refus sans récap.

## Conséquences

Un lien mort peut parvenir à l'humain une fois : il en lit la liste à la
même fin de tour, et l'agent le corrige à sa réponse suivante, que la fin
de tour rejuge. Un tour suivant sans appel d'un outil que voit le hook
avant outil (une réponse en texte, ou des seules lectures) ne reçoit pas
les constats, que la fin de ce tour remplace. Aucun réglage de Claude Code
ne change dans les projets installés. Pour défaire : rétablir le blocage
dans `exiger_recap` (`engine/socle/hooks.py`) et retirer `liens_a_rendre`
du hook avant outil.
