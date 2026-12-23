"""Le mode compagnon mis en place : par l'agent, `socle private setup`, tout
sauf la clé d'accès de la CI (D-0360) ; par l'humain, `socle private install`,
la clé comprise. Séparé de `private`, qui lit et contrôle la zone privée."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

from socle import config, language as langue, utils as outils
from socle.messages import trad
from socle.private import (adresse_ssh, commit_compagnon, depot_compagnon, dossier, ecrire_verrou, fichier_verrou,
                           lire_verrou, mode, refus_du_verrou, tout_prive)
from socle.templates import gabarit

# Le nom des deux fichiers de la clé, que l'humain crée où il veut.
CLE_DE_L_HUMAIN = "socle-ci"


def _premiers_fichiers(projet: config.Projet, zone: Path) -> dict[str, str]:
    """Ce que le premier commit du dépôt privé y pose : un `README.md` s'il est
    vide ; dans un projet tout privé qui n'a pas de mémoire à convertir, la
    mémoire canonique et le chantier actif, qui n'ont plus de place en public."""
    res, ch, lg = {}, projet.chemins, langue.du_projet(projet)
    if not outils.a_des_commits(zone):
        res["README.md"] = trad("# Mémoire privée de {projet}\n\nLe socle y range la mémoire privée du projet, au même "
                                "format que la mémoire publique. Ce dépôt reste privé.\n", projet=projet.racine.name)
    for couche, lieu in (("canonique", ch.canonique), ("actif", ch.actif)):
        nom = lieu.rsplit("/", 1)[-1]
        if tout_prive(projet) and not (projet.racine / lieu).is_file() and not (zone / nom).is_file():
            corps = gabarit(f"memory/{nom}", lg).split("\n", 1)[1]
            res[nom] = f"{langue.entete_fichier(couche, 'privee', lg)}\n{corps}"
    return res


def mettre_en_place(projet: config.Projet, adresse: str, env: dict[str, str] | None = None) -> tuple[int, list[str]]:
    """Le dépôt privé cloné, son premier commit posé et poussé, le verrou
    écrit. `env` : ce que git reçoit en plus. Relancée, elle ne refait rien de
    ce qui est fait, et refuse un dépôt privé d'avant le verrou."""
    env = {**os.environ, **(env or {})}
    racine = projet.racine
    if mode(projet) != "compagnon":
        return 1, [trad("refus : la politique ne choisit pas le mode compagnon — relancer l'installation avec "
                        "`--private compagnon`, qui l'écrit")]
    rel = dossier(racine)
    zone = racine / rel
    res = []
    if depot_compagnon(racine) is None:
        if zone.exists() and any(zone.iterdir()):
            return 1, [trad("refus : {rel}/ existe et n'est pas un clone : le déplacer, puis relancer", rel=rel)]
        r = subprocess.run(["git", "clone", "-q", "--", adresse, str(zone)], cwd=racine, env=env, capture_output=True,
                           text=True)
        if r.returncode != 0:
            return 1, [trad("refus : clone impossible ({erreur})",
                            erreur=r.stderr.strip()[-300:] or trad("git clone a échoué"))]
        res.append(trad("dépôt privé cloné dans {rel}/", rel=rel))
    else:
        res.append(trad("dépôt privé déjà cloné dans {rel}/", rel=rel))
    refus = refus_du_verrou(racine) if lire_verrou(racine) and commit_compagnon(racine) else None
    if refus:
        return 1, [refus]
    if outils.ajouter_lignes(racine / ".gitignore", [f"{rel}/"], trad("# Le clone du dépôt privé (mémoire "
                                                                      "privée)")):
        res.append(trad("{rel}/ ignoré par le dépôt public (.gitignore)", rel=rel))
    poses = _premiers_fichiers(projet, zone)
    if poses:
        for nom, texte in poses.items():
            outils.ecrire(zone / nom, texte)
        for args in (["add", "--", *poses], ["commit", "-q", "-m", trad("Mémoire privée : premier commit")]):
            r = subprocess.run(["git", *args], cwd=zone, env=env, capture_output=True, text=True)
            if r.returncode != 0:
                return 1, res + [trad("refus : premier commit du dépôt privé impossible ({erreur})",
                                      erreur=r.stderr.strip()[-300:])]
        res.append(trad("premier commit du dépôt privé"))
    sha = commit_compagnon(racine)
    # La CI clone le dépôt privé au commit du verrou : il doit y être poussé.
    r = subprocess.run(["git", "push", "-q", "-u", "origin", "HEAD"], cwd=zone, env=env, capture_output=True, text=True)
    if r.returncode != 0:
        res.append(trad("!! dépôt privé non poussé ({erreur}) : le pousser, sans quoi la CI ne trouvera pas le "
                        "commit du verrou", erreur=r.stderr.strip()[-200:]))
    else:
        res.append(trad("dépôt privé poussé"))
    ecrire_verrou(racine, sha)
    res.append(trad("verrou : {sha} ({verrou})", sha=sha[:10], verrou=fichier_verrou(racine)))
    return 0, res


def installer_sans_la_cle(projet: config.Projet, adresse: str) -> tuple[int, list[str]]:
    """`socle private setup`, que l'agent lance : tout sauf la clé d'accès de
    la CI, dont il ne donne que les gestes, à faire par l'humain sur son
    ordinateur (D-0360). Git n'y demande rien à personne."""
    from socle import conversion, links as liens

    if depot_compagnon(projet.racine) is None and lire_verrou(projet.racine):
        return 1, [trad("refus : ce projet a déjà son dépôt privé, que désigne {verrou} ; le retrouver : `python3 "
                        ".socle/socle private recover`", verrou=fichier_verrou(projet.racine))]
    code, res = mettre_en_place(projet, adresse, {"GIT_TERMINAL_PROMPT": "0", "GIT_SSH_COMMAND": os.environ.get(
        "GIT_SSH_COMMAND", "ssh -o BatchMode=yes")})
    if code:
        return code, res
    cle = Path(CLE_DE_L_HUMAIN)
    res += ["", trad("À l'humain, la clé d'accès de la CI, que l'agent ne voit jamais. Sur son ordinateur, dans un "
                     "dossier vide :"),
            f'     ssh-keygen -t ed25519 -N "" -C "socle CI {projet.racine.name}" -f {cle}']
    res += gestes_github(adresse, liens.url_depot(projet), cle)
    res += [trad("  Puis effacer les deux fichiers : rm {cle} {cle}.pub", cle=cle)]
    res += ["", *_adresse_des_sessions(adresse)]
    res += ["", trad("À l'agent, ensuite :")]
    if any(conversion.a_convertir(c) for c in outils.fichiers_courants(projet.racine)) and tout_prive(projet):
        res.append(trad("  - rendre privée la mémoire qui existe : `python3 .socle/socle private convert`, sous la demande "
                        "validée qui nomme la commande"))
    res.append(trad("  - commiter {verrou} et .gitignore, puis pousser", verrou=fichier_verrou(projet.racine)))
    return 0, res


def _adresse_des_sessions(adresse: str) -> list[str]:
    return [trad("Pour qu'un clone neuf la retrouve à son démarrage :"),
            f"     SOCLE_PRIVE_DEPOT = {adresse}",
            trad("  dans les variables d'environnement de l'ordinateur ; ou `[private] repo` de la politique, qui rend "
                 "son nom public"),
            trad("  Pas en session cloud : à plusieurs dépôts attachés, elle ne charge plus les hooks du projet")]


def installer_compagnon(projet: config.Projet, adresse: str) -> tuple[int, list[str]]:
    """`socle private install`, le mode compagnon mis en place d'un geste :
    le dépôt privé (`mettre_en_place`), puis une clé de déploiement créée, et
    ce qui reste à faire sur GitHub, avec les liens. Réservé à l'humain : il
    crée une clé."""
    import shutil

    from socle import links as liens

    racine = projet.racine
    code, res = mettre_en_place(projet, adresse)
    if code:
        return code, res
    cle = config.chemin_trace(racine).parent / "prive-deploiement"
    if not cle.is_file():
        cle.parent.mkdir(parents=True, exist_ok=True)
        if shutil.which("ssh-keygen"):
            r = subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", f"socle CI {racine.name}",
                                "-f", str(cle)], capture_output=True, text=True)
            if r.returncode != 0:
                res.append(trad("!! clé de déploiement non créée ({erreur})", erreur=r.stderr.strip()[-200:]))
        else:
            res.append(trad('!! ssh-keygen absent : créer la clé à la main, `ssh-keygen -t ed25519 -N "" -f '
                            "{cle}`", cle=cle))
    if cle.is_file():
        res.append(trad("clé de déploiement : {cle} (hors du dépôt, jamais commitée)", cle=cle))

    res += [""] + gestes_github(adresse, liens.url_depot(projet), cle)
    res += ["", *_adresse_des_sessions(adresse)]
    res += ["", trad("Ensuite :"),
            trad("  - effacer la clé privée une fois le secret posé : rm {cle}", cle=cle),
            trad('  - commiter puis pousser : git add {verrou} .gitignore && git commit -m "Mémoire '
                 'privée : le dépôt compagnon" && git push', verrou=fichier_verrou(racine))]
    return 0, res


def gestes_github(adresse: str, web_public: str | None, cle: Path) -> list[str]:
    """Les deux gestes qui restent à l'humain sur GitHub, avec les liens des
    pages où les faire quand les dépôts y sont, et les commandes `gh`."""
    from socle import links as liens

    ssh = adresse_ssh(adresse)
    web_prive = liens.depuis_distant(adresse)
    github = (web_prive or "").startswith("https://github.com/")
    res = [trad("Sur GitHub, deux gestes :"),
           trad("  1. la clé publique en clé de déploiement du dépôt privé, en lecture seule")
           + (f" : {web_prive}/settings/keys/new" if github else ""),
           trad("     (le contenu de {cle}.pub)", cle=cle),
           trad("  2. deux secrets du dépôt public") + (f" : {web_public}/settings/secrets/actions/new"
                                                        if web_public and github else ""),
           f"     SOCLE_PRIVE_DEPOT = {ssh}",
           trad("     SOCLE_PRIVE_CLE   = le contenu de {cle}", cle=cle)]
    if github:
        # Le dépôt se nomme dans chacune : la clé se crée hors de tout clone.
        depot = web_prive.removeprefix("https://github.com/")
        public = web_public.removeprefix("https://github.com/") if web_public else trad("<le dépôt public>")
        res += [trad("  Ou, avec gh :"),
                f"     gh repo deploy-key add {cle}.pub --repo {depot} --title \"socle CI\"",
                f"     gh secret set SOCLE_PRIVE_DEPOT --repo {public} --body \"{ssh}\"",
                f"     gh secret set SOCLE_PRIVE_CLE --repo {public} < {cle}"]
    return res
