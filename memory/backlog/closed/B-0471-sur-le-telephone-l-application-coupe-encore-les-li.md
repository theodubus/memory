<!-- socle: couche=backlog zone=publique -->
# B-0471 — Sur le téléphone, l'application coupe encore les lignes du bloc de la feuille de route, et leur suite repart en colonne 0 : l'alignement se perd

> statut : fait · origine : J-2026-12-20-F · ref : B-0470@d823e1ff, C-0036@1dd1e2aa, D-0228, D-0332 · lu : backlog@0c558718

Théo, mot pour mot, sur la feuille de route de la fin de session du
20 décembre, collée sans coupure (T-0318), avec une capture de son
téléphone : « Regarde la feuille de route, c'est mieux mais c'est
obviously pas encore reglé ». Une gêne qu'il nomme (C-0036@1dd1e2aa).

Vu sur la capture : l'application ne fait pas défiler le bloc de code,
elle coupe chaque ligne à sa largeur, environ 34 caractères à cette
taille de police (« l'humain demande n'archive pas les » tient, le mot
suivant passe à la ligne), et la suite d'une ligne repart en colonne 0,
sous le numéro ou la marque, et non sous sa colonne. Le retrait des
besoins d'une étape (13 espaces sous « 1. [109/111] ») mange plus d'un
tiers de la largeur. Théo le précise, mot pour mot : « Le probleme de la
roadmap n'est pas que le scroll : regarde la capture, l'indentation des
besoin du jalon en court fait la moitié de l'écran » (J-2026-12-20-G). Avant T-0318, la coupure à 48 caractères était
recoupée de même vers 35 (B-0470@d823e1ff). Théo dit avoir désactivé
« wrap long lines » dans les réglages de l'application, sans effet ici.

L'intention est tranchée (D-0318@f07a8144, J-2026-12-20-I) : dans le
bloc de code, le retrait des besoins sous un jalon passe à 3 espaces, au
lieu de s'aligner sous son titre, et le socle coupe lui-même les lignes à
34 caractères, la suite sous le texte. Le lot qui le prend écrit la
spécification d'abord, puis nomme à Théo chaque test dont la valeur
attendue change.

## Satisfait quand

- [x] Sur le téléphone de Théo, la feuille de route collée dans la conversation se lit alignée, chaque suite de ligne sous sa colonne
