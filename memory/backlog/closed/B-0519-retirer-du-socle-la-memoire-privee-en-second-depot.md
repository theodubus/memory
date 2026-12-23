<!-- socle: couche=backlog zone=publique -->
# B-0519 — Retirer du socle la mémoire privée en second dépôt, qu'aucun projet n'utilise et qui ne marche pas en session cloud

> statut : fait · origine : J-2026-12-23-AH · ref : D-0366, ADR-0013@79585ee1, B-0513, B-0517, ce commit · lu : backlog@45239d37

Théo le demande après avoir retenu la copie publique du code (D-0366), et le confirme pour les deux
modes, second dépôt et mémoire chiffrée (D-0369).

Mesuré (J-2026-12-23-AH) : quatre modules du moteur et 1 990 lignes, sans compter ce qu'ils posent dans
les autres ; dix fichiers de tests, 190 tests, 3 839 lignes. Le mode vient du cadrage d'octobre et il
est déjà dans la version publiée ; environ 2 700 lignes du moteur, celles de la pull request 206, n'y
sont pas encore.

**Ce qui reste** : le contrôle des fuites par une liste de termes privés, dont la copie publique se sert
(B-0518). **Ce qui part aussi** : la mémoire chiffrée dans
le dépôt, l'autre mode du cadrage, qui partage ce code et que personne n'utilise non plus.

Après la fusion de la 206 et avant le code de B-0518, qu'il allège. Les tests supprimés se nomment dans
une demande, une fois le retrait écrit. B-0513 et B-0517 n'ont alors plus d'objet.

**Fait par L-0118** (ADR-0178) : les deux modes partent, avec leurs commandes, leurs contrôles et leur
skill. La liste des termes privés vit dans le fichier private-terms.txt du dossier `.socle/`, et juge ce qui peut devenir public.

## Satisfait quand

- [x] Ni le moteur, ni le guide, ni les skills ne proposent plus un second dépôt pour la mémoire
- [x] Un projet sans mémoire privée ne voit aucun changement, et la note de version dit le retrait
- [x] Le contrôle des fuites par termes privés reste, avec ses tests
