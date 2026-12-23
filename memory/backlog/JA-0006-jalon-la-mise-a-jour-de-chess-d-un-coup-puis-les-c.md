<!-- socle: couche=backlog zone=publique -->
# JA-0006 — Jalon — la mise à jour de chess d'un coup, puis les corrections du socle qu'elle montre

> statut : ouvert · origine : J-2026-11-21-B · ref : D-0198, D-0204, D-0206 · après : JA-0005, B-0353, B-0351, B-0161, B-0355, B-0356, B-0323, B-0357, B-0358, B-0359, B-0360, B-0361, B-0362, B-0363, B-0364, B-0366, B-0367, B-0371, B-0372, B-0373, B-0374, B-0375, B-0376, B-0377, B-0370, B-0365, B-0354, B-0368, B-0383, B-0384, B-0385, B-0386, B-0387, B-0388, B-0389, B-0390, B-0392, B-0393, B-0394, B-0395, B-0396, B-0397, B-0398, B-0399, B-0400, B-0401, B-0402, B-0403, B-0406, B-0407, B-0408, B-0409, B-0410, B-0411, B-0412, B-0413, B-0414, B-0415, B-0416, B-0417, B-0418, B-0419, B-0420, B-0421, B-0422, B-0423, B-0424, B-0425, B-0426, B-0427, B-0428, B-0429, B-0430, B-0431, B-0432, B-0433, B-0434, B-0435, B-0436, B-0437, B-0438, B-0439, B-0440, B-0441, B-0442, B-0443, B-0444, B-0445, B-0446, B-0447, B-0449, B-0450, B-0451, B-0452, B-0453, B-0454, B-0455, B-0456, B-0457, B-0458, B-0459, B-0460, B-0461, B-0462, B-0463, B-0464, B-0465, B-0466, B-0467, B-0468, B-0469, B-0470, B-0471, B-0472, B-0473, B-0474, B-0476, B-0477, B-0479, B-0480, B-0405, B-0481, B-0482, B-0483, B-0484, B-0485, B-0486, B-0487, B-0489, B-0488, B-0490, B-0491, B-0492, B-0493, B-0495, B-0496, B-0497, B-0499, B-0500, B-0501, B-0502, B-0503, B-0504, B-0506, B-0507, B-0508, B-0509, B-0510, B-0511, B-0512, B-0513, B-0514, B-0515, B-0516, B-0517, B-0518, B-0519, B-0520, B-0521 · lu : backlog@18f4b4cb

Le jalon d'après JA-0005, sur la décision de Théo du 21 novembre
(D-0151, J-2026-11-21-B) : chess mis à jour d'un coup, une fois le
produit corrigé et stabilisé (B-0323), puis les corrections du socle que
cette mise à jour montre, qui le rejoignent ; ensuite seulement les
fonctions nouvelles (JA-0003, JA-0004). Y passe de JA-0005 le balayage de
mutation de chess (B-0172, lot L-0022) : sa mesure et le retrait du
balayage propre à chess se font à cette mise à jour.

Le 21 novembre, B-0192 le rejoint, sur la réponse de Théo au tri
T-0120 (D-0153, J-2026-11-21-O) : la classe d'un test dans la clé de son
constat toléré se juge à la mise à jour de chess, seul projet qui
pourrait en montrer le besoin ; sans ce besoin, B-0192 se clôt sans
suite, et T-0032 s'abandonne avec lui.

Le 24 novembre, sur D-0168, le tri du backlog ouvert par le but : B-0172 (le balayage de chess marche) et B-0192 (aucun projet n'en a eu besoin) s'abandonnent ; il garde B-0323.

Le 25 novembre, sur D-0198, B-0351 et B-0161 passent avant la mise à jour
de chess : le jalon les prend, avec B-0353.

Le 26 novembre, sur D-0206, B-0356 le rejoint, avant la mise à jour de
chess : la branche qu'une session cloud repousse après la fusion.

Le 26 novembre, chess est mis à jour (B-0323) ; ses gênes le rejoignent
en cinq besoins, B-0357 à B-0361 (J-2026-11-26-AA).

Le même jour, le retour d'usage de chess et celui de Théo sur la
feuille de route le rejoignent : B-0362 à B-0364 (J-2026-11-26-AB).
B-0365, la réserve que rien ne trie, s'y joint sur la question de Théo
(J-2026-11-26-AD).

Le même jour, sur D-0216, B-0367 le rejoint : le troisième retour de
chess, trié après les besoins des deux premiers, B-0364 et B-0365
(J-2026-11-26-AJ).

Le 28 novembre, le relevé d'après de chess (B-0383) y verse quatre
besoins, B-0387 à B-0390, frictions de son usage ordinaire, revues de
façon critique (J-2026-11-28-D). Le soir, Théo rouvre la feuille de
route et la limite (D-0246), fait mener les corrections maintenant
(D-0247) et ne met le socle en pause que dans un état satisfaisant
(C-0031) : B-0392 et B-0393 le rejoignent (J-2026-11-28-E).

L'état satisfaisant, tel que l'agent le comprend, proposé à Théo le
28 novembre : sur une séance ordinaire d'un projet, ce que le socle fait
payer reste à la mesure de ce qu'il apporte. Un relevé d'une séance
ordinaire de chess le montre quand :

1. le budget : aucune session ne part sans de quoi finir son lot, aucune
   n'est coupée au milieu d'un lot, et le coût d'un lot se lit au
   journal ;
2. le pilotage : la suite et « Pour toi » arrivent tels que le socle les
   calcule, lisibles sur un téléphone, sans être réclamés ;
3. les refus : aucun refus à tort ne revient d'une séance à l'autre, et
   un refus fondé dit sa voie, qui coûte un appel au plus ;
4. les garde-fous : aucun trou connu par où un commit d'agent passe sans
   ses contrôles ;
5. le coût fixe : la part des appels que le socle fait faire (contrôles,
   rangement, skills, réveils) ne grossit pas d'une version à l'autre ;
   37 % sur la séance du 28 novembre (36 appels et 8 réveils sur 120).

Théo retient ces cinq critères (D-0249) et le seuil du cinquième s'il ne
grossit pas (D-0248) ; les appels peu utiles se repèrent (B-0394,
J-2026-11-28-F).

Le 29 novembre, chess est mis à jour sur le moteur de la pull
request #128, toutes les notes jusqu'à `2026-11-29-f` ; sa gêne de la
passation reprise sur la branche d'une autre session le rejoint en
B-0400, ses quatre autres étant des fautes du prompt, corrigées
(J-2026-11-29-AD).

Le même jour, le relevé d'après de chess, sur la version à jour, ne
contredit pas les critères 1, 2 et 4 ; il manque le 3 d'un refus dont la voie a coûté
trois appels, et le 5 en part, tenu en nombre (44 appels du socle, puis
32). Ses constats le rejoignent en B-0401 à B-0403 ; la mesure du
critère 5 est posée à Théo (J-2026-11-29-AF).

Le 6 décembre, Théo retient la mesure du critère 5 en nombre d'appels
du socle par lot, sur des lots comparables, plutôt qu'en part de la
séance (D-0271, J-2026-12-06-E) : le coût fixe ne grossit pas d'une
version à l'autre quand ce nombre ne grossit pas.

Le 8 décembre, chess et turtle_survival sont mis à jour jusqu'à
`2026-12-07-p` ; Théo garde le jalon ouvert tant que le socle n'est pas
stable (D-0287). Leurs onze constats neufs, triés, le rejoignent en
quatre besoins, B-0433 à B-0436, trois étant écartés ; B-0394 se clôt
sur le relevé du 29 novembre (J-2026-12-08-E).

Le 14 décembre, Théo remplace les cinq critères par sa parole (D-0290,
J-2026-12-14-P) : le jalon se ferme quand il déclare le socle stable,
ayant assez travaillé sur des projets sans gêne majeure à l'usage ;
l'agent lui pose la question après chaque tour de retours des pilotes
(C-0035). Les critères ne voyaient pas ses gênes principales, le
compactage et le nom des sessions ; le coût fixe reste mesuré hors du
jalon.

Le 19 décembre, les constats 20 à 25 de chess, triés, le rejoignent en
quatre besoins, B-0467 à B-0470, dont trois gênes de Théo ; deux sont
déjà corrigés après la version de chess (J-2026-12-19-J).

Le 21 décembre, sur la revue de cap 22, Théo y fait entrer B-0405,
sorti de la réserve : l'état prévient qu'une couche bornée de la mémoire
approche de son budget, avant le refus (D-0338, J-2026-12-21-U).

Le même jour, chess est mis à jour par le skill `socle-update` seul
(D-0337) ; sa première revue de cap satisfait B-0466, et ses retours,
triés, le rejoignent en B-0481 à B-0485 (J-2026-12-21-X).

Le même jour, Théo y fait entrer la fenêtre de compactage de la génération
5.6 (B-0487), puis, sur la revue de cap 23, les consignes coupées au
démarrage (B-0489, D-0342) et la passation que la revue de cap due ne
programme pas (B-0488, D-0343). Un retour bloquant de chess le rejoint le
même soir : B-0490.

Le 22 décembre, chess et turtle_survival sont mis à jour et leurs comptes
rendus rapportés (B-0486) ; deux gênes le rejoignent, B-0491 et B-0492
(J-2026-12-22-A).

Le même jour, JustCook est à jour et son compte rendu trié : B-0495 à
B-0497 le rejoignent (J-2026-12-22-P).

## Fait quand

- [ ] chess est mis à jour, et les corrections du socle que sa mise à jour a montrées sont closes
- [ ] Théo déclare le socle stable : il a assez travaillé sur des projets et n'a plus de gêne majeure à l'usage (D-0290)
