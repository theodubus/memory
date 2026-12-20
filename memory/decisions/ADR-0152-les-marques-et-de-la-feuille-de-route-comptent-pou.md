<!-- socle: couche=decisions zone=publique -->
# ADR-0152 — Les marques ▶ et ✓ de la feuille de route comptent pour deux caractères dans la largeur d'une ligne

> statut : acceptée · date : 2026-12-20 · source : B-0471@ff2a4b8b, J-2026-12-20-AB@6070a088, ADR-0151@ca898639 · lu : decisions@5a0e895e

## Contexte

Le bloc coupé à 34 caractères (ADR-0151@ca898639), collé dans la
conversation, se lit aligné sur le téléphone de Théo, sauf une ligne de
34 caractères qui porte ▶ : sa fin repart en colonne 0
(J-2026-12-20-AB@6070a088). Son application dessine ▶ et ✓ plus larges
qu'un caractère, de près des trois quarts ; « · » a la largeur des
autres.

## Décision

Dans la largeur d'une ligne, une marque large de sa tête (`LARGES` :
✓ et ▶) compte pour deux caractères (`roadmap._plier`), au terminal
comme dans le bloc : un terminal qui les dessine étroites coupe au pire
un mot plus tôt. La suite de la ligne garde sa colonne, celle des
caractères. Une marque dans un titre ne se compte pas : aucun n'en porte.

## Conséquences

Une ligne qui porte ▶ ou ✓ tient sur le téléphone ; aucune valeur
attendue ne change. Sur l'écran, la suite d'une telle ligne commence
d'un peu moins de trois quarts de caractère avant son texte. Se défait
en vidant `LARGES`.
