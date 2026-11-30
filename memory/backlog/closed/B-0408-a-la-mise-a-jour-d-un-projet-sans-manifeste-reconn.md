<!-- socle: couche=backlog zone=publique -->
# B-0408 — À la mise à jour d'un projet sans manifeste reconnu, l'installeur détecte Python dans le moteur que le socle y a copié

> statut : fait · origine : J-2026-11-30-I · lu : backlog@5646fa13 · ref : D-0261, ce commit · priorité : haute

Vu à la mise à jour de turtle_survival, le 30 novembre : un jeu en
JavaScript sans `package.json`, équipé avec un adaptateur qui lui est
propre. Relancé sans `--adapter`, l'installeur a annoncé « adaptateur :
javascript, python (détecté) » et posé un second adaptateur, Python,
dans un projet qui n'a pas de Python. Son agent l'a retiré avant tout
commit ; sinon, il partait dans la demande des fichiers protégés de la
mise à jour, que l'humain approuve. Le défaut revient à chaque mise à
jour d'un tel projet.

La cause, lue dans le code : `detecter_adaptateur`
(`engine/socle/installer.py`) liste les fichiers du dépôt par
`outils.fichiers_courants`, qui garde `.socle/` ; faute de manifeste
reconnu, le moindre fichier `.py` y fait conclure à Python, et le moteur
que le socle a copié dans `.socle/` en est plein. `_fichiers_du_projet`,
dans le même fichier, écarte déjà les fichiers du socle et de `.claude/`
pour les autres langages. À la première installation, `.socle/` n'existe
pas encore : seule la mise à jour est touchée.

## Satisfait quand

- [x] La mise à jour d'un projet sans manifeste reconnu ni fichier Python à lui ne détecte ni ne pose d'adaptateur Python
