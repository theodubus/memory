"""B-0547 (T-0422) : la documentation en quatre textes, la page d'accueil, le
guide, le fonctionnement et la référence, les trois derniers en français et
en anglais. Un renvoi vers l'un d'eux nomme un titre qui y est, les deux
langues disent la même chose au même endroit, la page d'accueil et le guide
restent courts, et `socle help` dit où sont les deux autres."""

import contextlib
import io
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

from socle import checks_memory as controles_memoire, checks_tests as controles_tests, cli, messages

PAQUET = Path(__file__).resolve().parent.parent / "engine/socle"
ACCUEIL = PAQUET.parent / "README.md"
TEXTES = ("HELP", "HOW-IT-WORKS", "REFERENCE")
LANGUES = {"fr": ".md", "en": ".en.md"}

# Comment un texte du produit renvoie à l'un des trois : « (le guide, « La
# fusion par l'agent ») », “(the guide, “Merging by the agent”)”.
RENVOIS = {
    "fr": (r"\b(le guide|la référence|le fonctionnement), « ([^»]+?) »",
           {"le guide": "HELP", "la référence": "REFERENCE", "le fonctionnement": "HOW-IT-WORKS"}),
    "en": (r"\b(the guide|the reference|how it works), “([^”]+?)”",
           {"the guide": "HELP", "the reference": "REFERENCE", "how it works": "HOW-IT-WORKS"}),
}

# Les mots de la page d'accueil et du guide, tables et liens compris : ce
# qu'ils font aujourd'hui, et une marge. Le guide avait pris neuf fois sa
# taille, une règle à la fois ; le détail va dans la référence.
PLAFONDS = {"README.md": 1850, "HELP.md": 3250, "HELP.en.md": 3250}


def lire(nom: str, langue: str) -> str:
    return (PAQUET / (nom + LANGUES[langue])).read_text(encoding="utf-8")


def plat(texte: str) -> str:
    """Le texte sur une ligne, sans les `#` d'un commentaire de TOML ou de
    YAML, où un renvoi peut passer à la ligne."""
    return " ".join(re.sub(r"(?:^|(?<=\s))#(?=\s|$)", " ", texte).split())


def titres(texte: str) -> set[str]:
    """Les titres d'un texte, sans leur numéro, et ses paragraphes titrés
    (`**Livrer.** Par défaut…`)."""
    sans_code = re.sub(r"(?ms)^```.*?^```", "", texte)
    res = {re.sub(r"^\d+\. ", "", t.strip()) for t in re.findall(r"(?m)^#{1,6} (.+)$", sans_code)}
    return res | {" ".join(t.split()) for t in re.findall(r"(?ms)^\*\*([^*]+?)\.\*\*", sans_code)}


def renvois(texte: str, langue: str) -> list[tuple[str, str]]:
    """(document, titre) de chaque renvoi du texte dans cette langue."""
    motif, documents = RENVOIS[langue]
    return [(documents[qui.lower()], titre) for qui, titre in re.findall(motif, plat(texte), re.I)]


def sources() -> dict[str, str]:
    """Ce qui renvoie aux textes : les gabarits, les chaînes des modules du
    moteur, la spécification des adaptateurs, et les textes eux-mêmes."""
    res = {}
    for p in sorted(PAQUET.rglob("*")):
        rel = p.relative_to(PAQUET).as_posix()
        if p.suffix == ".py":
            res[rel] = "\n".join(controles_tests.chaines_du_moteur(p.read_text(encoding="utf-8")))
        elif p.is_file() and "__pycache__" not in rel and not rel.startswith("CHANGES"):
            res[rel] = p.read_text(encoding="utf-8")
    return res


def morts(textes: dict[str, str]) -> list[str]:
    """Les renvois à un titre que le document nommé n'a pas."""
    connus = {(nom, lg): titres(lire(nom, lg)) for nom in TEXTES for lg in LANGUES}
    return [f"{ou} : {nom} ({lg}), « {titre} »" for ou, texte in textes.items() for lg in LANGUES
            for nom, titre in renvois(texte, lg) if titre not in connus[nom, lg]]


class TestLesRenvois(unittest.TestCase):
    def test_chaque_titre_cite_existe_dans_le_document_nomme(self):
        self.assertEqual(morts(sources()), [])

    def test_un_titre_absent_est_vu_dans_chaque_langue(self):
        """Les défauts injectés : un titre qui n'existe pas, un titre d'un
        autre document, et un renvoi coupé par une fin de ligne commentée."""
        faux = {"a": "Voir (le guide, « La fusion par\n# l'agent »).", "b": "Voir (le guide, « Remplacer l'adaptateur »).",
                "c": "See (the guide, “Merging by the agent”).", "d": "See (the reference, “An invented\n# title”)."}
        self.assertEqual(morts(faux), ["b : HELP (fr), « Remplacer l'adaptateur »",
                                       "d : REFERENCE (en), « An invented title »"])

    def test_les_gabarits_et_le_moteur_renvoient_bien_aux_textes(self):
        """Le motif lit de vrais renvois : sans eux, le premier test ne
        prouverait rien."""
        vus = {ou for ou, texte in sources().items() for lg in LANGUES if renvois(texte, lg)}
        for ou in ("templates/AGENTS.md", "templates/AGENTS.en.md", "templates/policy.toml", "templates/policy.en.toml",
                   "templates/skills/socle-batch/SKILL.md", "templates/skills/socle-batch/SKILL.en.md",
                   "public_copy.py", "installer.py", "messages_en.py"):
            self.assertIn(ou, vus)

    def test_chaque_lien_mene_a_un_fichier_et_a_un_titre(self):
        pages = [ACCUEIL, PAQUET / "adapters/README.md"] + [PAQUET / (n + s) for n in TEXTES for s in LANGUES.values()]
        vus = 0
        for page in pages:
            texte = page.read_text(encoding="utf-8")
            for cible in re.findall(r"\]\(([^)\s]+)\)", texte):
                if re.match(r"[a-z]+:", cible):
                    continue
                chemin, _, ancre = unquote(cible).partition("#")
                fichier = (page.parent / chemin).resolve() if chemin else page
                with self.subTest(page=page.name, lien=cible):
                    self.assertTrue(fichier.is_file())
                    if ancre:
                        vus += 1
                        self.assertIn(ancre, controles_memoire.ancres(fichier.read_text(encoding="utf-8")))
        self.assertGreater(vus, 60)

    def test_un_texte_anglais_renvoie_aux_textes_anglais(self):
        for nom in TEXTES:
            liens = re.findall(r"\]\(((?:HELP|HOW-IT-WORKS|REFERENCE|CHANGES)[^)#]*)", lire(nom, "en"))
            self.assertTrue(liens, nom)
            self.assertEqual([x for x in liens if not x.endswith(".en.md")], [], nom)


class TestLesDeuxLangues(unittest.TestCase):
    """Le français est le modèle : l'anglais en a les titres, les paragraphes,
    les lignes de table, les listes et les blocs de code, dans le même ordre.
    Ce qui change dans un paragraphe ne se voit pas là : la relecture seule."""

    @staticmethod
    def ossature(texte: str) -> list[str]:
        res, code = [], False
        lignes = texte.splitlines()
        for avant, ligne in zip(["", *lignes], lignes):
            if ligne.startswith("```"):
                code = not code
                res.append(ligne if code else "```")
            elif code:
                continue
            elif m := re.match(r"(#+) (\d+\.)?", ligne):
                res.append(m[0].strip())
            elif ligne.startswith("|"):
                res.append(f"ligne de {ligne.count(' | ') + 1} colonnes")
            elif m := re.match(r"(?:- |\d+\. )", ligne):
                res.append(m[0].strip())
            elif not avant and ligne.strip():
                res.append("paragraphe titré" if ligne.startswith("**") else "paragraphe")
        return res

    def test_l_anglais_a_l_ossature_du_francais(self):
        for nom in TEXTES:
            with self.subTest(nom):
                fr, en = self.ossature(lire(nom, "fr")), self.ossature(lire(nom, "en"))
                self.assertGreater(len(fr), 30)
                self.assertEqual(en, fr)

    def test_les_memes_commandes_reglages_et_controles(self):
        """Ce qui s'écrit pareil dans les deux langues : les contrôles, les
        clés des réglages, les options."""
        for nom in TEXTES:
            fr, en = (set(re.findall(r"`((?:[a-z]+\.[a-z-]+)|--[a-z-]+|\[[a-z_.]+\][ a-z_]*)`", plat(lire(nom, lg))))
                      for lg in LANGUES)
            with self.subTest(nom):
                self.assertEqual(en - {"--language"}, fr - {"--language"})


class TestLaTaille(unittest.TestCase):
    def test_la_page_d_accueil_et_le_guide_restent_courts(self):
        for nom, plafond in PLAFONDS.items():
            page = ACCUEIL if nom == "README.md" else PAQUET / nom
            mots = len(page.read_text(encoding="utf-8").split())
            with self.subTest(nom):
                self.assertLessEqual(mots, plafond, f"{nom} : {mots} mots ; un détail va dans la référence")
                self.assertGreater(mots, plafond * 0.85, f"{nom} : {mots} mots ; le plafond se resserre")


class TestLAide(unittest.TestCase):
    def test_l_aide_donne_le_guide_et_dit_ou_sont_les_deux_autres(self):
        for lg, suffixe in LANGUES.items():
            sortie = io.StringIO()
            with messages.dans(lg), contextlib.redirect_stdout(sortie):
                self.assertEqual(cli.cmd_aide(None), 0)
            texte = sortie.getvalue()
            with self.subTest(lg):
                self.assertTrue(texte.startswith(lire("HELP", lg).rstrip()))
                fin = texte[len(lire("HELP", lg).rstrip()):]
                for nom in ("HOW-IT-WORKS", "REFERENCE"):
                    chemins = re.findall(rf"\S*{nom}\S*", fin)
                    self.assertEqual(len(chemins), 1, fin)
                    self.assertTrue(chemins[0].endswith("engine/socle/" + nom + suffixe), chemins)
                    self.assertTrue(Path(chemins[0]).is_file(), chemins)


if __name__ == "__main__":
    unittest.main()
