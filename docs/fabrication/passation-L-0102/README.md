# Passation de L-0102

Le correctif de T-0339, écrit et essayé, qui attend la réponse de Théo à
D-0344 : un test y change ce qu'il attend, et ne se commite qu'après.

1. La réponse consignée, commitée et poussée.
2. `git apply docs/fabrication/passation-L-0102/correctif.patch`, ce
   dossier retiré dans le même commit, avec T-0339, B-0489 et L-0102 clos.
3. `python3 .socle/socle verify --fast` en arrière-plan (environ six
   minutes), la relecture du diff par l'orchestrateur, une pull request.
