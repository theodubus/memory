"""Les versions numérotées du socle (B-0500, ADR-0164) : ce que dit un
numéro, les notes rangées sous lui, l'étape du workflow qui ne publie qu'un
numéro nouveau, et l'état d'un projet en retard. Aucun de ces tests ne lit le
vrai dépôt public : un dépôt nu en tient lieu."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from socle import VERSION, config, installer as installeur, memory as memoire, messages, state as etat, versions

RACINE = Path(__file__).resolve().parent.parent
PAQUET = RACINE / "engine/socle"
JETON = "jeton-d-essai"
ADRESSE = f"https://x-access-token:{JETON}@github.com/theodubus/socle"


def git(cwd: Path, *args: str) -> str:
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t"}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def depot_public(dossier: Path, *etiquettes: str) -> Path:
    """Un dépôt public d'essai : nu, une licence, et ces étiquettes."""
    travail, nu = dossier / "travail", dossier / "public.git"
    travail.mkdir()
    git(travail, "init", "-q", "-b", "main")
    (travail / "LICENSE").write_text("MIT\n")
    (travail / "socle").mkdir()
    (travail / "socle/perime.py").write_text("")
    git(travail, "add", "-A")
    git(travail, "commit", "-qm", "le dépôt public")
    for e in etiquettes:
        git(travail, "tag", "-a", e, "-m", e)
    git(dossier, "clone", "-q", "--bare", str(travail), str(nu))
    return nu


class Dossier(unittest.TestCase):

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-versions-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)


def titres(fichier: str) -> list[tuple[re.Match, list[str]]]:
    """Les titres de version d'un fichier de notes, chacun avec les textes
    des entrées qui le suivent."""
    res: list[tuple[re.Match, list[str]]] = []
    for ligne in (PAQUET / fichier).read_text(encoding="utf-8").splitlines(keepends=True):
        m = installeur.TITRE_DE_VERSION.match(ligne)
        if m:
            res.append((m, []))
        elif ligne.startswith("## "):
            res[-1][1].append(ligne)
        elif res and res[-1][1]:
            res[-1][1][-1] += ligne
    return res


class TestLesNotesParVersion(unittest.TestCase):

    def test_les_versions_sont_les_memes_dans_les_deux_langues_et_la_derniere_est_celle_du_moteur(self):
        fr, en = titres("CHANGES.md"), titres("CHANGES.en.md")
        self.assertEqual([(m["version"], m["date"], len(notes)) for m, notes in fr],
                         [(m["version"], m["date"], len(notes)) for m, notes in en])
        self.assertTrue(all(notes for _, notes in fr), "une version sans note")
        # « À venir », s'il est là, est en tête, une seule fois.
        numeros = [m["version"] for m, _ in fr]
        numerotees = numeros[1:] if numeros[0] is None else numeros
        lues = [versions.numero(n) for n in numerotees]
        self.assertNotIn(None, lues)
        self.assertEqual(lues, sorted(set(lues), reverse=True))
        self.assertEqual(numerotees[0], VERSION)

    def test_une_version_de_corrections_ne_demande_aucun_geste(self):
        """Son numéro dit que la mise à jour peut attendre : une note qui
        demande un geste monte le deuxième chiffre."""
        self.assertIsNotNone(versions.numero(VERSION))
        for m, notes in titres("CHANGES.md"):
            n = versions.numero(m["version"])
            if n and n[2]:
                for texte in notes:
                    self.assertTrue(installeur.ne_demande_rien(texte), f"{m['version']} : {texte.splitlines()[0]}")

    def test_l_en_tete_dit_quand_une_mise_a_jour_vaut_toujours_la_peine(self):
        """B-0568 : de la 0.7.0 à la 0.7.5, trois versions réparaient un
        contrôle muet, et l'état d'un projet les disait de simples
        corrections. L'agent de l'atelier choisit le numéro sur cet en-tête."""
        for nom, phrases in (("CHANGES.md", ("un contrôle qui laissait passer sans un mot",
                                             "un défaut qui gênait chaque session d'un projet")),
                             ("CHANGES.en.md", ("a check that let pass without a word",
                                                "a defect that got in the way of every session of a project"))):
            en_tete = " ".join((PAQUET / nom).read_text(encoding="utf-8").split("\n# ", 2)[0].split())
            for phrase in phrases:
                self.assertIn(phrase, en_tete)
        self.assertTrue(versions.vaut_la_peine((0, 7, 5), (0, 8, 0)))
        self.assertFalse(versions.vaut_la_peine((0, 7, 0), (0, 7, 5)))

    def test_le_titre_d_une_version_clot_l_entree_qui_le_precede(self):
        texte = ("# Notes\n\n# À venir\n\n## 2026-12-23-a — Une\n\nTexte.\n\nÀ faire : rien.\n\n# 0.3.0 — 2026-12-22\n\n"
                 "Hors de toute entrée.\n\n## 2026-12-22-j — Deux\n\nAutre.\n\n# un commentaire de bloc de code\n")
        self.assertEqual(installeur.entrees_des_notes(texte),
                         [("2026-12-23-a", "## 2026-12-23-a — Une\n\nTexte.\n\nÀ faire : rien."),
                          ("2026-12-22-j", "## 2026-12-22-j — Deux\n\nAutre.\n\n# un commentaire de bloc de code")])
        for ligne, vaut in (("# Unreleased", True), ("# 1.0.0 — 2027-01-02", True), ("# 0.3 — 2026-12-22", False),
                            ("# 0.3.0", False), ("# Notes de version du socle", False)):
            self.assertEqual(bool(installeur.TITRE_DE_VERSION.match(ligne)), vaut, ligne)


class TestPublication(Dossier):
    """L'étape de `distribution.yml`, jouée telle quelle contre un dépôt nu,
    que git prend pour le dépôt public (`url.<…>.insteadOf`)."""

    def etape(self) -> str:
        """Le script de la seule étape à plusieurs lignes du workflow."""
        lignes = (RACINE / ".github/workflows/distribution.yml").read_text(encoding="utf-8").splitlines()
        i = lignes.index("        run: |")
        return "\n".join(l[10:] for l in lignes[i + 1:])

    def publier(self, public: Path, version: str) -> subprocess.CompletedProcess:
        depot = self.dossier / "atelier"
        shutil.rmtree(depot, ignore_errors=True)
        (depot / "engine/socle/__pycache__").mkdir(parents=True)
        (depot / "engine/socle/__pycache__/x.pyc").write_text("")
        (depot / "engine/socle/__init__.py").write_text(f'"""Le moteur."""\n\nVERSION = "{version}"\n')
        (depot / "engine/README.md").write_text(f"# Socle {version}\n")
        env = {**os.environ, "JETON": JETON, "GITHUB_SHA": "0123456789abcdef", "GIT_CONFIG_COUNT": "1",
               "GIT_CONFIG_KEY_0": f"url.{public}.insteadOf", "GIT_CONFIG_VALUE_0": ADRESSE}
        return subprocess.run(["bash", "-c", self.etape()], cwd=depot, env=env, capture_output=True, text=True)

    def test_un_numero_nouveau_pousse_le_moteur_et_son_etiquette(self):
        public = depot_public(self.dossier)
        p = self.publier(public, "0.3.0")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("version 0.3.0 publiée", p.stdout)
        self.assertEqual(git(public, "ls-tree", "-r", "--name-only", "v0.3.0").split(),
                         ["LICENSE", "README.md", "socle/__init__.py"])
        self.assertEqual(git(public, "rev-parse", "v0.3.0^{commit}"), git(public, "rev-parse", "main"))
        self.assertEqual(versions.derniere_publiee(str(public)), (0, 3, 0))
        # Le numéro suivant s'ajoute au premier.
        self.assertEqual(self.publier(public, "0.3.1").returncode, 0)
        self.assertEqual(git(public, "tag").split(), ["v0.3.0", "v0.3.1"])
        self.assertIn("0.3.1", git(public, "show", "main:README.md"))

    def test_un_numero_deja_publie_ne_pousse_rien(self):
        public = depot_public(self.dossier, "v0.3.0")
        avant = git(public, "for-each-ref")
        p = self.publier(public, "0.3.0")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("la version 0.3.0 est déjà publiée", p.stdout)
        self.assertEqual(git(public, "for-each-ref"), avant)

    def test_un_numero_illisible_echoue_sans_rien_pousser(self):
        public = depot_public(self.dossier)
        avant = git(public, "for-each-ref")
        self.assertEqual(self.publier(public, "0.3").returncode, 1)
        self.assertEqual(git(public, "for-each-ref"), avant)


class TestNumero(Dossier):

    def test_un_numero_se_lit_et_se_compare(self):
        self.assertEqual(versions.numero("0.3.0"), (0, 3, 0))
        self.assertGreater(versions.numero("0.10.0"), versions.numero("0.9.9"))
        for faux in (None, "", "0.3", "v0.3.0", "0.3.0-rc1", "0.3.0.1"):
            self.assertIsNone(versions.numero(faux), faux)

    def test_ce_qui_vaut_la_peine(self):
        for avant, apres, vaut in (("0.3.0", "0.3.9", False), ("0.3.9", "0.4.0", True), ("0.9.1", "1.0.0", True),
                                   ("0.4.0", "0.4.0", False)):
            self.assertEqual(versions.vaut_la_peine(versions.numero(avant), versions.numero(apres)), vaut, apres)

    def test_la_derniere_publiee_est_la_plus_haute(self):
        public = depot_public(self.dossier, "v0.9.0", "v0.10.0", "v0.2.7", "essai", "v1", "v2.0.0-rc1")
        self.assertEqual(versions.derniere_publiee(str(public)), (0, 10, 0))
        self.assertIsNone(versions.derniere_publiee(str(self.dossier / "absent")))

    def test_un_depot_sans_version_ni_reponse_a_temps_ne_dit_rien(self):
        self.assertIsNone(versions.derniere_publiee(str(depot_public(self.dossier))))
        with mock.patch.object(versions.subprocess, "run", side_effect=subprocess.TimeoutExpired("git", 5)):
            self.assertIsNone(versions.derniere_publiee("https://exemple.org/x/y"))


class TestRetardDansLEtat(Dossier):
    """Un projet équipé, en ligne, contre un dépôt public étiqueté."""

    def projet(self, version: str = "0.3.0", mode: str = "projet", en_ligne: bool = True,
               lg: str = "fr", journal: str = "") -> config.Projet:
        racine = self.dossier / "projet"
        shutil.rmtree(racine, ignore_errors=True)
        (racine / ".socle").mkdir(parents=True)
        (racine / ".socle/engine.lock").write_text(f'mode = "{mode}"\nversion = "{version}"\nformat = 4\n')
        # Hors de GitHub, l'état n'appelle pas `gh`.
        adresse = '[human]\nrepo_url = "https://exemple.org/essai/calc"\n' if en_ligne else ""
        (racine / ".socle/policy.toml").write_text(f'{adresse}[memory]\nlanguage = "{lg}"\n')
        if journal:
            (racine / "memory/journal").mkdir(parents=True)
            (racine / "memory/journal/2026-12.md").write_text(journal)
        git(racine, "init", "-q", "-b", "main")
        git(racine, "add", "-A")
        git(racine, "commit", "-qm", "essai")
        return config.Projet.charger(racine)

    def etat(self, public: Path, contenus: bool = True, **options) -> list[str]:
        with mock.patch.object(versions, "DEPOT", str(public)), messages.dans(options.get("lg", "fr")):
            return etat.calculer(self.projet(**options), contenus=contenus).splitlines()

    def test_une_version_qui_vaut_la_peine_se_dit_avant_ce_qui_informe(self):
        public = depot_public(self.dossier, "v0.3.1", "v0.4.0")
        for lg, dite, phrase, commit in (
                ("fr", "mise à jour du socle : la version 0.4.0 est sortie, ce projet a la 0.3.0",
                 "« mets à jour le socle »", "commit   : "),
                ("en", "socle update: version 0.4.0 is out, this project has 0.3.0", "“update the socle”", "commit   : ")):
            lignes = self.etat(public, lg=lg)
            rang = [i for i, l in enumerate(lignes) if l.startswith(dite)]
            self.assertEqual(len(rang), 1, lignes)
            self.assertIn(phrase, lignes[rang[0]])
            self.assertLess(rang[0], next(i for i, l in enumerate(lignes) if l.startswith(commit)))

    def test_elle_se_dit_dans_chaque_recap_sur_sa_ligne_avec_la_facon_de_l_ecarter(self):
        """T-0420 (B-0548) : dite une seule fois, sous « Ensuite : », l'humain
        ne l'a pas vue."""
        public = depot_public(self.dossier, "v0.4.0")
        for lg, dits, jamais in (
                ("fr", ("dans chaque récap", "sur une ligne à elle juste avant « Pour toi : »",
                        "« mets à jour le socle »", "ne pas la lancer sans lui", "`version-écartée : 0.4.0`"),
                 ("une fois dans la session", "« Ensuite : »")),
                ("en", ("in every recap", "on a line of its own right before “For you:”", "“update the socle”",
                        "do not start it without them", "`version-dismissed: 0.4.0`"),
                 ("once in the session", "“Next:”"))):
            ligne = next(l for l in self.etat(public, lg=lg) if "0.4.0" in l)
            for dit in dits:
                self.assertIn(dit, ligne, lg)
            for mot in jamais:
                self.assertNotIn(mot, ligne, lg)

    def journal_qui_ecarte(self, *champs: str) -> str:
        """Un journal dont chaque entrée porte la parole qui écarte une
        version, son champ dans l'une des deux langues."""
        entrees = "".join(f"\n## J-2026-12-0{n}-A — La mise à jour écartée\n\n> ref : B-0001 · {champ}\n\n« Pas "
                          f"maintenant »\n" for n, champ in enumerate(champs, 1))
        return f"<!-- socle: couche=journal zone=publique -->\n# Journal\n{entrees}"

    def test_ecartee_par_l_humain_elle_se_tait_jusqu_a_la_version_suivante(self):
        """T-0420 : l'état lit au journal la version écartée ; une version de
        plus, sortie ensuite, se redit, même une version de corrections."""
        def dites(public: Path, journal: str, **options) -> list[str]:
            return [l for l in self.etat(public, journal=journal, **options) if "mise à jour du socle :" in l]

        ecartee = self.journal_qui_ecarte("version-écartée : 0.4.0")
        public = depot_public(self.dossier, "v0.4.0")
        self.assertEqual(len(dites(public, "")), 1)
        self.assertEqual(dites(public, ecartee), [])
        self.assertEqual(dites(public, self.journal_qui_ecarte("version-dismissed: `0.4.0`")), [])
        # La plus haute compte, où qu'elle soit dans le journal ; un numéro
        # illisible ou plus bas n'écarte rien.
        self.assertEqual(dites(public, self.journal_qui_ecarte("version-écartée : 0.4.0", "version-écartée : 0.3.1")),
                         [])
        for sans_effet in ("version-écartée : 0.3.1", "version-écartée : la dernière"):
            self.assertEqual(len(dites(public, self.journal_qui_ecarte(sans_effet))), 1, sans_effet)
        for suivante in ("v0.4.1", "v0.5.0"):
            git(public, "tag", suivante, "v0.4.0^{commit}")
            ligne, = dites(public, ecartee)
            self.assertIn(f"la version {suivante[1:]} est sortie", ligne)
            self.assertIn("vaut la peine", ligne)
        # Une fois à jour, plus rien, écartée ou non.
        self.assertEqual(dites(public, ecartee, version="0.5.0"), [])

    def test_la_version_ecartee_est_la_plus_haute_du_journal(self):
        projet = self.projet(journal=self.journal_qui_ecarte("version-écartée : 0.4.0", "version-écartée : 0.10.0"))
        self.assertEqual(versions.ecartee(memoire.Memoire.charger(projet.racine)), (0, 10, 0))
        self.assertIsNone(versions.ecartee(memoire.Memoire.charger(self.projet().racine)))

    def test_une_version_de_corrections_n_est_dite_qu_a_l_agent(self):
        lignes = self.etat(depot_public(self.dossier, "v0.3.2"))
        rang = next(i for i, l in enumerate(lignes) if l.startswith("mise à jour du socle : la version 0.3.2"))
        self.assertIn("rien à en dire à l'humain", lignes[rang])
        self.assertTrue(lignes[rang - 1].startswith("moteur   : 0.3.0"), lignes[rang - 1])

    def test_rien_a_jour_ni_en_avance_ni_sans_reponse(self):
        public = depot_public(self.dossier, "v0.3.0")
        for depot, version in ((public, "0.3.0"), (public, "0.4.0"), (self.dossier / "absent", "0.1.0")):
            self.assertEqual([l for l in self.etat(depot, version=version) if "mise à jour du socle" in l], [])

    def test_ni_le_mode_amont_ni_un_projet_hors_ligne_ne_demandent_rien_au_reseau(self):
        with mock.patch.object(versions, "derniere_publiee", return_value=(9, 0, 0)) as requete:
            self.assertIsNone(versions.retard(self.projet(mode="amont")))
            self.assertIsNone(versions.retard(self.projet(en_ligne=False)))
            self.assertIsNone(versions.retard(self.projet(version="?")))
            requete.assert_not_called()
            self.assertTrue(versions.retard(self.projet())[0])
            requete.assert_called_once_with(versions.DEPOT)

    def test_la_suite_ne_lit_pas_le_vrai_depot_public(self):
        """`tests/__init__.py` détourne son adresse : l'état d'un projet
        d'essai ne dépend pas de ce qui est publié."""
        self.assertIsNone(versions.derniere_publiee(versions.DEPOT))


if __name__ == "__main__":
    unittest.main()
