<!-- socle: couche=backlog zone=publique -->
# B-0503 — Une mise à jour que l'agent ne peut pas pousser ne se défait pas non plus : la demande qui cite ses fichiers les épargne, même jamais poussée

> statut : fait · origine : J-2026-12-22-AJ · lu : backlog@b716951d · ref : ce commit

Vu chez turtle_survival le 22 décembre
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md`, gêne 2) :
la mise à jour posée, un contrôle nouveau a refusé le push de la demande qui
cite ses fichiers. L'agent a voulu remettre ces fichiers au dernier commit, et
le hook l'a refusé, parce que cette demande les cite. Rien ne pouvait avancer
ni reculer, et tout n'existait que dans le conteneur. JustCook avait buté sur
le même refus le même jour. La contradiction des deux contrôles est corrigée
(B-0501) ; un autre contrôle nouveau recréerait l'impasse.

D-0098 garde les fichiers qu'une demande en attente cite, parce que l'humain
doit pouvoir les y lire. D'une demande jamais poussée, il n'a rien pu lire.

JustCook, le même soir, a buté sur le cas voisin
(`docs/fabrication/justcook/mise-a-jour-2026-12-22-soir.md`, refus 2 et 3) : la
demande était poussée, le commit des fichiers protégés ne l'était pas. Défaire
ce commit local pour corriger d'abord la demande est refusé, et la demande
corrigée ne couvre plus les fichiers tant qu'elle n'est pas poussée. T-0356 ne le
couvre pas ; à trancher dans le lot, sans rouvrir ce qu'une demande poussée
protège.

## Modèle de menace

La remise ne lève que le refus dû à une demande que l'origine n'a pas, à
l'état de sa dernière lecture. Elle ne remet un fichier qu'à son dernier
commit, par les seules formes qui passent déjà ; une demande poussée, ou à
laquelle l'humain a répondu, épargne ses fichiers comme avant. Les réglages de
Claude Code restent à l'humain, remise comprise (D-0099) : une mise à jour qui
les change, comme la 0.3.1 sous une politique qui permet la fusion, ne se
défait donc pas en entier. À trancher dans la tâche.

## Satisfait quand

- [x] Une mise à jour dont la demande n'est jamais partie se défait par l'agent, sans geste de l'humain

Ce qui est tenu (ADR-0167) : elle se défait par les formes de remise que
l'agent a déjà, fichier par fichier. Ce qui ne l'est pas, tranché par Théo
(D-0099) : les réglages de Claude Code, qu'une mise à jour change rarement ;
celle-là demande encore son geste pour ce seul fichier.
