<!-- socle: couche=decisions zone=publique -->
# ADR-0174 — Convertie, une validation garde sa date ; des guillemets gardent leurs identifiants ; `gh` publie d'où qu'il parte

> statut : remplacée · date : 2026-12-23 · source : J-2026-12-23-I@899f6f0b, D-0189@95adb0f5, ADR-0172@595a633a, ADR-0173@2117918e, ADR-0098@3081a5ed · lu : decisions@a3f13e3b · remplacée-par : ADR-0178

## Contexte

La revue de L-0115@cd4d20fa a trouvé quatre cas où ADR-0172@595a633a et ADR-0173@2117918e laissaient
passer ce qu'elles disaient arrêter, ou refusaient ce qu'elles permettaient
(J-2026-12-23-I@899f6f0b). Celle-ci les précise ; le reste tient.

## Décision

1. **Une validation convertie date de sa demande publique.** Ce qu'elle nomme se compare
   au dépôt d'avant cette demande (D-0189@95adb0f5), et non d'avant la conversion : une clé
   changée entre les deux ne passe plus pour intacte. Sans l'historique public de la
   demande, dans un dépôt neuf, la validation ne couvre plus rien : l'humain redonne la
   sienne.
2. **Ce qui est entre guillemets garde ses identifiants**, comme une ligne citée : au
   journal, une parole courte de l'humain s'écrit ainsi. Un chemin et une empreinte
   suivent quand même, personne ne les dictant. La commande dit donc ce qu'elle garde, et
   non que rien n'a changé.
3. **Une réponse convertie se compare hors de son empreinte**, sa demande avec elle : la
   branche a pu changer ou clore, avant de convertir, une entrée que la demande cite.
4. **`gh` publie d'où qu'il parte.** Depuis le clone privé, seul un `git` échappe à la
   recherche de fuites. La preuve qu'exige ADR-0098@3081a5ed : une régression de ce lot,
   reproduite.

Écarté : reconnaître la parole de l'humain à autre chose que des guillemets. Rien d'autre
ne la distingue du texte de l'agent, et un identifiant gardé à tort se lit encore : il
désigne l'entrée privée du même numéro.

## Conséquences

Une commande qui commite en privé et publie par `gh` à la fois se cherche en entier :
l'agent la coupe en deux si le message du commit cite une entrée privée. Se défait point
par point : `private.parent_de_l_ajout`, `conversion.GUILLEMETS`,
`conversion.meme_reponse`, `hooks.GH_PUBLIE`.
