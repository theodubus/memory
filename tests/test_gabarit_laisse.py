"""T-0350 (B-0475, ADR-0163) : une entrée nouvelle de la mémoire laissée
telle que `socle new` l'écrit est refusée. Deux entrées du journal étaient
parties ainsi, le texte refusé par le hook ou écrit dans un autre fichier :
la parole de l'humain qu'elles devaient garder s'y est perdue."""

import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import checks_memory as controles_memoire, cli, config, context as contexte, language as langue, \
    memory as memoire, requests as demandes
from socle.report import Rapport

# Le type d'entrée et la commande qui le crée.
CREER = {"F": ["fact", "Un fait"], "B": ["need", "Un besoin"], "T": ["task", "Une tâche", "--need", "B-0001"],
         "L": ["batch", "Un lot"], "JA": ["milestone", "Un jalon"], "J": ["journal", "Un événement"],
         "C": ["directive", "Une consigne"], "ADR": ["adr", "Une décision"]}


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class Depots(unittest.TestCase):
    """Un dépôt par test, et les entrées que `socle new` y crée."""

    def depot(self, lg: str) -> Path:
        """Un dépôt dont la mémoire est en `lg`, un besoin rempli dans sa
        base."""
        racine = Path(self.enterContext(tempfile.TemporaryDirectory(prefix="socle-gabarit-")))
        for chemin, texte in {
                ".socle/policy.toml": f'[memory]\nlanguage = "{lg}"\n',
                "memory/backlog/B-0001-un.md": langue.entete_fichier("backlog", "publique", lg)
                + "\n# B-0001 — Un\n\n> statut : ouvert · origine : fichier:app.py\n\nPour l'essai.\n",
                "app.py": "print('ok')\n"}.items():
            (racine / chemin).parent.mkdir(parents=True, exist_ok=True)
            (racine / chemin).write_text(texte, encoding="utf-8")
        git(racine, "init", "-q", "-b", "main")
        self.commiter(racine)
        return racine

    def commiter(self, racine: Path):
        git(racine, "add", "-A")
        git(racine, "commit", "-qm", "essai")

    def creer(self, racine: Path, type_: str) -> str:
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(["--root", str(racine), "new", *CREER[type_]]), 0, type_)
        return next(l for l in sortie.getvalue().splitlines() if "\t" in l).split("\t")[0]

    def refus(self, racine: Path) -> list[str]:
        ctx = contexte.Contexte(config.Projet.charger(racine), etage="git", base="HEAD", tete=None)
        r = Rapport()
        controles_memoire.gabarit(ctx, r)
        return [c.message for c in r.erreurs("memoire.gabarit")]


class TestGabaritLaisse(Depots):

    def test_chaque_type_laisse_tel_quel_est_refuse_dans_les_deux_langues(self):
        self.assertEqual(set(CREER), set(langue.SQUELETTES["fr"]))
        for lg in ("fr", "en"):
            racine = self.depot(lg)
            self.assertEqual(self.refus(racine), [])
            crees = {self.creer(racine, type_) for type_ in CREER}
            journal = next((racine / "memory/journal").glob("*.md")).read_text(encoding="utf-8")
            self.assertIn(langue.SQUELETTES[lg]["J"], journal)
            refus = self.refus(racine)
            self.assertEqual({m.split("`")[1] for m in refus}, crees, refus)
            self.assertEqual(len(refus), len(CREER))

    def test_une_entree_remplie_a_moitie_est_refusee_et_dit_ce_qui_reste(self):
        racine = self.depot("fr")
        ident = self.creer(racine, "T")
        fichier = next((racine / "memory/backlog").glob(f"{ident}-*.md"))
        texte = fichier.read_text(encoding="utf-8")
        for trou, rempli, reste in (("<le livrable, en principe un commit>", "Le module.", "- [ ] <ce qu'un test vérifie>"),
                                    ("<ce qu'un test vérifie>", "le module répond", "<J-… ou commit:… où la tâche est apparue>")):
            texte = texte.replace(trou, rempli)
            fichier.write_text(texte, encoding="utf-8")
            refus = self.refus(racine)
            self.assertEqual(len(refus), 1, refus)
            self.assertIn(f"« {reste} »", refus[0])
        fichier.write_text(texte.replace("<J-… ou commit:… où la tâche est apparue>", "fichier:app.py"), encoding="utf-8")
        self.assertEqual(self.refus(racine), [])

    def test_une_phrase_qui_cite_le_gabarit_passe(self):
        racine = self.depot("fr")
        self.creer(racine, "J")
        fichier = next((racine / "memory/journal").glob("*.md"))
        trou = langue.SQUELETTES["fr"]["J"]
        fichier.write_text(fichier.read_text(encoding="utf-8").replace(
            trou, f"L'entrée d'hier est partie avec le seul corps\n« {trou} », son texte perdu."), encoding="utf-8")
        self.assertEqual(self.refus(racine), [])

    def test_une_entree_d_avant_la_base_passe_meme_renumerotee(self):
        """Une entrée vide d'avant la base se remplit encore, mais rien ne
        l'exige : la refuser rendrait rouge un dépôt qui n'y touche pas."""
        racine = self.depot("fr")
        self.creer(racine, "J")
        ident = self.creer(racine, "B")
        self.commiter(racine)
        self.assertEqual(self.refus(racine), [])
        fichier = next((racine / "memory/backlog").glob(f"{ident}-*.md"))
        texte = fichier.read_text(encoding="utf-8")
        fichier.unlink()
        (racine / "memory/backlog/B-0009-un-besoin.md").write_text(
            texte.replace(f"# {ident}", "# B-0009").replace("> statut : ouvert", f"> statut : ouvert · ancien : {ident}"),
            encoding="utf-8")
        self.assertEqual(memoire.Memoire.charger(racine).entree("B-0009").anciens, [ident])
        self.assertEqual(self.refus(racine), [])


class TestResteDeGabaritRempli(Depots):
    """ADR-0165 : un projet avait poussé sur sa branche, avant de recevoir
    `memoire.gabarit`, une entrée du journal où le trou précédait le vrai
    texte. Le contrôle nouveau refusait l'entrée, l'ajout seul interdisait
    d'en retirer le trou, et rien ne pouvait plus partir."""

    def ajout_seul(self, racine: Path) -> list[str]:
        ctx = contexte.Contexte(config.Projet.charger(racine), etage="git", base="HEAD", tete=None)
        r = Rapport()
        controles_memoire.ajout_seul(ctx, r)
        return [c.message for c in r.erreurs("memoire.ajout-seul")]

    def fichier_de(self, racine: Path, ident: str) -> Path:
        return next(f for f in (racine / "memory").rglob("*.md") if f"# {ident} — " in f.read_text(encoding="utf-8"))

    def changer(self, fichier: Path, avant: str, apres: str):
        texte = fichier.read_text(encoding="utf-8")
        self.assertEqual(texte.count(avant), 1, avant)
        fichier.write_text(texte.replace(avant, apres), encoding="utf-8")

    def test_le_trou_qui_precede_le_vrai_texte_se_retire(self):
        for lg in ("fr", "en"):
            racine = self.depot(lg)
            fichier, trou = self.fichier_de(racine, self.creer(racine, "J")), langue.SQUELETTES[lg]["J"]
            fichier.write_text(fichier.read_text(encoding="utf-8") + "\n> ref : B-0001\n\nLe vrai texte.\n\nSa suite.\n",
                               encoding="utf-8")
            self.commiter(racine)
            self.changer(fichier, trou + "\n\n", "")
            self.assertEqual(self.ajout_seul(racine), [])
            # Le vrai texte, lui, reste en ajout seul, trou retiré ou non.
            for avant, apres in (("Le vrai texte.", "Un autre texte."), ("Le vrai texte.\n\n", ""),
                                 ("\n\nSa suite.", "\n\nUne phrase glissée.\n\nSa suite."), ("Un événement", "Un autre")):
                bon = fichier.read_text(encoding="utf-8")
                self.changer(fichier, avant, apres)
                self.assertEqual(len(self.ajout_seul(racine)), 1, apres)
                fichier.write_text(bon, encoding="utf-8")

    def test_chaque_type_en_ajout_seul_se_remplit_apres_la_base(self):
        """Ce que `socle new` laisse à remplir, dans chaque type que l'ajout
        seul garde : le journal, une décision, une consigne, un fait."""
        for lg in ("fr", "en"):
            for type_ in ("J", "ADR", "C", "F"):
                racine = self.depot(lg)
                fichier = self.fichier_de(racine, self.creer(racine, type_))
                self.commiter(racine)
                for trou in demandes.TROU.findall(langue.SQUELETTES[lg][type_]):
                    self.changer(fichier, trou, "fichier:app.py")
                self.assertEqual(self.ajout_seul(racine), [], (lg, type_))
                # Remplie et commitée, elle ne se réécrit plus.
                self.commiter(racine)
                fichier.write_text(fichier.read_text(encoding="utf-8").replace("fichier:app.py", "autre chose"),
                                   encoding="utf-8")
                self.assertEqual(len(self.ajout_seul(racine)), 1, (lg, type_))

    def test_un_trou_n_ouvre_pas_la_suite_d_un_texte_deja_ecrit(self):
        """Une consigne dont seule la source manquait gardait la parole de
        l'humain : ni le trou laissé, ni le trou rempli ne permettent de la
        prolonger. De même la fin d'une décision, et un fait."""
        for type_, trou, fin in (("C", "<J-… ou D-… où la parole de l'humain est consignée>",
                                  "<le texte exact de l'humain, mot pour mot>"),
                                 ("ADR", "<ce qui oblige à décider>", "<ce que ça change, et comment le défaire>"),
                                 ("F", "<d'où vient ce fait>", "<le fait, et ce qui le prouverait>")):
            racine = self.depot("fr")
            fichier = self.fichier_de(racine, self.creer(racine, type_))
            for autre in demandes.TROU.findall(langue.SQUELETTES["fr"][type_]):
                if autre != trou:
                    self.changer(fichier, autre, "Le texte écrit.")
            self.commiter(racine)
            bon = fichier.read_text(encoding="utf-8")
            for rempli in (trou, "fichier:app.py"):
                for ajout in ("\n> « Sauf si la CI est verte. »\n", "\nFinalement, non.\n", "\n\nFinalement, non.\n"):
                    fichier.write_text(bon.replace(trou, rempli).rstrip() + ajout, encoding="utf-8")
                    self.assertEqual(len(self.ajout_seul(racine)), 1, (type_, rempli, ajout))
            fichier.write_text(bon.replace(trou, "fichier:app.py"), encoding="utf-8")
            self.assertEqual(self.ajout_seul(racine), [], type_)

    def test_une_section_ecrite_a_cote_d_un_trou_ne_se_reecrit_pas(self):
        racine = self.depot("fr")
        fichier = self.fichier_de(racine, self.creer(racine, "ADR"))
        self.changer(fichier, "<ce qui est décidé>", "Le module répond.")
        self.commiter(racine)
        self.changer(fichier, "<ce qui oblige à décider>", "Une panne.")
        self.assertEqual(self.ajout_seul(racine), [])
        self.changer(fichier, "Le module répond.", "Le module se tait.")
        self.assertEqual(len(self.ajout_seul(racine)), 1)


if __name__ == "__main__":
    unittest.main()
