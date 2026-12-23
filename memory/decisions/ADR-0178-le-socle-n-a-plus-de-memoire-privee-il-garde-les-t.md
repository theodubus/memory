<!-- socle: couche=decisions zone=publique -->
# ADR-0178 — Le socle n'a plus de mémoire privée ; il garde les termes privés, pour un dépôt privé dont une part du code devient publique

> statut : acceptée · date : 2026-12-23 · source : D-0369@f2304c18, B-0519@5f2b47c5, D-0366@cbb13577 · lu : decisions@41ec222a

## Contexte

Théo retire les deux modes de mémoire privée, le second dépôt et la mémoire chiffrée
(D-0369@f2304c18). Aucun projet ne s'en sert, le second dépôt ne marche pas en session
cloud, et chaque changement du moteur en payait les tests (B-0519@5f2b47c5). Alarme garde
un dépôt privé entier, et publie une copie de son code (D-0366@cbb13577) : le contrôle qui
cherche des termes privés dans ce qui devient public reste, pour elle.

Il restait à trancher où vit la liste des termes, que portait la zone privée, et ce que le
contrôle juge une fois cette zone partie.

## Décision

1. **La mémoire n'a plus qu'une zone.** Le dossier privé, les identifiants en `P`, le
   verrou, la bascule, la conversion, la mise en place, la relecture avant publication, le
   masquage en CI et le skill partent, avec leurs commandes et leurs options.
2. **La liste des termes est .socle/private-terms.txt**, commitée en clair : un dépôt
   privé seul peut l'avoir. Sans elle, rien ne tourne. L'agent y ajoute librement, seul
   l'humain en retire.
3. **Elle juge ce qui peut partir** : le contenu et le nom des fichiers modifiés, à
   l'écriture, à la fin du tour, au commit et en CI. La mémoire, les instructions de l'agent
   et `.socle/` ne partent jamais (D-0366@cbb13577) : les termes s'y écrivent. Les messages
   de commit, les noms de branche et les pull requests ne se jugent plus : ceux d'un dépôt
   privé restent privés, et la copie ne les porte pas. Refuser à l'agent d'y nommer le
   client ne protégerait rien.
4. **Un projet qui garde un mode retiré l'apprend, et ne perd rien** : `prive.mode-retire`
   refuse et dit les deux issues, et l'installeur refuse la mise à jour avant de rien
   poser. Une mise à jour ordinaire retire le skill des projets équipés.

Elle remplace ADR-0013@79585ee1, ADR-0014@a636bd4d, ADR-0019@b5f1e135, ADR-0169@b8261fa5,
ADR-0170@dfb3cbe8, ADR-0171@74dcf5b7, ADR-0172@595a633a, ADR-0173@2117918e,
ADR-0174@624520fd, ADR-0175@89b5b1fe et ADR-0176@68829d0e. D'ADR-0014@a636bd4d, seule la
liste des termes demeure, sous une forme nouvelle.

Écartés : garder la zone privée sans ses modes, qu'aucun projet n'aurait remplie ; déduire
le caractère privé du dépôt de GitHub, que le moteur ne sait pas lire partout ; attendre le
code de la copie pour garder le contrôle, qui serait parti entre-temps avec ses tests.

Modèle de menace : le contrôle arrête un agent honnête qui écrit un nom privé dans un
fichier destiné au public, sous ses variantes d'écriture. Il laisse passer une
reformulation, un nom que personne n'a déclaré, et un fichier inchangé depuis avant l'ajout
du terme : la copie relira tout ce qui part (`docs/fabrication/copie-publique-specification.md`).
Une liste commitée dans un dépôt public publierait elle-même ses termes : le guide le dit,
rien ne l'empêche.

## Conséquences

Deux arbitrages de Théo du 10 octobre ne s'appliquent plus : la relecture avant
publication, et la recherche dans ce que le shell publie. La liste des tests supprimés le
lui redit. Un projet privé qui veut une mémoire à part ne l'a plus : la copie publique du
code est la voie. Se défait en rendant les fichiers d'avant ce commit.
