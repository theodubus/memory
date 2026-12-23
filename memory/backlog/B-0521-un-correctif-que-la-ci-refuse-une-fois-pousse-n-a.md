<!-- socle: couche=backlog zone=publique -->
# B-0521 — Un correctif que la CI refuse, une fois poussé, n'a plus aucune issue permise : la pull request reste bloquée

> statut : ouvert · origine : J-2026-12-23-AP · lu : backlog@55b05945

Retour de JustCook, gardé tel quel dans `docs/fabrication/justcook/retour-2026-12-23.md`, vérifié dans le
code : présent en 0.3.2.

`tests.regression` rejoue le test de chaque correctif sur le commit d'avant, et ne tourne qu'en CI, une fois
le commit poussé. Refusé là, un correctif n'a plus d'issue : un commit de plus ne change rien, le contrôle
rejugeant chaque correctif de la plage ; le refaire demande un push forcé, que le hook refuse ; et une demande
validée ne l'admet que si son test passe déjà sur le parent, ou s'il ne touche aucun fichier qu'un adaptateur
juge. Restent sans issue un test qui ne se charge pas sur le parent, le cas de JustCook, un correctif sans
test, et un test qui échoue sur le correctif lui-même.

## Satisfait quand

- [ ] Un correctif que la CI refuserait est refusé avant de partir, quand le commit se refait encore
- [ ] Une fois poussé, une demande validée qui le nomme l'admet, quelle que soit la faute
- [ ] Le refus dit laquelle des deux issues vaut
- [ ] Un projet mis à jour a vu un correctif refusé avant son envoi, et l'a refait
