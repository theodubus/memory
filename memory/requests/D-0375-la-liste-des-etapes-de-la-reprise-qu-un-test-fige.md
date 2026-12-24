<!-- socle: couche=demandes zone=publique -->
# D-0375 — La liste des étapes de la reprise, qu'un test fige, gagne l'étape qui fait fusionner la branche par défaut

> date : 2026-12-24 · forme : séance

## Question posée

**La reprise : d'accord pour ajouter une étape à la liste qu'elle imprime ?** Après une mise à jour du socle, elle dirait de fusionner d'abord la branche principale, au lieu d'être refusée. Je te conseille oui. Le test à changer est `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres`, dans `tests/test_passation.py` :
- avant : `…, "premier-commit", "prune-apres-fusion", …`
- après : `…, "premier-commit", "fusionner-la-branche-par-defaut", "prune-apres-fusion", …`
