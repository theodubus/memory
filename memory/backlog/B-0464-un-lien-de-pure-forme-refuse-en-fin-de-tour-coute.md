<!-- socle: couche=backlog zone=publique -->
# B-0464 — Un lien de pure forme refusé en fin de tour coûte un tour entier relu, même pour un chemin que le message dit à écrire ou retiré

> statut : ouvert · origine : J-2026-12-16-E · lu : backlog@61369264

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

## Satisfait quand

- [ ] Un défaut de forme d'un lien ne coûte plus un tour entier relu, de la façon que Théo a choisie
