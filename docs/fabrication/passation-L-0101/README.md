# Passation de L-0101

Le correctif de T-0338, écrit et essayé, qui attend la réponse de Théo à
D-0341 : un test y change une valeur attendue, et ne se commite qu'après.

1. La réponse consignée, commitée et poussée.
2. `git apply docs/fabrication/passation-L-0101/correctif.patch`, puis
   retirer ce dossier dans le même commit.
3. `.claude/settings.json` est déjà commité sur la branche, à l'empreinte
   que cite D-0341 ; l'installeur, relancé en mode amont, ne le change pas.
4. `python3 .socle/socle verify --fast` (environ 5 min 30 s, à lancer en
   arrière-plan), la relecture du diff (une centaine de lignes, sans garde-fou ni
   format : l'orchestrateur relit lui-même), la pull request, sa fusion.
5. Après la fusion, `get_session` sur une session neuve sous Opus 5.6 :
   `source` à `settings`. La clé générale se mesure de même sous un modèle
   à 1M que la liste ne nomme pas.
