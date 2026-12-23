"""Les identifiants que deux branches prennent ensemble.

`socle new` calcule un identifiant sur l'arbre de sa branche, qui ne voit
pas les autres : deux branches parties du même commit prennent le même.
Trois gestes : voir les identifiants que les branches distantes
ont déjà pris, refuser avant la fusion un identifiant que la branche par
défaut a pris aussi depuis que la branche s'en est séparée, et le
renuméroter.
"""

from __future__ import annotations

import difflib
import re
from pathlib import Path

from socle import config, links as liens, memory as memoire, private as prive, utils as outils
from socle.messages import trad


def pris_ailleurs(racine: Path, type_: str) -> set[str]:
    """Les identifiants de ce type que définissent les branches distantes
    que le dépôt connaît, celles du dépôt privé de la mémoire comprises (mode
    compagnon), lus par `git grep` sur leurs titres, sans charger leur
    mémoire, et ceux que créent les correctifs suivis du dépôt."""
    motif = rf"^#{{1,6}} P?{re.escape(type_)}-[0-9A-Z-]+ "
    res = set()
    for depot, dossier in ((racine, memoire.DOSSIER), (prive.depot_compagnon(racine), ".")):
        for ref in outils.git(depot, "for-each-ref", "--format=%(refname)", "refs/remotes",
                              check=False).split() if depot is not None else ():
            if ref.endswith("/HEAD"):
                continue
            sortie = outils.git(depot, "grep", "-h", "-o", "-E", motif, ref, "--", dossier, check=False)
            res |= {l.split()[1] for l in sortie.splitlines() if len(l.split()) > 1}
    return res | pris_par_les_correctifs(racine, type_)


CIBLE_DU_CORRECTIF = re.compile(r"^\+\+\+ b/(\S+)")


def pris_par_les_correctifs(racine: Path, type_: str) -> set[str]:
    """Les identifiants de ce type que créent les correctifs suivis du dépôt
    (`*.patch`, `*.diff`) : les titres d'entrée qu'ils ajoutent à un fichier
    de la mémoire. Une passation range en correctifs les commits pas encore
    relus ; une entrée écrite avant leur application prendrait leurs
    numéros (B-0280)."""
    titre = re.compile(rf"^\+#{{1,6}}\s+(P?{re.escape(type_)}-[0-9A-Z-]+)\s")
    res = set()
    for chemin in outils.filtrer(outils.fichiers_suivis(racine) or [], ["**/*.patch", "**/*.diff"]):
        try:
            texte = (racine / chemin).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        cible = ""
        for ligne in texte.splitlines():
            m = CIBLE_DU_CORRECTIF.match(ligne)
            if m:
                cible = m.group(1)
            elif cible.startswith(memoire.DOSSIER + "/") and (t := titre.match(ligne)):
                res.add(t.group(1))
    return res


def _nouveaux(avant: memoire.Memoire | None, apres: memoire.Memoire) -> dict[str, memoire.Entree]:
    """Les entrées définies dans `apres` et pas dans `avant`."""
    connus = set(avant.definitions()) if avant is not None else set()
    return {i: d[0] for i, d in apres.definitions().items() if i not in connus}


def collisions(racine: Path, tete: str | None, ici: memoire.Memoire, bases: list[str],
               lire=None) -> list[tuple[str, memoire.Entree, memoire.Entree]]:
    """[(identifiant, entrée de la branche, entrée de la base)] : ce que la
    branche définit et qu'une base définit aussi, pour une autre entrée,
    depuis leur point de divergence. Une base dont la branche descend n'a
    rien ajouté de son côté : rien à comparer. `lire` : la mémoire d'une
    révision, la publique par défaut."""
    lire = lire or (lambda rev: memoire.Memoire.charger(racine, rev))
    res, vus = [], set()
    for base in bases:
        if not base or not outils.rev_existe(racine, base):
            continue
        sha = outils.resoudre(racine, base)
        point = outils.git(racine, "merge-base", tete or "HEAD", sha, check=False).strip()
        if not point or point == sha or sha in vus:
            continue
        vus.add(sha)
        avant = lire(point)
        la_bas = _nouveaux(avant, lire(sha))
        for ident, e in sorted(_nouveaux(avant, ici).items()):
            autre = la_bas.get(ident)
            if autre is not None and autre.texte != e.texte and ident not in {c[0] for c in res}:
                res.append((ident, e, autre))
    return res


def collisions_du_projet(projet: config.Projet, tete: str | None, ici: memoire.Memoire,
                         bases: list[str]) -> tuple[list[tuple[str, memoire.Entree, memoire.Entree]], bool]:
    """Les `collisions` de toute la mémoire, privée comprise, et si celle-ci a
    pu se comparer. Il faut la lire à la tête, à la base et à leur point de
    divergence : qu'elle manque à l'un, et chaque entrée privée y paraîtrait
    nouvelle ; seule la publique se compare alors."""
    if prive.mode(projet) is None:
        return collisions(projet.racine, tete, ici, bases), True
    lues: dict[str, bool] = {}

    def lire(rev: str) -> memoire.Memoire:
        mem, lues[rev] = prive.memoire_entiere(projet, rev)
        return mem

    entiere = lire(tete) if tete else ici
    res = collisions(projet.racine, tete, entiere, bases, lire)
    if all(lues.values()):
        return res, True
    return [x for x in res if not x[1].prive], False


def bases_a_comparer(racine: Path, base: str | None) -> list[str]:
    """La base de la vérification, et la tête de la branche par défaut : à la
    fin du tour et au commit, la base est le point de divergence lui-même,
    qui ne voit rien de ce que la branche par défaut a reçu depuis."""
    return [b for b in (base, outils.branche_par_defaut(racine)) if b]


def _a_renumeroter(projet: config.Projet, ident: str, definitions: list[memoire.Entree],
                   base: str | None) -> tuple[memoire.Entree, str | None]:
    """L'entrée que la branche ajoute, et la version où l'autre existait
    déjà sans elle. Seule, l'entrée est à la branche si la base ne la
    définit pas. Deux entrées du même identifiant, nées d'un rebase ou d'un
    cherry-pick (B-0176) : celle qu'ajoute la branche depuis la base, ou
    depuis son dernier commit poussé, l'autre y étant déjà. La base
    d'abord : une branche poussée qui a fusionné la branche par défaut a
    deux commits poussés parmi ses ancêtres, et le sien porte l'entrée de
    la branche, pas celle que la fusion a apportée."""
    def a(rev: str) -> dict[str, list[memoire.Entree]]:
        mem, lue = prive.memoire_entiere(projet, rev)
        if not lue and definitions[0].prive:
            raise ValueError(trad("la mémoire privée du commit {rev} ne se lit pas ici : rien ne dit laquelle des deux "
                                  "entrées `{ident}` la branche ajoute", rev=rev[:10], ident=ident))
        return mem.definitions()

    racine = projet.racine
    if len(definitions) == 1:
        if base and ident in a(base):
            raise ValueError(trad("`{ident}` existait avant la branche : ce n'est pas à elle de le renuméroter",
                                  ident=ident))
        return definitions[0], base
    pousse = liens.commit_pousse(racine)
    versions = [v for v in dict.fromkeys((base, pousse)) if v]
    for version in versions:
        deja = {d.texte for d in a(version).get(ident, [])}
        nouvelles = [d for d in definitions if d.texte not in deja]
        if deja and len(nouvelles) == 1:
            return nouvelles[0], version
    raise ValueError(trad("`{ident}` est défini {n} fois, et aucune version poussée ne dit laquelle la branche "
                          "ajoute : renuméroter à la main", ident=ident, n=len(definitions)))


def _remplacer_dans_l_ajoute(avant: str | None, apres: str, remplacer) -> str:
    """`apres`, où `remplacer` ne s'applique qu'aux lignes absentes de
    `avant` : celles que la branche a ajoutées ou changées. Une ligne
    qu'elle garde, l'entrée de l'autre et ses mentions, reste telle quelle."""
    if avant is None:
        return remplacer(apres)
    lignes_avant = avant.splitlines(keepends=True)
    lignes = apres.splitlines(keepends=True)
    res = []
    for tag, _, _, j1, j2 in difflib.SequenceMatcher(None, lignes_avant, lignes, autojunk=False).get_opcodes():
        bloc = "".join(lignes[j1:j2])
        res.append(bloc if tag == "equal" else remplacer(bloc))
    return "".join(res)


def renumeroter(projet: config.Projet, ident: str) -> list[str]:
    """Donne à une entrée de la branche le prochain identifiant libre — dans
    la branche, la branche par défaut et les branches distantes —, le reporte
    dans les lignes que la branche a ajoutées à chaque fichier changé,
    renomme le fichier qui porte l'entrée seule, et récrit les citations de
    son empreinte. Une entrée privée, dans la zone privée de même, chaque
    fichier comparé à ce qu'il était au verrou de la base. Rend ce qui a été
    fait."""
    racine = projet.racine
    mem = memoire.Memoire.charger(racine)
    definitions = mem.definitions().get(ident, [])
    if not definitions:
        raise ValueError(trad("`{ident}` ne désigne aucune entrée de la mémoire", ident=ident))
    base = outils.base_de_travail(racine)
    e, depuis = _a_renumeroter(projet, ident, definitions, base)
    if e.type == "D" and e.fichier in mem.repondues:
        raise ValueError(trad("`{ident}` a reçu sa réponse : une demande répondue est gelée", ident=ident))
    pris = set(mem.definitions()) | set(mem.anciens()) | pris_ailleurs(racine, e.type)
    defaut = outils.branche_par_defaut(racine)
    if defaut:
        pris |= set(prive.memoire_entiere(projet, outils.resoudre(racine, defaut))[0].definitions())
    nouvel = memoire.prochain_libre(e.type, pris, prive=e.prive, date=e.id.lstrip("P")[2:12] if e.type == "J" else None)

    res = []
    fichier = e.fichier
    if memoire.dossier_propre(fichier):
        dossier, nom = fichier.rsplit("/", 1)
        neuf = f"{dossier}/{nouvel}{nom[len(ident):]}"
        if outils.git_reussit(racine, "ls-files", "--error-unmatch", fichier):
            outils.git(racine, "mv", fichier, neuf)
        else:
            (racine / fichier).rename(racine / neuf)
        res.append(f"{fichier} → {neuf}")
        fichier = neuf
    # La citation de l'empreinte attend la nouvelle empreinte, que l'entrée
    # n'a qu'une fois renumérotée.
    marque = "\0RENUMEROTE\0"
    seul = re.compile(rf"(?<![\w-]){re.escape(ident)}(?![\w-])")
    cite = re.compile(rf"(?<![\w-]){re.escape(ident)}@[0-9a-f]{{8}}(?![\w-])")
    touches = []
    # Le dépôt public ne voit pas changer le dépôt privé : ses fichiers se
    # comparent un à un.
    zone = prive.zone_a(projet, depuis) or {} if depuis and e.prive else {}
    for chemin in sorted(set(outils.fichiers_changes(racine, depuis)) | {fichier}
                         | set(memoire.fichiers_compagnon(racine) if e.prive else ())):
        p = racine / chemin
        if not p.is_file() or not outils.est_texte(p):
            continue
        avant = p.read_text(encoding="utf-8")
        ancien = zone.get(chemin) if memoire.est_prive(chemin) else outils.lire_a(racine, depuis, chemin) if depuis else None
        apres = _remplacer_dans_l_ajoute(ancien, avant, lambda s: seul.sub(nouvel, cite.sub(marque, s)))
        if apres != avant:
            p.write_text(apres, encoding="utf-8")
            touches.append(chemin)
    renumerote = memoire.Memoire.charger(racine).entree(nouvel)
    empreinte = memoire.empreinte_entree(renumerote) if renumerote else ""
    for chemin in touches:
        p = racine / chemin
        p.write_text(p.read_text(encoding="utf-8").replace(marque, f"{nouvel}@{empreinte}"), encoding="utf-8")
    res.insert(0, f"{ident} → {nouvel}")
    res.append(trad("reporté dans {n} fichier(s) : {liste}", n=len(touches), liste=', '.join(touches)))
    return res
