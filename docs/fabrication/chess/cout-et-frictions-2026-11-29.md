# Le relevé d'après de chess, 29 novembre 2026, et son tri

Le retour de chess sur son relevé d'après, recopié par Théo dans la
session du socle, tel quel. Chess l'a fait sur sa première séance après
la mise à jour du 29 novembre
(`docs/fabrication/chess/mise-a-jour-2026-11-29.md`), selon la section
« Le relevé d'après » du prompt
(`docs/fabrication/chess/prompt-mise-a-jour.md`). Le relevé entier est
dans le journal de chess, que ce dépôt ne lit pas (C-0011) : le retour
fait foi.

```text
Retour de chess sur le relevé d'après du 29 nov. 2026 (J-2026-11-29-E).

Critère 5, le coût fixe : 32 appels du socle sur 66 (48,5 %, contre 36,7 % le 28 nov.), pour 12 appels de moins en nombre.
1. Reprise d'une passation programmée : socle-resume fait appeler get_session, list_events et convertir l'epoch, alors que « socle handoff check » vient d'imprimer les deux remises à zéro en heure ISO UTC. Il fait aussi appeler list_triggers au premier tour d'une session créée par une passation, qui ne peut rien trouver. Je te demande que socle-resume prenne les heures imprimées par la garde et saute list_triggers dans ce cas : 4 appels par reprise.
2. Le skill socle-handoff chargé à la reprise n'a rien appris que la garde n'imprimait (premier commit, chaîne). Je te demande que la garde acceptée imprime la seule étape restante (prune-branches s'il y a une autre branche), et que le skill ne se charge que sur refus ou pour écrire une passation : 1 appel.
3. Quand aucun lot n'est formé, l'état n'en dit rien ; j'ai cherché où vivent les lots et la syntaxe. Je te demande une ligne « prochain lot : aucun, socle new batch » : 1 à 2 appels.
4. Mesurée en part, la valeur de ce critère dépend de la taille du lot : un lot léger (un relevé, pas de code) le fait échouer à coût égal. Je te demande de le juger en nombre d'appels par séance, ou par lot, plutôt qu'en part.

Critère 3, les refus :
5. « socle new journal » a placé J-2026-11-29-E dans memory/journal/2026-11-38.md, qui était à 6 Ko de son budget de 80 000 octets. Une fois l'entrée remplie, « socle verify --fast » a refusé (80 056 octets). Le refus était fondé, mais sa voie a coûté 3 appels (lire, situer, déplacer l'entrée vers le fichier suivant, que la commande ouvrait juste après pour J-2026-11-29-F). Je te demande que « socle new journal » ouvre le fichier suivant quand le courant ne peut plus tenir une entrée ordinaire.

Hors critères :
- « socle consumption » n'imprime ni les lignes de refus ni la table des fenêtres closes quand elles sont vides : leur absence ne distingue pas zéro de « pas regardé ».
- Le classement des appels par nature se refait à la main à chaque relevé, avec le même piège : un texte de commande qui cite « git commit » compté comme un commit. La commande pourrait le rendre.
- memory/canonical.md est à 19 996 octets sur 20 000 : le prochain fait sera refusé.
```

## Le tri

Revu de façon critique (C-0029), chaque constat vérifié contre le code.

**Les cinq critères de JA-0006** (D-0249), sur ce que le retour dit :

| Critère | Verdict | Sur quoi |
| --- | --- | --- |
| 1, le budget | non contredit | aucun constat ; ses valeurs ne sont pas dans le retour |
| 2, le pilotage | non contredit | aucun constat |
| 3, les refus | non tenu, de peu | un refus fondé, dont la voie a coûté trois appels, pour un au plus |
| 4, les garde-fous | non contredit | aucun constat |
| 5, le coût fixe | tenu en nombre, non tenu en part | 44 appels du socle puis 32 ; 36,7 % puis 48,5 % |

Le retour dit la séance mesurée « un lot léger (un relevé, pas de
code) ». Si son lot était le relevé lui-même, la séance n'est pas la
séance ordinaire que demandait le prompt, et elle pèse peu d'un côté
comme de l'autre : moins de commits, donc moins de contrôles et de refus
possibles, et une part du socle gonflée par un dénominateur réduit.

**Les constats.**

1. **Les remises à zéro relues et les réveils listés à la reprise** :
   B-0402, dans JA-0006, avec le constat 2. Vérifié : `socle handoff
   check` imprime l'utilisation et la remise à zéro que porte la
   passation programmée (`cmd_handoff`, `engine/socle/cli.py`). Une heure
   encore à venir vaut sans relecture, ce que `socle-resume` dit déjà
   pour une heure lue plus tôt ; et une session créée par
   `create_session` n'a aucun réveil à elle, ceux de la session d'avant
   étant retirés au rangement. Quatre appels par reprise.
2. **Le skill `socle-handoff` chargé pour rien** : B-0402. La garde
   acceptée imprime le premier commit et la chaîne, pas
   `socle prune-branches`, et le skill se charge sur la demande de
   reprendre. Un appel, et le skill entier dans le contexte. Le même lot
   que B-0400, qui change la même reprise.
3. **L'état muet sans lot** : B-0403 et sa tâche T-0245. Vérifié :
   l'état ne dit un lot qu'en cours (`engine/socle/state.py`).
4. **Le critère 5 mesuré en part** : fondé. Le coût fixe se paie par
   lot et par séance : la part pénalise un lot léger à coût égal, et
   flatte un lot lourd. Le nombre d'appels par lot le mesure mieux, avec
   sa propre limite : un lot sans code fait moins de commits, donc moins
   d'appels autour d'un commit. Changer la mesure d'un critère que Théo
   a retenu revient à Théo : la question lui est posée.
5. **L'entrée du journal qui déborde une fois remplie** : B-0401 et sa
   tâche T-0244. Vérifié : le fichier se choisit pour le squelette plus
   2 000 octets (`engine/socle/cli.py`) ; la marge passe à 8 000.

**Hors critères**, à la réserve sans retarder la pause :

- `socle consumption` muet à zéro : B-0404 et sa tâche T-0246. Vérifié
  dans `engine/socle/consumption.py`.
- Le classement des appels par nature : déjà B-0391, dans JA-0003, qui
  note que le piège revient.
- La mémoire canonique de chess presque pleine : B-0405. L'état ne dit
  un budget proche que pour le chantier actif. Dans chess, le prochain
  fait demandera de resserrer la couche ou un budget plus grand, que
  Théo décide.

**Aucun bloquant majeur** (D-0258) : rien n'empêche chess d'avancer, et
chaque constat a son détour à un à quatre appels. Rien ne se corrige
pendant la pause.

**La convergence.** Le relevé du 28 novembre avait ouvert quatre
besoins dans JA-0006 ; celui-ci en ouvre trois, plus petits, dont deux
ont leur tâche, et deux à la réserve. Le coût fixe, en nombre, baisse
d'un quart.
