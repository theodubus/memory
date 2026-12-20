<!-- socle: couche=backlog zone=publique -->
# T-0322 — Le bloc de la feuille de route : le retrait des besoins sous un jalon à 3 espaces, les lignes coupées par le socle à 34 caractères, la suite sous le texte

> statut : fait · origine : J-2026-12-20-S · besoin : B-0471 · ref : D-0318@f07a8144, D-0326@57d8cffc, ce commit · lu : backlog@ae694a60

Sur D-0318@f07a8144 (A et B2) : dans le bloc de code de
`socle roadmap --format markdown`, le retrait des besoins sous un jalon
passe à 3 espaces, au lieu de s'aligner sous son titre, et le socle
coupe lui-même les lignes à 34 caractères, la suite sous le texte. La
spécification d'abord, dans le lot ; puis, avant le code, une question
à Théo dans la conversation qui nomme chaque test dont la valeur
attendue change, avec sa valeur avant et après, et sa réponse consignée
en séance. Le guide, les notes de version et `roadmap.py`, qui disent
qu'un téléphone fait défiler le bloc, se récrivent (J-2026-12-20-K).

## Fait quand

- [x] La spécification de la feuille de route dit le retrait et la coupure du bloc
- [x] Un test : chaque ligne du bloc tient en 34 caractères, sa suite sous sa colonne, et les besoins d'un jalon retirés de 3 espaces
