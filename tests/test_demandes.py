import contextlib
import io
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import config, hooks, installer as installeur, requests as demandes

MOTEUR = Path(__file__).resolve().parent.parent / "engine"

MODELE = (Path(__file__).resolve().parent.parent / "engine/socle/templates/request.md").read_text(encoding="utf-8")

CONFORME = """<!-- socle: couche=demandes zone=publique -->
# D-0004 — Faut-il relever le plafond de mutants de parser.rs de 3 à 5 ?

> date : 2026-10-10

## Décision demandée

Relever le plafond de mutants survivants de parser.rs de 3 à 5.

## Contexte

Le balayage hebdomadaire signale deux survivants nouveaux depuis le commit cité.
Un survivant est une modification du code que tous les tests acceptent : ici,
deux changements du seuil de tolérance de l'analyseur, qui ne modifient aucun
résultat sur les fichiers des tests mais pourraient changer ses performances. Le
plafond actuel de trois survivants pour ce fichier a été mesuré le mois dernier
et il casse désormais, ce qui bloque la CI hebdomadaire jusqu'à décision.

## Où regarder

- Le journal du balayage : [le verdict](https://exemple.org/verdict), section « survivants de parser.rs ».

## Éléments cités

- 3f2a9c1 — le commit qui a introduit le seuil de tolérance où vivent les deux mutants.
- B-0012 — le sujet du backlog qui demande de mesurer ce seuil par un banc.

## Options

Relever : effort nul, risque de masquer un vrai trou, réversible. Écrire deux tests : effort d'une heure, risque nul, réversible.

## Conséquences

Si tu valides, le plafond passe à 5. Si tu refuses, j'écris les tests. Sans réponse, le cliquet reste rouge et je travaille sur autre chose.

## Recommandation

Refuser. Vérifié : les deux mutants changent un seuil de tolérance. Supposé : qu'aucun test unitaire ne les tue sans banc.

## Réponses possibles

- `valider` — le plafond passe à 5.
- `refuser` — j'écris les tests.
- `contexte-insuffisant` — je réécris la demande.
"""


def _demande(texte):
    return demandes.Demande(chemin="memory/requests/D-0004-plafond.md", texte=texte,
                            entree=demandes.memoire.analyser("x.md", texte).entrees[0],
                            sections=demandes.decouper_sections(texte))


class TestContrat(unittest.TestCase):
    def setUp(self):
        self.projet = config.Projet(racine=Path("."))

    def test_une_demande_conforme_passe(self):
        self.assertEqual(demandes.linter(_demande(CONFORME), self.projet), [])

    def test_identifiant_nu_refuse(self):
        texte = CONFORME.replace("Le balayage hebdomadaire signale", "Comme évoqué en B-0007, le balayage signale")
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("B-0007", fautes[0])

    def test_description_trop_courte_refusee(self):
        texte = CONFORME.replace("- B-0012 — le sujet du backlog qui demande de mesurer ce seuil par un banc.", "- B-0012 — voir backlog")
        self.assertTrue(any("B-0012" in f for f in demandes.linter(_demande(texte), self.projet)))

    def test_motif_du_projet(self):
        texte = CONFORME.replace("Relever le plafond", "Relever, comme pour A13, le plafond")
        self.assertEqual(demandes.linter(_demande(texte), self.projet), [])
        self.projet.garde_fous = {"requests": {"internal_id_patterns": [r"\b[A-Z]\d{1,3}\b"]}}
        self.assertTrue(any("A13" in f for f in demandes.linter(_demande(texte), self.projet)))

    def test_sans_lien_ou_regarder_refuse(self):
        texte = CONFORME.replace("[le verdict](https://exemple.org/verdict)", "le verdict")
        self.assertTrue(any("Où regarder" in f for f in demandes.linter(_demande(texte), self.projet)))

    def test_sans_lien_le_refus_dit_comment_en_mettre_un(self):
        # B-0027 : sans adresse de dépôt, `socle url` échoue et l'agent
        # écrivait des chemins nus ; le refus dit qu'un lien relatif suffit.
        texte = CONFORME.replace("[le verdict](https://exemple.org/verdict)", "le verdict")
        faute = next(f for f in demandes.linter(_demande(texte), self.projet) if "Où regarder" in f)
        self.assertIn("un lien relatif depuis la demande", faute)

    def test_contexte_d_une_ligne_refuse(self):
        texte = re.sub(r"## Contexte\n\n.*?\n\n## ", "## Contexte\n\nDeux survivants nouveaux.\n\n## ",
                       CONFORME, flags=re.S)
        self.assertTrue(any("Contexte » trop court" in f for f in demandes.linter(_demande(texte), self.projet)))

    def test_champs_manquants(self):
        texte = CONFORME.split("## Conséquences")[0]
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertTrue(any("Conséquences" in f for f in fautes))
        self.assertTrue(any("Réponses possibles" in f for f in fautes))

    def test_une_comparaison_ou_du_code_cite_ne_sont_pas_des_trous(self):
        # Relevé de la passe de recul, E : « < 5 » ou un extrait de code
        # étaient pris pour un trou du gabarit.
        texte = CONFORME.replace("Supposé : qu'aucun test",
                                 "Si le compte reste < 5 et > 2, ou a <= b, `git log <a b>` le montre. Supposé : qu'aucun test")
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertFalse(any("gabarit laissé" in f for f in fautes), fautes)

    def test_des_chevrons_de_l_auteur_et_un_identifiant_d_exemple_ne_sont_pas_refuses(self):
        """T-0308 (B-0459) : chez chess, « <le lot en cours> » écrit dans une
        demande était pris pour un trou du gabarit, et `L-NNNN`, cité en
        exemple, pour un identifiant à décrire, sous un motif du projet."""
        self.projet.garde_fous = {"requests": {"internal_id_patterns": [r"\b[A-Z]{1,2}-[A-Z0-9]{4}\b"]}}
        texte = CONFORME.replace("Supposé : qu'aucun test",
                                 "Le travail de <le lot en cours> attend ; un lot se cite `L-NNNN`, un jalon JA-XXXX. "
                                 "Supposé : qu'aucun test")
        self.assertEqual(demandes.linter(_demande(texte), self.projet), [])
        motifs = demandes.motifs_internes(self.projet)
        self.assertEqual(demandes.identifiants_cites("L-NNNN, JA-XXXX, AB-12CD et B-0012", motifs),
                         {"AB-12CD", "B-0012"})
        self.assertIsNone(demandes.trou_laisse("Le travail de <le lot en cours> attend."))
        # Un identifiant du projet reste à décrire.
        cite = CONFORME.replace("Supposé : qu'aucun test", "Comme pour AB-12CD, supposé : qu'aucun test")
        self.assertTrue(any("AB-12CD" in f for f in demandes.linter(_demande(cite), self.projet)))

    def test_un_trou_des_squelettes_laisse_tel_quel_reste_refuse(self):
        """T-0308 (B-0459) : le trou d'un squelette, de la demande ou des
        questions, en français ou en anglais, reste refusé, même replié sur
        deux lignes."""
        for trou in ("<Pour chaque option : ce qu'elle change concrètement, l'effort, le risque, la réversibilité.>",
                     "<Pour chaque option : ce qu'elle change\nconcrètement, l'effort, le risque, la réversibilité.>",
                     "<Une question ouverte.>"):
            texte = re.sub(r"(## Options\n\n).*?(\n\n## )", lambda m: m.group(1) + trou + m.group(2), CONFORME,
                           flags=re.S)
            fautes = demandes.linter(_demande(texte), self.projet)
            self.assertTrue(any("Options » : texte du gabarit laissé tel quel" in f for f in fautes), (trou, fautes))
        self.assertEqual(demandes.trou_laisse("Voir <Une question\n ouverte.> puis `<Une question ouverte.>`"),
                         "<Une question\n ouverte.>")
        trous = demandes.trous_du_squelette()
        # En anglais, et un trou qui cite du code entre accents graves.
        for debut in ("<For each option", "<Un lien vers chaque document", "<A link to each document"):
            self.assertTrue(any(t.startswith(debut) for t in trous), debut)

    def test_le_gabarit_brut_ne_passe_pas(self):
        texte = MODELE.format(id="D-0004", titre="Choisir le format des fichiers de politique", date="2026-10-10")
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertTrue(any("gabarit laissé tel quel" in f for f in fautes), fautes)


PARAGRAPHES = """**Le projet.** Un analyseur de fichiers de configuration, écrit en Rust, que
l'équipe d'exploitation lance à chaque déploiement pour refuser une configuration fausse.

**Le chantier.** Le cliquet de mutation garde la suite de tests honnête : chaque
fichier a un plafond de survivants qui ne peut que baisser. Le 2 octobre, tu as fixé ces
plafonds au niveau mesuré ce jour-là.

**La question.** Le balayage hebdomadaire de cette semaine dépasse le plafond d'un
fichier, ce qui bloque la CI hebdomadaire jusqu'à ta décision.

"""


def _datee(texte: str, date: str = "2026-11-08") -> str:
    return texte.replace("> date : 2026-10-10", f"> date : {date}")


def _avec_paragraphes(texte: str, paragraphes: str = PARAGRAPHES) -> str:
    return texte.replace("## Contexte\n\n", "## Contexte\n\n" + paragraphes, 1)


class TestParagraphesDuContexte(unittest.TestCase):
    """ADR-0046 : le contexte d'une demande part du projet, pour l'humain qui
    y revient après des semaines (retour du pilote, J-2026-11-08-A)."""

    def setUp(self):
        self.projet = config.Projet(racine=Path("."))

    def fautes(self, texte: str) -> list[str]:
        return [f for f in demandes.linter(_demande(texte), self.projet) if "« Contexte » :" in f]

    def test_une_demande_sans_les_trois_paragraphes_est_refusee(self):
        fautes = self.fautes(_datee(CONFORME))
        self.assertEqual(len(fautes), 1)
        self.assertIn("**Le projet.** (ce que fait le projet)", fautes[0])
        self.assertTrue(fautes[0].endswith("il manque : Le projet, Le chantier, La question"))

    def test_avec_les_trois_paragraphes_elle_passe(self):
        self.assertEqual(demandes.linter(_demande(_avec_paragraphes(_datee(CONFORME))), self.projet), [])
        self.assertEqual(demandes.paragraphes_du_contexte(PARAGRAPHES + "Le détail suit."), [])
        # Les noms se lisent aussi en anglais.
        anglais = PARAGRAPHES.replace("**Le projet.**", "**The project.**").replace(
            "**Le chantier.**", "**The work.**").replace("**La question.**", "**The question.**")
        self.assertEqual(self.fautes(_avec_paragraphes(_datee(CONFORME), anglais)), [])

    def test_il_en_manque_un(self):
        sans = PARAGRAPHES.replace("**Le chantier.**", "Le chantier :")
        self.assertTrue(self.fautes(_avec_paragraphes(_datee(CONFORME), sans))[0].endswith("il manque : Le chantier"))

    def test_dans_le_desordre_ou_ailleurs_qu_en_tete(self):
        projet, chantier, question = PARAGRAPHES.strip().split("\n\n")
        desordre = "\n\n".join([chantier, projet, question]) + "\n\n"
        self.assertEqual(self.fautes(_avec_paragraphes(_datee(CONFORME), desordre)),
                         ["« Contexte » : il commence par « Le projet », puis « Le chantier », puis « La "
                          "question », dans cet ordre"])
        apres = _datee(CONFORME).replace("plafond actuel de trois survivants pour ce fichier a été mesuré le mois "
                                         "dernier\net il casse désormais, ce qui bloque la CI hebdomadaire jusqu'à "
                                         "décision.\n", "plafond actuel de trois survivants pour ce fichier a été "
                                         "mesuré le mois dernier\net il casse désormais, ce qui bloque la CI "
                                         "hebdomadaire jusqu'à décision.\n\n" + PARAGRAPHES.rstrip("\n") + "\n")
        self.assertIn("« Contexte » : il commence par « Le projet », puis « Le chantier », puis « La question », "
                      "dans cet ordre", self.fautes(apres))

    def test_un_paragraphe_trop_court(self):
        court = PARAGRAPHES.replace("**La question.** Le balayage hebdomadaire de cette semaine dépasse le plafond "
                                    "d'un\nfichier, ce qui bloque la CI hebdomadaire jusqu'à ta décision.",
                                    "**La question.** Le plafond casse.")
        self.assertEqual(self.fautes(_avec_paragraphes(_datee(CONFORME), court)),
                         ["« Contexte » : le paragraphe « La question » fait moins de 15 mots"])

    def test_une_demande_d_avant_la_regle_garde_l_ancien_contrat(self):
        self.assertEqual(self.fautes(_datee(CONFORME, "2026-11-07")), [])
        self.assertEqual(self.fautes(CONFORME), [])
        # Sans date, elle n'en est pas dispensée.
        self.assertEqual(len(self.fautes(CONFORME.replace("> date : 2026-10-10\n", ""))), 1)

    def test_un_paragraphe_libre_entre_les_trois(self):
        projet, chantier, question = PARAGRAPHES.strip().split("\n\n")
        intercale = "\n\n".join([projet, "Un paragraphe libre, glissé entre les deux premiers.", chantier,
                                  question]) + "\n\n"
        self.assertEqual(self.fautes(_avec_paragraphes(_datee(CONFORME), intercale)),
                         ["« Contexte » : il commence par « Le projet », puis « Le chantier », puis « La "
                          "question », dans cet ordre"])

    def test_dans_un_projet_anglais_les_noms_se_disent_en_anglais(self):
        from socle import messages

        with messages.dans("en"):
            fautes = demandes.paragraphes_du_contexte("Some context, with no paragraph named.")
            court = demandes.paragraphes_du_contexte(PARAGRAPHES.replace(
                "**La question.** Le balayage hebdomadaire de cette semaine dépasse le plafond d'un\nfichier, ce "
                "qui bloque la CI hebdomadaire jusqu'à ta décision.", "**The question.** Too short."))
        self.assertTrue(fautes[0].endswith("missing: The project, The work, The question"), fautes)
        self.assertEqual(court, ["“Context”: the “The question” paragraph has fewer than 15 words"])


class TestPoseeAvantLeMoteur(unittest.TestCase):
    """ADR-0046 : une demande posée avant le moteur qui apporte la règle ne
    passe pas au rouge à la mise à jour, même datée d'après le 8 novembre."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-avant-moteur-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        self.git("init", "-q", "-b", "main")
        (self.racine / ".socle").mkdir()
        (self.racine / ".socle/engine.lock").write_text("version = 'ancienne'\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "l'installation")
        self.chemin = "memory/requests/D-0004-plafond.md"
        self.texte = _datee(CONFORME, "2026-11-09")
        (self.racine / "memory/requests").mkdir(parents=True)
        (self.racine / self.chemin).write_text(self.texte, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-qm", "la demande, sous l'ancien moteur")
        self.projet = config.Projet.charger(self.racine)

    def git(self, *args):
        import os

        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
               "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(self.racine)}
        subprocess.run(["git", *args], cwd=self.racine, check=True, capture_output=True, env=env)

    def fautes(self, texte: str) -> list[str]:
        d = demandes.Demande(chemin=self.chemin, texte=texte, entree=demandes.memoire.analyser("x.md", texte).entrees[0],
                             sections=demandes.decouper_sections(texte))
        return [f for f in demandes.linter(d, self.projet) if "« Contexte » :" in f]

    def test_la_mise_a_jour_ne_la_fait_pas_rougir(self):
        # Le moteur mis à jour, pas encore commité : la demande est à HEAD.
        (self.racine / ".socle/engine.lock").write_text("version = 'nouvelle'\n")
        self.assertTrue(demandes.posee_avant_le_moteur(self.projet, self.chemin, self.texte))
        self.assertEqual(self.fautes(self.texte), [])
        # Commité : elle est au commit d'avant celui qui change le verrou.
        self.git("commit", "-qam", "la mise à jour du moteur")
        self.assertEqual(self.fautes(self.texte), [])
        # Réécrite après la mise à jour, elle suit la règle.
        reecrite = self.texte.replace("Relever le plafond", "Relever, vraiment, le plafond")
        self.assertFalse(demandes.posee_avant_le_moteur(self.projet, self.chemin, reecrite))
        self.assertEqual(len(self.fautes(reecrite)), 1)

    def test_une_demande_posee_apres_la_mise_a_jour_suit_la_regle(self):
        self.git("commit", "-q", "--allow-empty", "-m", "rien")
        (self.racine / ".socle/engine.lock").write_text("version = 'nouvelle'\n")
        self.git("commit", "-qam", "la mise à jour du moteur")
        neuve = self.texte.replace("D-0004", "D-0005")
        self.assertFalse(demandes.posee_avant_le_moteur(self.projet, "memory/requests/D-0005-plafond.md", neuve))


class TestLignesDEmpreinte(unittest.TestCase):
    """ADR-0058 : la demande qui approuve une mise à jour cite chaque fichier
    protégé avec son empreinte ; les 54 du pilote, une ligne décrite chacun,
    dépassaient son budget de 374 octets, et l'agent a retiré un paragraphe
    utile. Une ligne qui ne dit qu'un fichier protégé et son empreinte ne
    compte plus, ni au budget ni au lint, et `socle new request` dit le
    contrat avant qu'elle soit écrite."""

    PROTEGES = [".socle/engine/**", ".github/CODEOWNERS"]

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-empreintes-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.racine, check=True)
        (self.racine / "calc.py").write_text("X = 1\n")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        self.projet = config.Projet.charger(self.racine)
        self.chemin = "memory/requests/D-0004-plafond.md"

    def liste(self, n: int, suite: str = "") -> str:
        return "".join(f"- `.socle/engine/socle/module_{i}.py` — `sha256:{i:015x}a`{suite}\n" for i in range(n))

    def avec(self, liste: str) -> str:
        return CONFORME.replace("\n## Options", f"{liste}\n## Options", 1)

    def budgets(self, texte: str) -> list[str]:
        from socle import checks_memory as controles_memoire, context as contexte
        from socle.report import Rapport

        (self.racine / self.chemin).write_text(texte, encoding="utf-8")
        r = Rapport()
        controles_memoire.budgets(contexte.Contexte(config.Projet.charger(self.racine), etage="agent"), r)
        return [c.message for c in r.erreurs() if c.chemin == self.chemin]

    def test_une_ligne_d_empreinte_ne_dit_qu_un_fichier_protege_et_son_empreinte(self):
        for ligne in ("- `.socle/engine/socle/hooks.py` — `sha256:0123456789abcdef`",
                      ".socle/engine/socle/hooks.py sha256:0123456789abcdef\n",
                      "sha256:0123456789abcdef  .github/CODEOWNERS",
                      "| `.github/CODEOWNERS` | `sha256:0123456789abcdef` |",
                      "* `.github/CODEOWNERS` : supprimé."):
            self.assertTrue(demandes.ligne_d_empreinte(ligne, self.PROTEGES), ligne)
        for ligne in ("- `.socle/engine/socle/hooks.py` — `sha256:0123456789abcdef`, le hook de l'agent",
                      "- `calc.py` — `sha256:0123456789abcdef`",
                      "- `.github/CODEOWNERS` — `sha256:0123`",
                      "- `.github/CODEOWNERS` et `.socle/engine/a.py`",
                      "- `.github/CODEOWNERS`", "sha256:0123456789abcdef", "## Éléments cités", ""):
            self.assertFalse(demandes.ligne_d_empreinte(ligne, self.PROTEGES), ligne)

    def test_les_mises_en_liste_courantes_sont_des_lignes_d_empreinte(self):
        """La relecture de B-0149 : une liste numérotée, un deux-points collé
        au chemin, du gras, une flèche redevenaient de la prose comptée, et un
        répertoire passait par le motif `**`. Chaque forme, une à une."""
        acceptees = {
            "numérotée": "1. .socle/engine/socle/hooks.py sha256:0123456789abcdef",
            "numérotée, parenthèse": "12) `.github/CODEOWNERS` `sha256:0123456789abcdef`",
            "deux-points collé": "- .github/CODEOWNERS: sha256:0123456789abcdef",
            "deux-points collé, accents graves": "- `.github/CODEOWNERS`: `sha256:0123456789abcdef`",
            "gras": "- **.github/CODEOWNERS** sha256:0123456789abcdef",
            "gras et accents graves": "- **`.github/CODEOWNERS`** — `sha256:0123456789abcdef`",
            "gras et deux-points": "- **.github/CODEOWNERS:** sha256:0123456789abcdef",
            "accents graves": "`.socle/engine/socle/hooks.py` `sha256:0123456789abcdef`",
            "flèche": "- .github/CODEOWNERS → sha256:0123456789abcdef",
            "flèche collée": "- .github/CODEOWNERS→sha256:0123456789abcdef",
            "flèche ascii": "- .github/CODEOWNERS -> sha256:0123456789abcdef",
            "flèche double": "- .github/CODEOWNERS => sha256:0123456789abcdef",
            "puce étoile": "* .github/CODEOWNERS sha256:0123456789abcdef",
            "puce plus": "+ .github/CODEOWNERS sha256:0123456789abcdef",
            "point médian": ".github/CODEOWNERS · sha256:0123456789abcdef",
            "supprimé en anglais": "- `.github/CODEOWNERS` deleted",
            "un nom à tirets bas": "- .socle/engine/socle/__init__.py sha256:0123456789abcdef",
        }
        for forme, ligne in acceptees.items():
            self.assertTrue(demandes.ligne_d_empreinte(ligne, self.PROTEGES, self.racine), forme)
        refusees = {
            "répertoire, barre finale": "- .socle/engine/ sha256:0123456789abcdef",
            "répertoire existant": "- .socle/engine/socle sha256:0123456789abcdef",
            "motif": "- .socle/engine/** sha256:0123456789abcdef",
            "lien Markdown": "- [.github/CODEOWNERS](.github/CODEOWNERS) sha256:0123456789abcdef",
            "un mot de plus après la flèche": "- .github/CODEOWNERS → nouvelle sha256:0123456789abcdef",
        }
        self.assertTrue((self.racine / ".socle/engine/socle").is_dir())
        for forme, ligne in refusees.items():
            self.assertFalse(demandes.ligne_d_empreinte(ligne, self.PROTEGES, self.racine), forme)

    def test_hors_empreintes_ne_retire_que_ces_lignes(self):
        texte = self.avec(self.liste(3) + "- `calc.py` — `sha256:0123456789abcdef`\n")
        self.assertEqual(demandes.hors_empreintes(texte, self.projet),
                         self.avec("- `calc.py` — `sha256:0123456789abcdef`\n"))

    def test_le_lint_ne_demande_pas_de_decrire_une_ligne_d_empreinte(self):
        self.assertEqual(demandes.linter(_demande(self.avec(self.liste(54))), self.projet), [])
        # Ailleurs que sur sa ligne, une empreinte reste un identifiant à décrire.
        fautes = demandes.linter(_demande(self.avec("Voir aussi sha256:0123456789abcdef, du moteur.\n")), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("`0123456789abcdef` cité sans description", fautes[0])

    def test_le_budget_d_une_demande_ne_compte_pas_ses_lignes_d_empreinte(self):
        liste = self.liste(300)
        self.assertGreater(len(self.avec(liste).encode("utf-8")), 12000)
        self.assertEqual(self.budgets(self.avec(liste)), [])

    def test_de_la_prose_sur_la_ligne_et_elle_compte(self):
        erreurs = self.budgets(self.avec(self.liste(150, ", un fichier du moteur que la mise à jour change.")))
        self.assertEqual(len(erreurs), 1)
        self.assertIn("pour un budget de 12000 (memory/requests/*.md), les lignes d'empreinte mises à part : "
                      "resserrer la demande", erreurs[0])
        self.assertNotIn("archiver dans le journal", erreurs[0])

    def test_socle_new_request_dit_le_contrat_apres_l_identifiant(self):
        from socle import cli

        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            self.assertEqual(cli.main(["--root", str(self.racine), "new", "request", "Approuver la mise à jour"]), 0)
        premiere, _, suite = sortie.getvalue().partition("\n")
        self.assertEqual(premiere, "D-0001\tmemory/requests/D-0001-approuver-la-mise-a-jour.md")
        self.assertEqual(suite.rstrip("\n"), demandes.contrat(self.projet, "memory/requests/D-0001-x.md"))
        self.assertIn("**Le projet.**, **Le chantier.**, **La question.**", suite)
        self.assertIn("long d'au moins 15 mots", suite)
        self.assertIn("ces lignes n'ont pas à être décrites et ne comptent pas dans le budget", suite)
        self.assertIn("`valider`, `refuser`, `contexte-insuffisant`", suite)
        self.assertIn("Son budget : 12000 octets, les lignes d'empreinte mises à part.", suite)
        self.assertNotIn("« Questions »", suite)

    def test_avec_questions_le_contrat_dit_la_section_des_questions(self):
        """La relecture de B-0149 : `new request --questions` imprimait le
        contrat d'une demande ordinaire, muet sur la section « Questions » de
        son gabarit et sur sa réponse libre."""
        from socle import cli

        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            self.assertEqual(cli.main(["--root", str(self.racine), "new", "request", "--questions", "Cadrer"]), 0)
        suite = sortie.getvalue().partition("\n")[2]
        self.assertEqual(suite.rstrip("\n"), demandes.contrat(self.projet, "memory/requests/D-0001-x.md", questions=True))
        lignes = suite.splitlines()
        questions = next(i for i, l in enumerate(lignes) if l.startswith("- « Questions »"))
        self.assertTrue(lignes[questions - 1].startswith("- « Contexte »"))
        self.assertTrue(lignes[questions + 1].startswith("- « Éléments cités »"))
        self.assertIn("la réponse libre du gabarit, `reponses`", suite)

    def test_le_contrat_dit_de_nommer_la_cle_ou_le_test_que_la_demande_couvre(self):
        """T-0217 (B-0370, D-0235, point 9) : une demande validée n'autorise
        que la clé des garde-fous ou le test qu'elle nomme ; le contrat que
        `socle new request` imprime le dit, en une ligne, dans les deux
        langues, et sa clé d'exemple a la forme que lit `gestes_nommes`."""
        from socle import checks_ratchet as cliquet, cli, messages

        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            self.assertEqual(cli.main(["--root", str(self.racine), "new", "request", "Relever un plafond"]), 0)
        lignes = [l for l in sortie.getvalue().splitlines() if "assouplit un garde-fou" in l]
        self.assertEqual(lignes, ["- une demande qui assouplit un garde-fou ou change une valeur attendue nomme, "
                                  "dans son texte, chaque clé des garde-fous (`budgets.\"<fichier>\".max_bytes`) "
                                  "ou fonction de test qu'elle couvre : sa validation n'autorise que ce qu'elle "
                                  "nomme ;"])
        self.assertEqual(cliquet._cle(("budgets", "<fichier>", "max_bytes")), 'budgets."<fichier>".max_bytes')
        with messages.dans("en"):
            anglais = str(demandes.contrat(self.projet, "memory/requests/D-0001-x.md"))
        self.assertIn("- a request that relaxes a guardrail or changes an expected value names, in its text, each "
                      "guardrail key (`budgets.\"<file>\".max_bytes`) or test function it covers: its approval "
                      "authorizes only what it names;", anglais)


class TestUneDemandeQuiAutorise(unittest.TestCase):
    """D-0040 (B-0081) : une demande aux réponses `tout`, `compatibilite-seule`
    et `refuser` nommait les tests à supprimer ; la réponse `tout` n'en
    autorisait aucun, et rien ne l'avait dit à la rédaction."""

    def setUp(self):
        import shutil
        import tempfile
        import tomllib

        self.racine = Path(tempfile.mkdtemp(prefix="socle-demande-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        (self.racine / "tests").mkdir()
        (self.racine / "tests/test_parser.py").write_text(
            "import unittest\n\n\nclass T(unittest.TestCase):\n    def test_tolerance(self):\n"
            "        self.assertEqual(2 * 2, 4)\n")
        adaptateur = tomllib.loads((Path(demandes.__file__).parent / "adapters/python.toml").read_text())
        self.projet = config.Projet(racine=self.racine, adaptateur=adaptateur,
                                    garde_fous={"mutation": {"caps": {"parser.rs": {"max": 3}}}})

    def _sans_valider(self, texte):
        return texte.replace("- `valider` — le plafond passe à 5.", "- `relever` — le plafond passe à 5.")

    def test_qui_nomme_un_test_sans_proposer_valider_est_refusee(self):
        texte = self._sans_valider(CONFORME.replace("pourraient changer ses performances.",
                                                    "pourraient changer ses performances (`test_tolerance`)."))
        self.assertEqual(demandes.gestes_nommes(_demande(texte), self.projet), ["test_tolerance"])
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("`test_tolerance`", fautes[0])
        self.assertIn("ne propose pas `valider`", fautes[0])

    def test_qui_nomme_une_cle_des_seuils_sans_proposer_valider_est_refusee(self):
        texte = self._sans_valider(CONFORME.replace("de 3 à 5.\n\n## Contexte",
                                                    'de 3 à 5 (`mutation.caps."parser.rs".max`).\n\n## Contexte'))
        fautes = demandes.linter(_demande(texte), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn('`mutation.caps."parser.rs".max`', fautes[0])

    def test_qui_propose_valider_ou_ne_nomme_rien_passe(self):
        """D-0053 : une demande qui ne nomme rien propose elle aussi `valider`,
        réponse de base de toute demande ; sans lui, elle est refusée pour
        cela seul, pas au titre d'un test qu'elle nommerait."""
        nomme = CONFORME.replace("pourraient changer ses performances.",
                                 "pourraient changer ses performances (`test_tolerance`).")
        self.assertEqual(demandes.linter(_demande(nomme), self.projet), [])
        fautes = demandes.linter(_demande(self._sans_valider(CONFORME)), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("réponses de base", fautes[0])
        # Un mot qui contient le nom d'un test sans l'être ne compte pas.
        voisin = self._sans_valider(CONFORME.replace("pourraient changer ses performances.",
                                                     "pourraient changer ses performances (`test_tolerance_2`)."))
        fautes = demandes.linter(_demande(voisin), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertNotIn("test_tolerance", fautes[0])

    def test_les_reponses_de_base_sont_les_memes_dans_toute_demande(self):
        """D-0053 : le pilote demandait « approuver » où ce dépôt demande
        `valider` ; une demande de choix ajoute ses options aux réponses de
        base."""
        choix = CONFORME.replace("- `refuser` — j'écris les tests.\n",
                                 "- `refuser` — j'écris les tests.\n- `relever` — le plafond passe à 4.\n")
        self.assertEqual(demandes.linter(_demande(choix), self.projet), [])
        sans_refuser = CONFORME.replace("- `refuser` — j'écris les tests.", "- `tester` — j'écris les tests.")
        fautes = demandes.linter(_demande(sans_refuser), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("`refuser`", fautes[0])
        synonyme = CONFORME.replace("- `refuser` — j'écris les tests.\n",
                                    "- `refuser` — j'écris les tests.\n- `Approuver` — le plafond passe à 5.\n")
        fautes = demandes.linter(_demande(synonyme), self.projet)
        self.assertEqual(len(fautes), 1)
        self.assertIn("`Approuver` double la réponse de base `valider`", fautes[0])
        # Une demande retirée n'attend plus de réponse.
        retiree = sans_refuser.replace("> date : 2026-10-10", "> date : 2026-10-10 · retirée : sans objet")
        self.assertEqual(demandes.linter(_demande(retiree), self.projet), [])


class TestReponse(unittest.TestCase):
    def test_reponse_gelee(self):
        d = _demande(CONFORME)
        d.reponse = {"reponse": "refuser", "empreinte": "sha256:" + demandes.outils.sha256(CONFORME)}
        self.assertEqual(demandes.verifier_reponse(d), [])
        d.texte = CONFORME + "\nAjout après coup.\n"
        self.assertTrue(any("gelée" in f for f in demandes.verifier_reponse(d)))

    def test_reponse_hors_liste(self):
        d = _demande(CONFORME)
        d.reponse = {"reponse": "peut-etre", "empreinte": "sha256:" + demandes.outils.sha256(CONFORME)}
        self.assertTrue(any("absente des réponses possibles" in f for f in demandes.verifier_reponse(d)))


if __name__ == "__main__":
    unittest.main()


class TestSeance(unittest.TestCase):
    """Une décision prise en séance : la question que l'humain a lue dans la
    conversation, et sa réponse mot pour mot, dans le registre des demandes ;
    `--about` y nomme le document qu'elle approuve."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-seance-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.racine, check=True)
        (self.racine / "calc.py").write_text("X = 1\n")
        self.spec = "docs/spec-triple.md"
        (self.racine / "docs").mkdir()
        (self.racine / self.spec).write_text("# Ajouter triple\n")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        subprocess.run(["git", "add", "-A"], cwd=self.racine, check=True)
        self.projet = config.Projet.charger(self.racine)

    def approuver(self, sujet=None):
        return demandes.ecrire_seance(self.projet, "Approuver la spec de triple", "Tu approuves la spec ?",
                                      "valider", "Théo", "2026-10-19", "conversation", "Oui, approuvé.",
                                      sujet or self.spec)

    def test_ecrire_seance_pose_la_question_et_sa_reponse(self):
        chemin, reponse = self.approuver()
        d = next(x for x in demandes.toutes(self.racine) if x.chemin == chemin)
        self.assertTrue(d.seance)
        self.assertTrue(d.validee)
        self.assertEqual(d.sujet[0], self.spec)
        self.assertIn("Tu approuves la spec ?", d.texte)
        self.assertTrue((self.racine / reponse).is_file())
        self.assertEqual(demandes.verifier_reponse(d), [])
        self.assertIsNone(demandes.illisible(self.projet, d))
        self.assertTrue(d.accepte("approuver et continuer"))

    def test_ecrire_seance_refuse_un_titre_qui_cite_seul_un_identifiant(self):
        """B-0103 : refusé après coup, le titre ne se corrige plus ; il se juge
        avant d'écrire."""
        self.assertEqual(demandes.titre_sans_preuve("Retirer B-0001", "Retirer l'outil ?"), ["B-0001"])
        self.assertEqual(demandes.titre_sans_preuve("Retirer B-0001", "Retirer B-0001 ?"), [])
        self.assertEqual(demandes.titre_sans_preuve("Retirer B-0001@0123abcd", "Retirer l'outil ?"), [])
        with self.assertRaises(ValueError):
            demandes.ecrire_seance(self.projet, "Approuver la spec et B-0001", "Tu approuves la spec ?", "valider",
                                   "Théo", "2026-10-19", "conversation", "Oui, approuvé.")
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])

    def test_une_seance_se_consigne_sous_une_reponse_de_base_ou_une_option_nommee(self):
        """D-0053 : « oui », « principe-valide », « approuver » faisaient
        chacun leur vocabulaire ; le texte exact reste dans la citation."""
        self.assertTrue(demandes.reponse_de_seance("valider", "Tu approuves la spec ?"))
        self.assertTrue(demandes.reponse_de_seance("approve", "Tu approuves la spec ?"))
        self.assertTrue(demandes.reponse_de_seance("branche-neuve", "`branche-neuve` ou `rejouer` ?"))
        self.assertFalse(demandes.reponse_de_seance("approuver", "Tu approuves la spec ?"))
        with self.assertRaises(ValueError):
            demandes.ecrire_seance(self.projet, "Approuver la spec de triple", "Tu approuves la spec ?", "oui",
                                   "Théo", "2026-10-19", "conversation", "Oui, approuvé.")
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])

    def test_une_seance_relayee_sans_citation_est_refusee(self):
        with self.assertRaises(ValueError):
            demandes.ecrire_seance(self.projet, "Approuver la spec de triple", "", "valider", "Théo", "2026-10-19",
                                   "conversation", "")
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])

    def test_une_seance_sans_reponse_est_hors_contrat(self):
        chemin, reponse = self.approuver()
        (self.racine / reponse).unlink()
        d = next(x for x in demandes.toutes(self.racine) if x.chemin == chemin)
        self.assertTrue(any("séance" in f for f in demandes.linter(d, self.projet)))

    def test_cmd_decision_nomme_le_document_approuve_et_refuse_un_chemin_absent(self):
        import argparse
        from socle import cli

        citation = self.racine.parent / f"{self.racine.name}-citation.txt"
        citation.write_text("Oui, approuvé.", encoding="utf-8")
        self.addCleanup(citation.unlink)

        def decision(about):
            args = argparse.Namespace(root=str(self.racine), question="Approuver la spec de triple",
                                      answer="valider", question_file=None, about=about, by="Théo", relayed=True,
                                      quote=None, quote_file=str(citation))
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return cli.cmd_decision(args)

        self.assertEqual(decision("docs/absente.md"), 2)
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])
        self.assertEqual(decision(self.spec), 0)
        d = next(x for x in demandes.toutes(self.racine) if x.seance)
        self.assertEqual(d.sujet[0], self.spec)

    def test_le_hook_refuse_une_decision_que_l_agent_ne_relaie_pas(self):
        h = hooks.COMMANDES_HUMAINES.search("python3 .socle/socle decision 'Approuver la spec x' valider")
        self.assertIsNotNone(h)
        self.assertEqual(h.group(0), "decision")


class TestDecisionDonnee(unittest.TestCase):
    """B-0185 : une décision que l'humain donne de lui-même, sans qu'on la
    lui ait demandée, se consigne sans question inventée ni réponse de base
    à choisir, son texte exact gardé ; elle autorise ce qu'elle nomme comme
    une demande validée."""

    TEXTE = "Supprime test_tolerance, il ne sert plus, et passe le plafond de mutation à 2."

    setUp = TestSeance.setUp

    def donner(self, titre="Supprimer test_tolerance et resserrer le plafond de mutation", texte=TEXTE,
               canal="conversation"):
        return demandes.ecrire_decision_donnee(self.projet, titre, texte, "Théo", "2026-11-20", canal)

    def decision(self, chemin):
        return next(x for x in demandes.toutes(self.racine) if x.chemin == chemin)

    def test_elle_garde_le_texte_exact_sans_question_ni_reponse_a_choisir(self):
        chemin, reponse = self.donner()
        d = self.decision(chemin)
        self.assertTrue(d.seance)
        self.assertTrue(d.donnee)
        self.assertTrue(d.validee)
        self.assertIn("## Décision donnée\n\n" + self.TEXTE + "\n", d.texte)
        self.assertNotIn("Question posée", d.texte)
        self.assertEqual(d.reponse["reponse"], "valider")
        self.assertEqual(d.reponse["citation"], self.TEXTE)
        self.assertEqual(d.reponse["canal"], "conversation")
        self.assertEqual(demandes.verifier_reponse(d), [])
        self.assertIsNone(demandes.illisible(self.projet, d))
        # Une décision en séance, posée sur une question, ne l'est pas.
        chemin, _ = demandes.ecrire_seance(self.projet, "Approuver la spec de triple", "Tu approuves la spec ?",
                                           "valider", "Théo", "2026-11-20", "conversation", "Oui.")
        self.assertFalse(self.decision(chemin).donnee)

    def test_l_humain_la_consigne_lui_meme_sans_citation_dans_la_reponse(self):
        chemin, _ = self.donner(canal="terminal")
        d = self.decision(chemin)
        self.assertTrue(d.validee)
        self.assertNotIn("citation", d.reponse)
        self.assertIn(self.TEXTE, d.texte)

    def test_sans_texte_ou_titre_trop_court_ou_qui_cite_seul_un_identifiant_refusee(self):
        for titre, texte in (("Supprimer test_tolerance", " "), ("Supprimer", self.TEXTE),
                             ("Supprimer test_tolerance, comme B-0001 le veut", self.TEXTE)):
            with self.assertRaises(ValueError):
                self.donner(titre, texte)
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])
        chemin, _ = self.donner("Fermer B-0001 sans test", "Ferme B-0001, il ne sert plus.")
        self.assertTrue(self.decision(chemin).validee)
        # Ce que l'humain cite, recopié, n'a pas à prouver sa lecture.
        from socle import checks_memory

        self.assertNotIn("B-0001", checks_memory.sans_question_de_seance(self.decision(chemin).entree.texte))

    def test_elle_autorise_ce_qu_elle_nomme_comme_une_demande_validee(self):
        import types

        from socle import checks_ratchet, checks_tests

        self.donner()
        ctx = types.SimpleNamespace(validations=demandes.validations_ajoutees(self.racine, None, None))
        self.assertEqual(len(ctx.validations), 1)
        ident = ctx.validations[0].id
        self.assertEqual(checks_tests._justifie(ctx, "test_tolerance"), f"validé par {ident}")
        self.assertEqual(checks_ratchet._valide_par(ctx, "plafond de mutation").id, ident)
        self.assertIsNone(checks_ratchet._valide_par(ctx, "test_double"))

    def test_cmd_decision_unprompted_consigne_et_refuse_une_reponse_ou_une_question(self):
        import argparse

        from socle import cli

        citation = self.racine.parent / f"{self.racine.name}-donnee.txt"
        citation.write_text(self.TEXTE, encoding="utf-8")
        self.addCleanup(citation.unlink)

        def decision(answer=None, question_file=None, unprompted=True):
            args = argparse.Namespace(root=str(self.racine), question="Supprimer test_tolerance, il ne sert plus",
                                      answer=answer, question_file=question_file, about=None, by="Théo",
                                      relayed=True, quote=None, quote_file=str(citation), unprompted=unprompted)
            erreur = io.StringIO()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreur):
                return cli.cmd_decision(args), erreur.getvalue()

        self.assertEqual(decision("valider")[0], 2)
        self.assertEqual(decision(question_file=str(citation))[0], 2)
        code, erreur = decision(unprompted=False)
        self.assertEqual(code, 2)
        self.assertIn("--unprompted", erreur)
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])
        self.assertEqual(decision()[0], 0)
        d = next(x for x in demandes.toutes(self.racine) if x.seance)
        self.assertTrue(d.donnee and d.validee)
        self.assertIn(self.TEXTE, d.texte)

    def test_la_ligne_de_commande_prend_unprompted_sans_reponse(self):
        from socle import cli

        args = cli.analyseur()[0].parse_args(["decision", "Supprimer test_tolerance, il ne sert plus", "--unprompted",
                                           "--relayed", "--by", "Théo", "--quote", "Supprime-le."])
        self.assertTrue(args.unprompted)
        self.assertIsNone(args.answer)


class TestRenvoyeeRemplacee(unittest.TestCase):
    """B-0344 : D-0160, renvoyée faute de contexte, restait listée « à
    réécrire » par l'état quand D-0174, qui la cite dans ses éléments cités,
    la remplaçait déjà, répondue et gelée : une session neuve pouvait la
    réécrire une seconde fois."""

    A_REECRIRE = "RENVOYÉE (contexte insuffisant) : D-0001"

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-renvoyee-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.racine, check=True)
        (self.racine / "calc.py").write_text("X = 1\n")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        self.projet = config.Projet.charger(self.racine)

    def poser(self, num: int, cites: str = "", renvoyee: bool = False):
        texte = CONFORME.replace("D-0004", f"D-{num:04d}").replace("## Éléments cités\n\n",
                                                                   f"## Éléments cités\n\n{cites}")
        chemin = self.racine / f"memory/requests/D-{num:04d}-plafond.md"
        chemin.write_text(texte, encoding="utf-8")
        if renvoyee:
            chemin.with_name(chemin.name[: -len(".md")] + ".answer.toml").write_text(
                'reponse = "contexte-insuffisant"\n', encoding="utf-8")

    def etat(self) -> str:
        from socle import state as etat

        return etat.calculer(config.Projet.charger(self.racine), contenus=False)

    def test_une_renvoyee_qu_une_autre_cite_n_est_plus_a_reecrire(self):
        self.poser(1, renvoyee=True)
        self.assertIn(self.A_REECRIRE, self.etat())
        self.poser(2, "- D-0001@0123abcd — la demande précédente, renvoyée faute de contexte, que celle-ci "
                      "remplace.\n")
        self.assertNotIn(self.A_REECRIRE, self.etat())

    def test_une_renvoyee_que_rien_ne_cite_reste_a_reecrire(self):
        self.poser(1, renvoyee=True)
        self.poser(2)
        self.assertIn(self.A_REECRIRE, self.etat())

    def test_une_renvoyee_qui_se_cite_elle_meme_reste_a_reecrire(self):
        self.poser(1, "- D-0001 — cette demande même, que la réponse a renvoyée faute de contexte.\n",
                   renvoyee=True)
        self.assertIn(self.A_REECRIRE, self.etat())

    def test_les_elements_cites_d_une_demande_anglaise_comptent(self):
        """Un projet anglais écrit la section « Cited elements »."""
        texte = CONFORME.replace("## Éléments cités\n\n", "## Cited elements\n\n- D-0001 — the earlier request, "
                                                          "returned for lack of context, that this one replaces.\n")
        self.assertIn("D-0001", demandes.citees_par_une_autre([_demande(texte)]))
        self.assertNotIn("D-0001", demandes.citees_par_une_autre([_demande(CONFORME)]))
