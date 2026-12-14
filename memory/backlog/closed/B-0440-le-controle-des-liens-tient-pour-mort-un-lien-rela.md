<!-- socle: couche=backlog zone=publique -->
# B-0440 — Le contrôle des liens tient pour mort un lien relatif suivi d'un paramètre (?v=…)

> statut : fait · origine : J-2026-12-14-A · priorité : basse · lu : backlog@929a2f7e · ref : ce commit

Le retour 7 de turtle_survival du 14 décembre (J-2026-12-14-A) : une
page a écrit ses images `04-nage.gif?v=de0fc1f5`, pour qu'elles changent
d'adresse avec leur contenu ; `memoire.references` a refusé le commit,
« lien mort », le fichier existant. Le contournement pris (une balise
`<img>`, que le contrôle ne lit pas) laissait le lien sans vérification.

Vérifié : `_verifier_lien` (`engine/socle/checks_memory.py`) retire
l'ancre de la cible (`#…`), pas un paramètre (`?…`), et cherche un
fichier nommé avec lui. Le correctif tient en une ligne : rare, le cas
ne vaut pas plus.

## Satisfait quand

- [x] Un lien relatif vers un fichier qui existe, suivi d'un paramètre, passe le contrôle ; vers un fichier absent, il reste mort
