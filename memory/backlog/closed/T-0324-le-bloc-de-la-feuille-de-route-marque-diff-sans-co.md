<!-- socle: couche=backlog zone=publique -->
# T-0324 — Le bloc de la feuille de route marqué diff, sans coupure, les besoins d'un jalon à 3 espaces ; le terminal garde 48

> statut : fait · origine : J-2026-12-20-AE · besoin : B-0477 · ref : D-0329@e0c506dc, D-0330@1f4f115d, ADR-0151@ca898639, ADR-0147@63e3ca40, ce commit · lu : backlog@e750728e

Sur D-0329@e0c506dc (l'option A) : `socle roadmap --format markdown`
met la feuille de route dans un bloc de code marqué `diff`, que le
téléphone de Théo fait défiler, chaque entrée sur sa ligne, sans
coupure ; les besoins d'un jalon y restent à 3 espaces (le A de D-0318),
le terminal garde ses 48 caractères et ses besoins sous le titre du
jalon. La fin de tour reconnaît la sortie collée coupée à 48, ou sans
coupure aux besoins à 3 espaces, et plus celle coupée à 34. La
spécification d'abord, dans le lot ; puis, avant le code, une question à
Théo dans la conversation qui nomme chaque test dont la valeur attendue
change, avec sa valeur avant et après, et sa réponse consignée en
séance. Le guide, les notes de version, la spécification et
`roadmap.py`, qui disent qu'un téléphone ne fait pas défiler le bloc, se
récrivent ; une décision remplace ADR-0151@ca898639.

## Fait quand

- [x] La spécification de la feuille de route dit le bloc marqué `diff`, sans coupure
- [x] Un test : le bloc s'ouvre par une clôture marquée `diff`, chaque entrée sur sa ligne, les besoins d'un jalon à 3 espaces, le terminal coupé à 48
- [x] Un test : la fin de tour reconnaît la sortie collée sans coupure aux besoins à 3 espaces, et refuse celle coupée à 34
