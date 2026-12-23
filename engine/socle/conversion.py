"""La conversion de toute la mémoire publique d'un projet en mémoire privée :
`socle private convert` (B-0514, ADR-0173).

`convertir` est une fonction pure : les mêmes fichiers rendent le même texte.
La commande s'en sert pour écrire, et les contrôles pour relire la base d'une
branche qui a converti (`base_convertie`) : ce que la conversion aurait perdu
ou changé, l'ajout seul le voit comme dans toute mémoire. Séparée de `move`,
qui bascule une entrée à la fois et en laisse une en public."""

from __future__ import annotations

import dataclasses
import posixpath
import re
import tomllib
from collections import Counter
from pathlib import Path

from socle import config, language as langue, memory as memoire, requests as demandes, utils as outils
from socle.messages import trad
from socle.private import COUCHES_PRIVABLES, acces, compagnon_modifie, couches_privees, dossier, mode

# Ce que la demande validée nomme pour autoriser la commande (D-0359).
COMMANDE = "socle private convert"
# Ce que la commande nomme des fichiers publics à récrire ; les contrôles
# donnent les autres.
RESTE_AFFICHE = 20

# La seule ligne d'une réponse que la conversion récrit.
LIGNE_D_EMPREINTE = re.compile(r"(?m)^[ \t]*empreinte[ \t]*=.*$")
ADRESSE = r"https?://[^\s)>\]`]+"
# Un chemin de la mémoire : seul, ou derrière `fichier:` ; celui d'un autre
# dépôt (`depot:memory/…`) reste.
CHEMIN = (r"(?:(?<![\w/:.-])|(?<=fichier:)|(?<=file:))" + re.escape(memoire.DOSSIER) + r"/[\w./-]*")
JETON = re.compile(rf"(?P<adresse>{ADRESSE})|(?P<chemin>{CHEMIN})"
                   r"|(?<![\w-])(?P<cite>(?:ADR|JA|F|B|T|L|D|J|C)-\d{4}(?:-\d{2}-\d{2}-[A-Z]{1,2})?)@(?P<h>[0-9a-f]{8})(?![\w-])"
                   r"|(?<![\w-])(?P<ident>(?:ADR|JA|F|B|T|L|D|J|C)-\d{4}(?:-\d{2}-\d{2}-[A-Z]{1,2})?)(?![\w-])"
                   r"|(?<![\w/:.-])(?P<nom>(?:ADR|JA|B|T|L|D)-\d{4}-[\w.-]+)")
LIEN = re.compile(r"!?\[(?P<texte>[^\]\n]*)\](?P<avant>\(\s*<?)(?P<cible>[^)\s>]+)(?P<apres>>?(?:\s+\"[^\"]*\")?\s*\))")
# Une empreinte à calculer, et la cible d'un lien déjà convertie.
MARQUE = re.compile(r"\0([^\0]+)\0")
GARDEE = re.compile(r"\x01(\d+)\x01")
# Ce que quelqu'un a dit, cité dans une phrase : jusqu'au guillemet qui le
# ferme, dans la même entrée ; sinon, jusqu'à la fin du paragraphe.
_DIT = r"«(?:[^«»]|«[^«»]*»)*"
GUILLEMETS = re.compile(rf"{_DIT}»|{_DIT}?(?=\n\s*\n|\Z)|“[^”]*”|\"[^\"\n]*(?:\n(?!\s*\n)[^\"\n]*)*\"")


def a_convertir(chemin: str) -> bool:
    """Un fichier de la mémoire publique que la conversion emporte : tous,
    sauf la passation, que chaque clone lit, un `README.md` à la racine de la
    mémoire et les fichiers en `.` (`.gitkeep`)."""
    ch = config.FORMAT_ACTUEL
    return memoire.est_memoire(chemin) and not memoire.est_prive(chemin) \
        and chemin not in (ch.passation, f"{ch.memoire}/README.md") and not chemin.rsplit("/", 1)[-1].startswith(".")


@dataclasses.dataclass
class _Fichier:
    """Un fichier de mémoire, ses lignes par ce que la conversion en fait."""
    f: memoire.FichierMemoire
    lignes: list[str]
    fins: list[str]
    code: set[int]
    # Les lignes de métadonnées, avec le type de leur entrée.
    meta: dict[int, str]
    # Les lignes citées (`>`) : leurs identifiants restent tels quels.
    citees: set[int]
    # Les mots de l'humain, dont rien ne change : le texte d'une consigne,
    # une décision qu'il a donnée de lui-même.
    exactes: set[int]


def _lire(chemin: str, texte: str) -> _Fichier:
    f = memoire.analyser(chemin, texte)
    lignes = texte.splitlines()
    code = {i for i, _, dedans in memoire.lignes_hors_code(texte) if dedans}
    meta: dict[int, str] = {}
    for e in f.entrees:
        i = e.ligne + 1
        while i <= len(lignes) and not lignes[i - 1].strip():
            i += 1
        while i <= len(lignes) and lignes[i - 1].lstrip().startswith(">"):
            meta[i] = e.type
            i += 1
    citees = {i for i, l in enumerate(lignes, 1) if l.lstrip().startswith(">") and i not in meta and i not in code}
    exactes: set[int] = set()
    for e in f.entrees:
        siennes = range(e.ligne + 1, e.ligne + len(e.texte.splitlines()))
        if e.type == "C":
            # Sans ligne citée, rien ne dit où s'arrête la parole de l'humain.
            exactes |= citees.intersection(siennes) or {i for i in siennes if i not in meta}
        elif e.type == "D":
            donnee = False
            for i in siennes:
                titre = memoire.TITRE_RE.match(lignes[i - 1]) if i not in code else None
                if titre and len(titre["niveau"]) <= 2:
                    donnee = langue.section(titre["reste"]) == "decision-donnee"
                elif donnee:
                    exactes.add(i)
    fins = [entiere[len(l):] for entiere, l in zip(texte.splitlines(keepends=True), lignes)]
    return _Fichier(f, lignes, fins, code, meta, citees, exactes)


def _dits(lu: _Fichier) -> dict[int, list[tuple[int, int]]]:
    """Par ligne, ses parties entre guillemets. Un titre et une ligne de
    métadonnées se lisent seuls ; le reste, d'un titre à l'autre."""
    blocs: list[list[tuple[int, str]]] = [[]]
    for i, ligne in enumerate(lu.lignes, 1):
        if i in lu.code or i in lu.citees:
            blocs[-1].append((i, ""))
        elif i in lu.meta or memoire.TITRE_RE.match(ligne):
            blocs += [[(i, ligne)], []]
        else:
            blocs[-1].append((i, ligne))
    res: dict[int, list[tuple[int, int]]] = {}
    for bloc in blocs:
        texte, debut = "\n".join(l for _, l in bloc), 0
        etendues = [m.span() for m in GUILLEMETS.finditer(texte)]
        for i, ligne in bloc:
            fin = debut + len(ligne)
            siennes = [(max(a, debut) - debut, min(b, fin) - debut) for a, b in etendues if a < fin and b > debut]
            if siennes:
                res[i] = siennes
            debut = fin + 1
    return res


def _identifiants_dits(ligne: str, dits: list[tuple[int, int]]) -> list[re.Match]:
    """Les identifiants d'une ligne qu'elle cite entre guillemets. Une
    empreinte ou un chemin n'en est pas : personne ne les dicte."""
    return [m for m in JETON.finditer(ligne) if m["ident"] and any(a <= m.start() < b for a, b in dits)
            and not _dans_un_chemin(m)]


def paroles(chemin: str, texte: str) -> list[str]:
    """Les mots de l'humain que porte un fichier de la mémoire, ce qu'une
    conversion ne change jamais : ses consignes et ses décisions ligne par
    ligne, puis les identifiants des autres lignes citées et des guillemets."""
    lu = _lire(chemin, texte)
    dits = {**_dits(lu), **{i: [(0, len(lu.lignes[i - 1]))] for i in lu.citees}}
    return [lu.lignes[i - 1] for i in sorted(lu.exactes)] + [
        m.group(0) for i in sorted(dits) if i not in lu.exactes for m in _identifiants_dits(lu.lignes[i - 1], dits[i])]


def chemin_converti(chemin: str, idents: set[str]) -> str:
    """Le fichier privé d'un fichier public : la même place dans la zone
    privée, son nom précédé d'un `P` s'il commence par un identifiant."""
    dossier_, _, nom = chemin.rpartition("/")
    m = re.match(r"((?:ADR|JA|F|B|T|L|D|C)-\d{4})(?=[-.])", nom)
    return config.FORMAT_ACTUEL.dans_prive(f"{dossier_}/{'P' if m and m.group(1) in idents else ''}{nom}")


def chemin_d_origine(chemin: str) -> str:
    """Le fichier public dont la conversion ferait ce fichier privé :
    l'inverse de `chemin_converti`."""
    dossier_, _, nom = f"{memoire.DOSSIER}/{memoire.hors_zone_privee(chemin)}".rpartition("/")
    return f"{dossier_}/" + re.sub(r"^P(?=(?:ADR|JA|F|B|T|L|D|C)-\d{4}[-.])", "", nom)


def identifiants(fichiers: dict[str, str]) -> set[str]:
    """Les identifiants que ces fichiers définissent, anciens numéros
    compris : ceux que la conversion renomme."""
    mem = _memoire(fichiers)
    return set(mem.definitions()) | set(mem.anciens())


def _memoire(fichiers: dict[str, str]) -> memoire.Memoire:
    """La mémoire que font ces fichiers, lue comme celle d'un dépôt."""
    mem = memoire.Memoire(racine=Path("."), rev=None)
    mem.fichiers = {c: memoire.analyser(c, t) for c, t in fichiers.items() if memoire.couche_attendue(c) is not None}
    mem.repondues = {memoire.demande_de_reponse(c) for c in fichiers if memoire.est_reponse(c)}
    return mem


def _dans_un_chemin(m: re.Match) -> bool:
    """L'identifiant n'est qu'un morceau du nom d'un autre fichier
    (un correctif `L-0083.patch`), pas d'une suite d'identifiants (`B-0012/B-0013`)."""
    texte, i, j = m.string, m.start(), m.end()
    while i and re.match(r"[\w./-]", texte[i - 1]):
        i -= 1
    while j < len(texte) and re.match(r"[\w./-]", texte[j]):
        j += 1
    mot = texte[i:j].rstrip(".")
    parties = mot.split("/")
    return re.search(r"\d(?:-[A-Z]{1,2})?\.[A-Za-z]\w*$", mot) is not None \
        or len(parties) > 1 and not all(memoire.decouper_id(p) for p in parties)


def convertir(fichiers: dict[str, str], perdues: dict[tuple[str, int], list[str]] | None = None,
              journal: str = "") -> dict[str, str]:
    """Les fichiers de la zone privée que donnent ceux de la mémoire publique,
    `{chemin: texte}` dans les deux sens, les réponses comprises.

    Chaque identifiant que la mémoire définit prend un `P`, son numéro gardé,
    et chaque chemin de la mémoire suit son fichier. Une citation `ID@empreinte`
    de la version présente reçoit l'empreinte du texte converti ; d'une version
    passée, elle la perd. Un bloc de code, les lignes citées (`>`) et ce qui
    est entre guillemets gardent leurs identifiants : ce sont des mots que
    quelqu'un a dits, et un identifiant public y désigne l'entrée privée du
    même numéro.

    `perdues` : par ligne, les références que ce dépôt n'a pas (un commit, un
    fichier, un lien de l'ancien dépôt), qui deviennent du texte ; dans les
    métadonnées d'un fait ou d'une entrée du backlog, où une preuve ou une
    origine reste due, l'entrée de journal `journal` en tient lieu. Le texte d'une consigne et une décision
    donnée par l'humain ne changent en rien."""
    mem = _memoire(fichiers)
    defs, anciens = mem.definitions(), mem.anciens()
    idents = set(defs) | set(anciens)
    neufs = {c: chemin_converti(c, idents) for c in fichiers}
    noms = {c.rpartition("/")[2]: n.rpartition("/")[2] for c, n in neufs.items()}
    dossiers = {c[:i] for c in fichiers for i in range(len(c)) if c[i] == "/"} - {memoire.DOSSIER}
    # Une entrée close a changé de dossier depuis qu'on l'a citée par son chemin.
    backlog = config.FORMAT_ACTUEL.backlog + "/"
    du_backlog = {c.rpartition("/")[2]: n for c, n in neufs.items() if c.startswith(backlog)}
    courantes = {i: memoire.empreintes_entree(d[0]) for i, d in defs.items()}

    def cible(chemin: str) -> str | None:
        """Où est passé ce fichier, ou ce dossier, de la mémoire."""
        nu = chemin.rstrip("/")
        return neufs.get(nu) or (config.FORMAT_ACTUEL.dans_prive(chemin) if nu in dossiers else
                                 du_backlog.get(nu.rpartition("/")[2]) if nu.startswith(backlog) else None)

    def jeton(m: re.Match) -> str:
        if m["adresse"]:
            return m.group(0)
        if m["chemin"] or m["nom"]:
            brut = m.group(0)
            nu = brut.rstrip(".")  # le point qui finit la phrase
            neuf = cible(nu) if m["chemin"] else noms.get(nu)
            return (neuf or nu) + brut[len(nu):]
        ident = m["cite"] or m["ident"]
        if ident not in idents or m["ident"] and _dans_un_chemin(m):
            return m.group(0)
        if m["cite"]:
            actuel = ident if ident in defs else anciens[ident].id
            if m["h"] in courantes[actuel]:
                return f"P{ident}@\0{actuel}\0"
        return "P" + ident

    def lien(m: re.Match, ici: str, la: str) -> str:
        adresse, diese, ancre = m["cible"].partition("#")
        if re.match(r"[a-zA-Z][\w+.-]*:|//", m["cible"]) or not adresse and not ancre:
            return m.group(0)
        if adresse and not adresse.startswith("/"):
            vise = posixpath.normpath(posixpath.join(ici, adresse))
            adresse = posixpath.relpath(cible(vise) or vise, la) + ("/" if adresse.endswith("/") else "")
        tete = re.match(r"(?:adr|ja|f|b|t|l|d|c)-\d{4}(?=-)|j-\d{4}-\d{2}-\d{2}-[a-z]{1,2}(?=-)", ancre)
        ancre = "p" + ancre if tete and tete.group(0).upper() in idents else ancre
        # Rendue par une marque : elle ne se récrit pas une seconde fois.
        gardes.append(adresse + diese + ancre)
        return m.group(0)[:m.start("cible") - m.start()] + f"\x01{len(gardes) - 1}\x01{m['apres']}"

    lus = {c: _lire(c, t) for c, t in fichiers.items() if memoire.couche_attendue(c) is not None}
    gardes: list[str] = []
    for chemin, lu in lus.items():
        ici, la = posixpath.dirname(chemin), posixpath.dirname(neufs[chemin])
        dits = _dits(lu)
        for i, ligne in enumerate(lu.lignes, 1):
            if i in lu.code or i in lu.exactes:
                continue
            for m in reversed(_identifiants_dits(ligne, dits.get(i, []))):
                gardes.append(m.group(0))
                ligne = f"{ligne[:m.start()]}\x01{len(gardes) - 1}\x01{ligne[m.end():]}"
            for objet in (perdues or {}).get((chemin, i), ()):
                due = lu.meta.get(i) in ("F", *memoire.BACKLOG)
                ligne = _en_texte(ligne, objet, journal if due else "")
            if i not in lu.citees:
                ligne = JETON.sub(jeton, LIEN.sub(lambda m: lien(m, ici, la), ligne))
            lu.lignes[i - 1] = GARDEE.sub(lambda m: gardes[int(m.group(1))], ligne)
        for i, ligne in enumerate(lu.lignes):
            if ligne.strip():
                lu.lignes[i] = _entete_privee(ligne)
                break

    empreintes = _empreintes_converties(lus, defs)
    res = {}
    for chemin, texte in fichiers.items():
        if chemin in lus:
            entier = "".join(l + fin for l, fin in zip(lus[chemin].lignes, lus[chemin].fins))
            res[neufs[chemin]] = MARQUE.sub(lambda m: empreintes[m.group(1)], entier)
        elif not memoire.est_reponse(chemin):
            res[neufs[chemin]] = texte
    for chemin, texte in fichiers.items():
        if memoire.est_reponse(chemin):
            demande = memoire.demande_de_reponse(chemin)
            res[neufs[chemin]] = _reponse_convertie(texte, fichiers.get(demande), res.get(neufs.get(demande, "")), chemin)
    return res


def _entete_privee(ligne: str) -> str:
    """L'en-tête d'un fichier de mémoire, sa zone changée, dans sa langue."""
    m = memoire.ENTETE_FICHIER.search(ligne)
    if not m:
        return ligne
    for mots in ((langue.ZONES["publique"][lg], langue.ZONES["privee"][lg]) for lg in langue.ZONES["publique"]):
        ligne = re.sub(rf"(\bzone\s*=\s*){mots[0]}\b", rf"\g<1>{mots[1]}", ligne)
    return ligne


def _en_texte(ligne: str, objet: str, journal: str) -> str:
    """La ligne, sa référence `objet` devenue du texte : ce que
    `memoire.references` ne trouve pas dans ce dépôt, sous la clé qu'il lui
    donne (`commit:…`, `fichier:…`, `cmd:…`, `chemin:…`, ou la cible d'un
    lien)."""
    type_, _, cible = objet.partition(":")
    if type_ == "chemin":
        return ligne.replace(f"`{cible}`", cible)

    def reference(m: re.Match) -> str:
        nue = m["entre"] or memoire.sans_ponctuation_finale(m["nu"])
        if langue.reference(m["type"]) != type_ or nue.strip() != cible:
            return m.group(0)
        suite = "" if m["entre"] else m["nu"][len(nue):]
        texte = f"{m['type']} {nue}"
        return (f"{journal} ({texte})" if journal else texte) + suite

    if type_ in ("commit", "fichier", "cmd"):
        return memoire.REF_RE.sub(reference, ligne)
    return LIEN.sub(lambda m: f"{m['texte']} ({objet})" if m["cible"] == objet else m.group(0), ligne)


def _empreintes_converties(lus: dict[str, _Fichier], defs: dict[str, list[memoire.Entree]]) -> dict[str, str]:
    """L'empreinte de chaque entrée citée, sur son texte converti. Ce qu'une
    entrée cite dans son corps passe avant elle : deux entrées ne peuvent pas
    porter chacune l'empreinte présente de l'autre."""
    def texte(ident: str) -> str:
        e = defs[ident][0]
        return "\n".join(lus[e.fichier].lignes[e.ligne - 1:e.ligne - 1 + len(e.texte.splitlines())])

    def corps(ident: str) -> str:
        e = defs[ident][0]
        meta = lus[e.fichier].meta
        return "\n".join(l for i, l in enumerate(texte(ident).splitlines(), e.ligne) if i not in meta)

    res: dict[str, str] = {}
    pile = [i for lu in lus.values() for l in lu.lignes for i in MARQUE.findall(l)]
    en_cours: set[str] = set()
    while pile:
        ident = pile[-1]
        if ident in res:
            pile.pop()
            continue
        avant = [i for i in MARQUE.findall(corps(ident)) if i not in res]
        if avant and ident in en_cours:
            raise ValueError(trad("`{ident}` et {liste} se citent l'une l'autre avec leur empreinte présente",
                                  ident=ident, liste=", ".join(f"`{i}`" for i in avant)))
        en_cours.add(ident)
        if avant:
            pile += avant
            continue
        resolu = MARQUE.sub(lambda m: res.get(m.group(1), "0" * 8), texte(ident))
        res[ident] = memoire.empreinte_entree(dataclasses.replace(defs[ident][0], texte=resolu))
        pile.pop()
    return res


def _reponse_convertie(texte: str, demande: str | None, convertie: str | None, chemin: str) -> str:
    """La réponse de l'humain, sa seule ligne d'empreinte récrite. Refuse une
    réponse qui ne porte déjà plus sur sa demande : la récrire la dirait
    juste."""
    def lire(t: str) -> dict:
        try:
            return tomllib.loads(t)
        except tomllib.TOMLDecodeError:
            return {}

    avant = lire(texte)
    if demande is None or convertie is None or avant.get("empreinte") != "sha256:" + outils.sha256(demande):
        raise ValueError(trad("{chemin} ne porte pas sur le texte présent de sa demande : la conversion dirait juste "
                              "une réponse qui ne l'est plus. Remettre la demande telle que l'humain l'a lue, ou lui "
                              "dire ce qui a changé", chemin=chemin))
    neuve = "sha256:" + outils.sha256(convertie)
    lignes = texte.splitlines(keepends=True)
    for i, ligne in enumerate(lignes):
        if LIGNE_D_EMPREINTE.match(ligne):
            lignes[i] = ligne.replace(avant["empreinte"], neuve)
    res = "".join(lignes)
    if lire(res) != {**avant, "empreinte": neuve}:
        raise ValueError(trad("{chemin} : sa réponse, sa citation, sa date ou son auteur sortiraient changés de la "
                              "conversion", chemin=chemin))
    return res


# --------------------------------------------------------------------------
# La base d'une branche qui a converti
# --------------------------------------------------------------------------


def base_convertie(projet: config.Projet, tete: str | None, mem: memoire.Memoire, rev: str,
                   base: memoire.Memoire) -> dict[str, str]:
    """La mémoire publique de la base `rev`, telle que la conversion la rend,
    quand la tête l'a convertie : ce que sa zone privée doit encore porter.
    Vide si elle ne l'a pas fait. `mem` et `base`, leurs mémoires entières.

    L'entrée de journal de la conversion, que la base n'a pas, cite la demande
    validée qui l'autorise. Elle nomme la commande, et la base ne l'avait pas
    déjà en privé : une conversion l'épuise. Sans elle, rien n'est converti,
    et l'ajout seul refuse chaque entrée disparue."""
    connus = base.definitions()
    cites = {c: e.id for e in mem.entrees("J") if e.prive and e.id not in connus
             for t, c in e.refs("conversion") if t == "id"}
    demande = next((d for d in (demandes.validations(projet.racine, tete) if cites else ())
                    if d.id in cites and d.id not in connus and COMMANDE in d.texte), None)
    if demande is None:
        return {}
    chemins = [c for c in outils.fichiers_a(projet.racine, rev) if a_convertir(c)]
    textes = outils.lire_plusieurs(projet.racine, rev, chemins)
    return convertir({c: t for c, t in textes.items() if t is not None}, _perdues(projet, rev), cites[demande.id])


def _sans_empreinte(texte: str) -> str:
    """Un texte converti sans ce que la conversion calcule sur la mémoire
    présente : l'empreinte d'une entrée citée, et le dossier d'une entrée du
    backlog, que sa clôture range parmi les closes."""
    texte = memoire.CITATION_RE.sub(lambda m: m["id"], texte)
    return texte.replace(f"backlog/{memoire.DOSSIER_CLOS}/", "backlog/")


def meme_reponse(chemin: str, avant: dict[str, str], apres: dict[str, str | None]) -> bool:
    """La réponse `chemin` d'une mémoire convertie est-elle la même des deux
    côtés, et sa demande aussi ? Hors de ce que la conversion recalcule : la
    branche a pu changer ou clore, avant elle, une entrée que la demande cite. Que la réponse porte bien sur sa demande, `demandes.reponses` le
    juge."""
    def mots(textes: dict[str, str | None]) -> tuple[str, str] | None:
        reponse, demande = textes.get(chemin), textes.get(memoire.demande_de_reponse(chemin))
        return None if reponse is None or demande is None else (
            LIGNE_D_EMPREINTE.sub("", reponse), _sans_empreinte(demande))

    return mots(avant) is not None and mots(avant) == mots(apres)


def sans_empreintes(defs: dict[str, list[memoire.Entree]]) -> dict[str, list[memoire.Entree]]:
    """Les mêmes entrées, sans ce que la conversion recalcule sur les
    versions présentes, que la branche a pu changer ou clore avant elle."""
    sans = _sans_empreinte
    return {i: [dataclasses.replace(e, titre=sans(e.titre), texte=sans(e.texte), corps=sans(e.corps),
                                    meta={k: sans(v) for k, v in e.meta.items()}) for e in d] for i, d in defs.items()}


# --------------------------------------------------------------------------
# La commande
# --------------------------------------------------------------------------


def _refus(projet: config.Projet, mem: memoire.Memoire, chemins: list[str]) -> str | None:
    """Ce qui manque pour convertir, dit avec sa sortie ; `None` : rien."""
    racine, ch = projet.racine, projet.chemins
    if mode(projet) is None:
        return trad("aucune mémoire privée dans la politique (`[private] mode`) : rien où convertir")
    a = acces(projet)
    if not a.disponible:
        return trad("mémoire privée indisponible : {raison}", raison=a.raison)
    publiques = sorted(set(COUCHES_PRIVABLES) - couches_privees(projet))
    if publiques:
        return trad("la politique garde en public {couches} : la mémoire convertie est toute privée, et la suivante "
                    "doit l'être aussi, le public ne citant jamais le privé. L'humain les nomme toutes dans `[private] "
                    "layers` : {toutes}", couches=", ".join(publiques),
                    toutes=", ".join(f'"{c}"' for c in COUCHES_PRIVABLES))
    if compagnon_modifie(racine):
        return trad("le dépôt privé a des changements sans commit : les commiter d'abord, que la conversion soit un "
                    "commit à elle seule")
    if ch.passation in outils.fichiers_courants(racine):
        return trad("une passation attend ({chemin}), et elle cite la mémoire publique : la reprendre d'abord",
                    chemin=ch.passation)
    if not mem.definitions():
        return trad("la mémoire publique n'a aucune entrée : rien à convertir")
    doubles = sorted(i for i, d in mem.definitions().items() if len(d) > 1)
    if doubles:
        return trad("défini(s) plusieurs fois : {liste} ; `python3 .socle/socle renumber` d'abord",
                    liste=", ".join(doubles[:5]))
    prives = [c for c in outils.fichiers_courants(racine) + memoire.fichiers_compagnon(racine) if memoire.est_prive(c)]
    siens = {i.removeprefix("P") for c in prives if memoire.couche_attendue(c) is not None
             for i in (e.id for e in memoire.analyser(c, outils.lire_a(racine, None, c) or "").entrees)}
    idents = set(mem.definitions()) | set(mem.anciens())
    pris = sorted({f"P{i}" for i in siens & idents}
                  | {c for c in prives if c in {chemin_converti(x, idents) for x in chemins}})
    if pris:
        return trad("la zone privée a déjà {liste} : la conversion garde chaque numéro et chaque fichier à sa place, et "
                    "se fait avant d'y écrire. Retirer d'abord ce qui y a été écrit, puis le récrire après elle ; la "
                    "demande de la conversion se pose en public (`--public`)", liste=", ".join(pris[:5]))
    return None


def _perdues(projet: config.Projet, tete: str | None) -> dict[tuple[str, int], list[str]]:
    """Par ligne de la mémoire publique, à la révision `tete` ou dans l'arbre de
    travail, les références que ce dépôt n'a pas : un dépôt neuf, qui reprend
    une mémoire sans l'historique où elle est née, n'a ni ses commits ni ses
    anciens fichiers. Un lien qui ne vaut que par l'ancien nom du fichier qui
    le porte est perdu aussi : le fichier privé n'a pas ce passé."""
    from socle import checks_memory, context as contexte
    from socle.report import Rapport

    ctx, r = contexte.Contexte(projet, etage="agent", tete=tete), Rapport()
    ctx._cache["anciens-noms"] = {c: set() for c in ctx.memoire.fichiers}
    checks_memory.references(ctx, r)
    res: dict[tuple[str, int], list[str]] = {}
    for k in r.erreurs("memoire.references"):
        if k.chemin and k.objet and a_convertir(k.chemin) and not memoire.ID_RE.fullmatch(k.objet):
            res.setdefault((k.chemin, k.ligne or 0), []).append(k.objet)
    return res


def convertir_le_projet(projet: config.Projet, jour: str) -> list[str]:
    """Convertit la mémoire du projet, sur l'arbre de travail ; rend ce qu'il
    faut en dire. `ValueError` : rien n'est écrit."""
    from socle import identifiers

    racine, ch, lg = projet.racine, projet.chemins, langue.du_projet(projet)
    chemins = [c for c in outils.fichiers_courants(racine) if a_convertir(c)]
    mem = memoire.Memoire.charger(racine)
    mem.fichiers = {c: f for c, f in mem.fichiers.items() if not memoire.est_prive(c)}
    refus = _refus(projet, mem, chemins)
    if refus:
        raise ValueError(refus)
    demande = next((d for d in demandes.validations(racine, None)
                    if not memoire.est_prive(d.chemin) and COMMANDE in d.texte), None)
    if demande is None:
        raise ValueError(trad("aucune demande validée ne nomme `{commande}` : l'agent convertit une seule fois, sous "
                              "l'accord de l'humain. La poser en public (`python3 .socle/socle new request \"…\" "
                              "--public`, ou `socle decision … --public` sur ce qu'il vient de dire), et y écrire la "
                              "commande",
                              commande=COMMANDE))

    binaires, fichiers = {}, {}
    for c in chemins:
        octets = (racine / c).read_bytes()
        try:
            fichiers[c] = octets.decode("utf-8")
        except UnicodeDecodeError:
            binaires[c] = octets
    ident = "P" + memoire.prochain_libre("J", set(mem.definitions()) | identifiers.pris_ailleurs(racine, "J"), date=jour)
    perdues = _perdues(projet, None)
    convertis = convertir(fichiers, perdues, ident)
    _verifier(fichiers, convertis)

    for c, texte in convertis.items():
        (racine / c).parent.mkdir(parents=True, exist_ok=True)
        (racine / c).write_bytes(texte.encode("utf-8"))
    for c, octets in binaires.items():
        cible = racine / chemin_converti(c, set())
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_bytes(octets)
    entrees, reponses = len(mem.definitions()), sum(map(memoire.est_reponse, fichiers))
    _noter(projet, ident, jour, demande, entrees, reponses, bool(perdues), lg)
    for c in chemins:
        (racine / c).unlink()
        for vide in (racine / c).parents:
            if vide == racine / ch.memoire or any(vide.iterdir()):
                break
            vide.rmdir()
    # Ce qui dit à un lecteur du dépôt public où est la mémoire ; rien n'y est
    # à remplir (ADR-0175).
    for c in (ch.canonique, ch.actif):
        if c in fichiers:
            titre = next((l for l in fichiers[c].splitlines() if l.startswith("# ")), f"# {memoire.couche_attendue(c)}")
            outils.ecrire(racine / c, f"{langue.entete_fichier(memoire.couche_attendue(c), 'publique', lg)}\n{titre}\n\n"
                                      f"{langue.mot(langue.TEXTES, 'texte-convertie', lg)}\n")

    res = [trad("{n} entrée(s) et {m} réponse(s) de l'humain dans {dossier}/, sous {ident} : chaque identifiant y prend un P, "
                "sauf dans une ligne citée (`>`), un bloc de code ou des guillemets", n=entrees, m=reponses, dossier=dossier(racine), ident=ident)]
    if perdues:
        res.append(trad("{n} référence(s) que ce dépôt n'a pas (commit, fichier ou lien de l'ancien) devenues du texte",
                        n=sum(map(len, perdues.values()))))
    res += _reste(projet, set(mem.definitions()) | set(mem.anciens()))
    if outils.a_des_commits(racine) and any(a_convertir(c) for c in outils.fichiers_a(racine, "HEAD")):
        res.append(trad("l'historique public garde l'ancien texte : seule une réécriture de l'historique, publiée en "
                        "écrasant la branche, l'efface ; c'est à l'humain de la faire : le lui dire"))
    res.append(trad("Ensuite : commiter dans le dépôt privé, `python3 .socle/socle private lock`, puis commiter ici, et "
                    "`python3 .socle/socle verify --fast`") if mode(projet) == "compagnon" else
               trad("Ensuite : commiter, puis `python3 .socle/socle verify --fast`"))
    return res


def _verifier(avant: dict[str, str], apres: dict[str, str]) -> None:
    """Relit la mémoire convertie avant de l'écrire : les mêmes entrées, un P
    devant, au même statut ; chaque réponse, juste, porte ce que l'humain a
    dit ; et ses mots sont les mêmes. `ValueError` sinon."""
    def etat(fichiers: dict[str, str]) -> Counter:
        return Counter((e.id.removeprefix("P"), e.statut, e.parent and e.parent.removeprefix("P"))
                       for e in _memoire(fichiers).entrees())

    idents = identifiants(avant)
    fautes = [i for i, _, _ in (etat(avant) - etat(apres)) + (etat(apres) - etat(avant))]
    fautes += [c for c, t in avant.items() if memoire.couche_attendue(c) is not None
               and paroles(c, t) != paroles(chemin_converti(c, idents), apres[chemin_converti(c, idents)])]
    for c, t in apres.items():
        if memoire.couche_attendue(c) == "demandes":
            fautes += [f"{c} ({f})" for f in demandes.verifier_reponse(demandes.charger(Path("."), None, c, t, apres))]
    if fautes:
        raise ValueError(trad("la mémoire convertie ne redit pas la mémoire publique : {liste} ; c'est un défaut du "
                              "socle, à signaler", liste=", ".join(sorted(set(fautes))[:5])))


def _noter(projet: config.Projet, ident: str, jour: str, demande: demandes.Demande, entrees: int, reponses: int,
           perdues: bool, lg: str) -> None:
    """L'entrée de journal de la conversion, dans la zone privée. Elle cite la
    demande, et dit comment lire ce que la conversion a laissé."""
    racine, ch = projet.racine, projet.chemins
    convertie = memoire.Memoire.charger(racine).entree(f"P{demande.id}")
    corps = langue.mot(langue.TEXTES, "journal-conversion", lg).format(entrees=entrees, reponses=reponses)
    if perdues:
        corps += "\n\n" + langue.mot(langue.TEXTES, "journal-conversion-perdues", lg)
    bloc = (f"\n## {ident} — {langue.mot(langue.TEXTES, 'titre-conversion', lg)}\n\n"
            f"{langue.meta(lg, conversion=f'{convertie.id}@{memoire.empreinte_entree(convertie)}')}\n\n{corps}\n")
    chemin = memoire.fichier_journal(racine / ch.dans_prive(ch.journal), jour[:7],
                                     projet.budget_octets(f"{ch.journal}/{jour[:7]}.md"), len(bloc.encode("utf-8")))
    if not chemin.is_file():
        outils.ecrire(chemin, f"{langue.entete_fichier('journal', 'privee', lg)}\n"
                              f"# {langue.mot(langue.TEXTES, 'titre-journal', lg)} — {jour[:7]}\n")
    chemin.write_text(chemin.read_text(encoding="utf-8").rstrip("\n") + "\n" + bloc, encoding="utf-8")


def _reste(projet: config.Projet, idents: set[str]) -> list[str]:
    """Les fichiers publics qui citent encore une entrée devenue privée, à
    récrire sans elle : le public ne renvoie pas au privé."""
    racine, res = projet.racine, []
    moteur = projet.dossier_moteur.rstrip("/") + "/"
    for c in projet.hors_tiers(outils.fichiers_courants(racine)):
        if memoire.est_memoire(c) or c.startswith((moteur, config.DOSSIER + "/")) or not outils.est_texte(racine / c):
            continue
        texte = (racine / c).read_text(encoding="utf-8", errors="replace")
        lignes = [(i, m.group(0)) for i, l in enumerate(texte.splitlines(), 1) for m in memoire.ID_RE.finditer(l)
                  if m.group(0) in idents]
        if lignes:
            res.append(f"  {c}:{lignes[0][0]} — {', '.join(dict.fromkeys(i for _, i in lignes))}"[:200])
    total = len(res)
    if total > RESTE_AFFICHE:
        res[RESTE_AFFICHE:] = [trad("  … et {n} autre(s)", n=total - RESTE_AFFICHE)]
    return [trad("{n} fichier(s) public(s) citent une entrée devenue privée : y dire la chose en clair, sans son "
                 "identifiant ; les contrôles refusent ceux de la documentation :", n=total), *res] if res else []
