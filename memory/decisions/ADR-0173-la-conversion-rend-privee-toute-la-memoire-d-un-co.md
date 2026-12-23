<!-- socle: couche=decisions zone=publique -->
# ADR-0173 — La conversion rend privée toute la mémoire d'un coup, un P devant chaque numéro ; les contrôles relisent la base telle qu'elle la rend

> statut : remplacée · date : 2026-12-23 · source : B-0514@28bb467c, D-0359@e33b3844, ADR-0169@b8261fa5, B-0515@ad0104f0 · lu : decisions@33b82922 · remplacée-par : ADR-0178

## Contexte

`socle private move` bascule une entrée à la fois, sous un numéro neuf, et refuse les
demandes et les consignes (B-0514@28bb467c). Un projet qui devient public doit rendre
privée toute la mémoire qu'il a. Théo laisse l'agent lancer la commande, une seule fois,
sous une demande validée qui la nomme (D-0359@e33b3844).

## Décision

1. **`socle private convert`** met toute la mémoire publique dans la zone privée, à la
   même place, un P devant chaque identifiant, son numéro gardé. Les titres, les
   citations, les noms de fichier, les chemins et les liens suivent. Il ne reste en
   public que `canonical.md` et `active.md`, vides (B-0515@ad0104f0).
2. **Les mots de quelqu'un ne changent pas** : une ligne citée (`>`) et un bloc de code
   gardent leurs identifiants, le texte d'une consigne et une décision donnée par
   l'humain gardent tout. Dans la zone privée, un identifiant public sans entrée désigne
   donc l'entrée privée du même numéro, et `socle show` la donne.
3. **Une réponse de l'humain** ne change que de ligne d'empreinte. Celle qui ne porte
   déjà plus sur sa demande arrête tout : la récrire la dirait juste.
4. **Ce que le dépôt n'a pas** (un commit, un fichier, un lien de l'ancien) devient du
   texte. Là où une preuve ou une origine reste due, l'entrée de journal de la
   conversion en tient lieu.
5. **Tout ou rien** : la conversion se calcule, se relit, puis s'écrit. Elle refuse une
   zone privée qui a déjà un de ses numéros, une passation qui attend, et une politique
   qui garde une couche en public, le public ne citant jamais le privé.
6. **Les contrôles relisent la base telle que la conversion la rend.** Une entrée de
   journal privée cite la demande validée ; sans elle, chaque entrée disparue du public
   est refusée. Avec elle, l'ajout seul compare la zone privée à la base convertie par
   la même fonction : un mot perdu ou changé se voit, après coup aussi. Une validation
   d'avant n'est pas neuve pour autant.
7. **Deux règles de la zone privée** en découlent : le P d'un identifiant ne compte pas
   dans un budget, un fichier gelé ne pouvant pas maigrir ; et le lieu d'une couche se
   cite en public même quand toutes ses entrées sont privées.

Écarté : laisser en public une entrée basculée pour chacune que la documentation cite.
Un lecteur du dépôt public n'en tirerait rien ; la commande nomme les fichiers à récrire.

Modèle de menace : elle arrête une conversion qui perdrait ou changerait un mot de
l'humain sans le dire, et un agent qui convertirait sans son accord. Elle laisse passer
ce que l'historique public contient déjà.

## Conséquences

Un fichier public qui citait une entrée est à récrire à la main. L'historique public,
s'il y en a un, garde l'ancien texte : la commande le dit. Se défait par git, avant de
pousser ; ensuite, rien ne ramène une mémoire privée en public.
