<!-- socle: couche=demandes zone=publique -->
# D-0352 — Changer la valeur attendue d'un test, pour qu'un échec de fin de tour déjà dit ne bloque plus le tour suivant

> date : 2026-12-22

## Décision demandée

Autoriser l'agent à changer la dernière valeur attendue du test
`test_une_relance_sur_un_echec_inchange_ne_bloque_plus`, dans
`tests/test_hooks.py`, pour qu'un échec que tu as déjà reçu ne fasse plus
répéter l'agent à chaque tour.

## Contexte

**Le projet.** Le socle est l'outillage que ce dépôt fabrique et que tes projets (chess, JustCook, turtle_survival, Alarme) installent : il donne à un agent d'IA sa mémoire, ses contrôles automatiques et ses garde-fous.

**Le chantier.** La version 0.3.2 corrige ce que tes projets ont relevé en passant à la 0.3.0, le 22 décembre. La 0.3.1 est publiée ; tu as demandé d'enchaîner sur la suivante. Cette demande n'en concerne qu'une correction ; les autres avancent sans elle.

**La question.** À la fin de chaque tour, le socle relance ses contrôles. S'ils échouent, il empêche l'agent de conclure et lui demande de corriger. Chez turtle_survival, l'agent ne pouvait rien corriger : il attendait, comme tu le lui avais demandé. Il a été bloqué à plusieurs reprises, et t'a répété son message.

Aujourd'hui, quand l'agent finit de nouveau sans que rien ait changé, le
socle le laisse finir et t'envoie le rapport de l'échec. Mais au tour
suivant, il recommence : il bloque encore, sur les mêmes fichiers et le même
échec, que tu as déjà lus. C'est ce qu'un test affirme, et c'est ce que la
correction change.

Un « tour » est tout ce que l'agent fait entre un de tes messages et sa
réponse finale. Un échec est « le même » si aucun fichier n'a changé et si les
mêmes contrôles échouent.

Le test joue trois fins de tour de suite sur le même échec :

| Fin de tour | Aujourd'hui | Après |
| --- | --- | --- |
| La première | bloque | bloque, inchangé |
| La relance, sans changement | passe, le rapport t'est envoyé | inchangé |
| La première du tour suivant, sans changement | bloque (« tentative 2/ ») | passe, le rapport t'est envoyé de nouveau |

Seule la troisième ligne change. Deux tests nouveaux s'y ajoutent : l'un pour
ce cas, l'autre pour vérifier qu'un fichier changé, ou un autre contrôle en
échec, bloque comme avant.

## Éléments cités

- B-0504@9ced7fb3 — le besoin : une session qui attend l'humain sur un échec
  qu'elle ne peut pas corriger ne lui répète plus son message à chaque tour.
- T-0357@8de7b709 — la tâche qui fera ce changement, si tu l'autorises.
- ADR-0061@514e0797 — la décision du 11 novembre qui laisse passer la relance
  sans changement, et qui faisait bloquer de nouveau le tour suivant.

## Où regarder

- Le test, sa dernière ligne (« tentative 2/ », ligne 832) :
  [tests/test_hooks.py](https://github.com/theodubus/memory/blob/e2e092de0724624cf4f6a62c18411d31fbbef764/tests/test_hooks.py#L812-L832)
- Le compte rendu de turtle_survival, sa gêne 3, pour vérifier que c'est bien
  ce qui t'a gêné :
  [docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md](https://github.com/theodubus/memory/blob/e2e092de0724624cf4f6a62c18411d31fbbef764/docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md)

## Options

- **Changer la valeur attendue** : un échec déjà dit ne bloque plus tant que
  rien ne change. Effort : petit, une condition et deux tests. Risque : faible,
  un agent qui aurait pu corriger au tour suivant n'y est plus poussé par ce
  blocage ; le commit, l'envoi et la CI refusent toujours. Réversible : la
  condition se retire.
- **Ne rien changer** : l'agent continue de se répéter, une fois par tour, tant
  qu'il attend sur un échec qu'il ne peut pas corriger. Effort : aucun. Risque :
  aucun de plus qu'aujourd'hui. Réversible : la question peut se reposer.

## Conséquences

- Si tu valides : la correction part dans la 0.3.2, avec ce seul test changé.
- Si tu refuses : le comportement reste, et le besoin se clôt sans suite.
- Sans réponse : la 0.3.2 avance sans cette correction, qui attend.

## Recommandation

Valider.

**Vérifié** : le code bloque bien de nouveau au tour suivant, et le test cité
l'exige ; c'est le seul test, à la lecture, qui affirme le contraire de la
correction. La relecture du lot précédent a rejoué six tours sur le même
échec : les tours 1, 2, 4 et 5 bloquent, les tours 3 et 6 passent.

**Supposé** : que les trois refus de turtle_survival viennent tous du socle.
Claude Code a aussi, en session cloud, son propre contrôle de fin de tour, que
cette correction ne touche pas.

## Réponses possibles

- `valider` — l'agent change cette valeur attendue et livre la correction dans la 0.3.2.
- `refuser` — le test et le comportement restent, le besoin se clôt sans suite.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
