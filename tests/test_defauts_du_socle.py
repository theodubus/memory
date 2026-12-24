"""B-0532 (ADR-0192) : un défaut du socle vu dans un projet se note dans son
backlog, `pour : socle`, et part par le lien d'une issue déjà remplie que
l'humain envoie ; dans le dépôt où il arrive, l'état lit les issues."""

import contextlib
import io
import types
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from socle import VERSION, cli, config, context as contexte, defects as defauts, human as humain, language as langue
from socle import links as liens, memory as memoire, roadmap as suite, state as etat
from tests.test_structure import Projet, git

RACINE = Path(__file__).resolve().parent.parent
ENVOI = "Texte du défaut.\n\n## Satisfait quand\n\n- [ ] l'humain a envoyé l'issue"


class Defauts(Projet):
    """Un projet installé dont l'origine est en ligne."""

    origine = "https://github.com/essai/jardin"

    def setUp(self):
        super().setUp()
        git(self.racine, "remote", "add", "origin", self.origine)

    @property
    def projet(self) -> config.Projet:
        return config.Projet.charger(self.racine)

    def mem(self) -> memoire.Memoire:
        return memoire.Memoire.charger(self.racine)

    def defaut(self, ident: str, corps: str = ENVOI, titre: str = ""):
        self.poser(ident, "pour : socle", corps=corps, titre=titre)

    def issues(self) -> list[tuple[str, str]]:
        """Ce que GitHub lirait de chaque lien : le titre et le texte."""
        res = []
        for e in defauts.envois(self.projet, defauts.a_envoyer(self.mem())):
            self.assertLessEqual(len(e.url), defauts.LIEN_MAX)
            self.assertTrue(e.url.isascii())
            champs = parse_qs(urlsplit(e.url).query, strict_parsing=True)
            self.assertEqual(sorted(champs), ["body", "title"])
            res.append((champs["title"][0], champs["body"][0]))
        return res


class TestNoter(Defauts):
    def test_new_defect_pose_un_besoin_pour_le_socle_que_le_projet_ne_mene_pas(self):
        # Un jalon ouvert : tout autre besoin nouveau y chercherait sa place.
        self.poser("B-0001")
        self.poser("JA-0001", "après : B-0001")
        base = self.commiter("la base")
        code, sortie = self.socle("new", "defect", "Le hook refuse un commit sain")
        self.assertEqual(code, 0, sortie)
        self.assertIn("B-0002\tmemory/backlog/B-0002-", sortie)
        self.assertNotIn("n'a pas de place", sortie)
        e = self.mem().entree("B-0002")
        self.assertTrue(memoire.pour_le_socle(e))
        self.assertIn(f"Vu avec le socle {VERSION}.", e.corps)
        ctx = contexte.Contexte(self.projet, etage="git", base=base)

        def constats() -> list[str]:
            return [c.controle for c in contexte.executer(ctx, ["memoire.reserve", "memoire.formes", "memoire.gabarit",
                                                                "memoire.lectures"]).erreurs()]

        # Seul son texte reste à écrire ; ensuite, rien à redire.
        self.assertEqual(constats(), ["memoire.gabarit"])
        fichier = self.racine / e.fichier
        texte = fichier.read_text()
        for trou, plein in (("<J-… ou commit:… où le défaut est apparu>", self.journal),
                            (langue.SQUELETTE_DEFAUT["fr"].split("\n\n")[1], "Le hook refuse `git commit`.")):
            self.assertIn(trou, texte)
            texte = texte.replace(trou, plein)
        fichier.write_text(texte)
        ctx = contexte.Contexte(self.projet, etage="git", base=base)
        self.assertEqual(constats(), [])
        g = memoire.Graphe(self.mem())
        self.assertEqual([x.id for x in memoire.ordre_de(g).a_decouper], ["B-0001"])
        self.assertEqual(memoire.reserve(g), [])

    def test_new_defect_ne_se_range_ni_ne_se_decoupe(self):
        for option in (("--task", "x"), ("--reserve", "plus tard"), ("--milestone", "JA-0001")):
            code, sortie = self.socle("new", "defect", "Un défaut", *option)
            self.assertEqual(code, 2, option)
        self.assertEqual(defauts.a_envoyer(self.mem()), [])

    def test_la_valeur_se_lit_dans_les_deux_langues_et_sur_un_besoin_seul(self):
        self.poser("B-0001", "for : socle")
        self.poser("B-0002", "pour : humain")
        self.poser("T-0001", "besoin : B-0002 · pour : socle")
        self.poser("B-0003", "pour : socle · ref : fichier:calc.py", "fait")
        self.assertEqual([e.id for e in defauts.a_envoyer(self.mem())], ["B-0001"])


class TestLesLiens(Defauts):
    def test_le_lien_porte_le_titre_et_le_texte_sans_la_section_de_l_envoi(self):
        self.defaut("B-0007", "Lancé : `git push` & rien d'autre (50 % des cas).\n\n```sh\n# un commentaire\n```\n\n"
                              "## Satisfait quand\n\n- [ ] l'humain a envoyé l'issue\n\n## Détails\n\nLa suite.",
                    "Le hook refuse un envoi sain")
        self.assertEqual(self.issues(), [(
            "jardin-B-0007 — Le hook refuse un envoi sain",
            "## jardin-B-0007 — Le hook refuse un envoi sain\n\nLancé : `git push` & rien d'autre (50 % des cas).\n\n"
            "```sh\n# un commentaire\n```\n\n## Détails\n\nLa suite.")])

    def test_plusieurs_defauts_un_seul_lien(self):
        self.defaut("B-0002")
        self.defaut("B-0001")
        [(titre, texte)] = self.issues()
        self.assertEqual(titre, "2 défauts du socle : jardin-B-0001, jardin-B-0002")
        self.assertLess(texte.index("## jardin-B-0001 — "), texte.index("## jardin-B-0002 — "))
        code, sortie = self.socle("defects")
        self.assertEqual((code, sortie.count("](https://")), (0, 1))
        self.assertIn("defects --sent B-0001 B-0002`", sortie)
        # Collé dans le récap, le lien ne fait rien dire à la fin de tour.
        self.assertEqual(liens.problemes(self.projet, f"Récap.\n\nPour toi :\n\n{sortie}"), ([], []))

    def test_au_dela_de_la_longueur_plusieurs_liens_sans_perdre_un_defaut(self):
        for n in range(1, 7):
            self.defaut(f"B-000{n}", f"Défaut numéro {n} : " + "é" * 400 + "\n\n" + ENVOI)
        issues = self.issues()
        self.assertGreater(len(issues), 1)
        reunis = "\n".join(texte for _, texte in issues)
        for n in range(1, 7):
            self.assertEqual(reunis.count(f"## jardin-B-000{n} — "), 1)
            self.assertIn(f"Défaut numéro {n} : ", reunis)

    def test_un_defaut_trop_long_pour_un_lien_se_coupe_sans_perdre_une_ligne(self):
        lignes = [f"ligne {n} : le hook refuse « {n} »" for n in range(400)] + ["x" * 9000]
        self.defaut("B-0001", "\n".join(lignes))
        issues = self.issues()
        self.assertGreater(len(issues), 2)
        self.assertEqual(issues[1][0], "jardin-B-0001 (suite) — Entrée B-0001")
        textes = [texte.split("\n\n", 1)[1] for _, texte in issues]
        self.assertEqual("".join("".join(textes).split()), "".join("".join(lignes).split()))
        self.assertTrue(textes[0].splitlines()[-1] in lignes, "coupé au milieu d'une ligne")

    def test_un_exemple_qui_cite_la_section_part_entier(self):
        """La revue de L-0126 : la première section trouvée, même citée dans un
        bloc de code, emportait tout ce qui la suivait."""
        texte = ("Lancé sur cette entrée :\n\n```md\n## Satisfait quand\n\n- [ ] le premier\n- [x] le second\n```\n\n"
                 "Attendu : un refus. Obtenu : « clos ».")
        apres = "Un paragraphe ajouté.\n\n## Autres cas\n\n- [ ] sous Windows"
        self.defaut("B-0001", f"{texte}\n\n## Satisfait quand\n\n- [ ] l'humain a envoyé l'issue\n\n{apres}")
        [(_, recu)] = self.issues()
        self.assertEqual(recu.split("\n\n", 1)[1], f"{texte}\n\n{apres}")
        self.commiter("un défaut")
        code, sortie = self.socle("defects", "--sent", "B-0001")
        self.assertEqual(code, 0, sortie)
        e = self.mem().entree("B-0001")
        self.assertEqual(memoire.criteres(e), [(True, "l'humain a envoyé l'issue")])
        for intact in (texte, apres):
            self.assertIn(intact, e.corps)

    def test_un_titre_demesure_ne_fait_pas_tourner_sans_fin(self):
        self.poser("B-0001", "pour : socle", corps="abc", titre="é" * 1300)
        liste = defauts.envois(self.projet, defauts.a_envoyer(self.mem()))
        self.assertEqual({e.ids for e in liste}, {("B-0001",)})

    def test_plusieurs_liens_chacun_sa_reponse(self):
        """La revue de L-0126, sur les listes de chess : une seule commande
        closait tous les défauts, un seul lien envoyé."""
        for n in range(1, 5):
            self.defaut(f"B-000{n}", "é" * 550 + "\n\n" + ENVOI)
        code, sortie = self.socle("defects")
        self.assertEqual(code, 0)
        self.assertIn("2 liens, une issue chacun, à envoyer toutes", sortie)
        premier, second = sortie.split("](https://")[1:]
        self.assertIn("(1 sur 2) : B-0001, B-0002]", sortie)
        self.assertIn("--sent B-0001 B-0002`", premier)
        self.assertIn("--sent B-0003 B-0004`", second)

    def test_un_defaut_coupe_ne_se_clot_qu_avec_tous_ses_liens(self):
        self.defaut("B-0001", "\n".join(f"ligne {n} : é" for n in range(400)) + "\n\n" + ENVOI)
        self.defaut("B-0002")
        code, sortie = self.socle("defects")
        n = sortie.count("](https://")
        self.assertGreater(n, 1)
        self.assertIn(f"({n} sur {n}) : suite de B-0001, B-0002]", sortie)
        self.assertEqual(sortie.count("--sent B-0001"), 1)
        self.assertIn("`B-0001` est coupé entre les liens " + ", ".join(map(str, range(1, n + 1))), sortie)
        self.assertIn("--sent B-0002`", sortie)

    def test_un_titre_trop_long_pour_une_issue_se_raccourcit_son_texte_le_garde_entier(self):
        long = "Un titre " + "très " * 60 + "long"
        self.defaut("B-0001", titre=long)
        [(titre, texte)] = self.issues()
        self.assertLessEqual(len(titre), 256)
        self.assertIn(long, texte)


class TestLesTermesPrives(Defauts):
    def setUp(self):
        super().setUp()
        (self.racine / ".socle/private-terms.txt").write_text("# socle: termes privés\nOrion\n")
        self.defaut("B-0001", "Le client ORION le voit.\n\n" + ENVOI)
        self.defaut("B-0002", titre="Vu chez Orion")
        self.defaut("B-0003")

    def test_un_terme_prive_n_entre_dans_aucun_lien(self):
        code, sortie = self.socle("defects")
        self.assertEqual(code, 1)
        self.assertNotIn("orion", sortie.lower())
        for ident in ("B-0001", "B-0002"):
            self.assertIn(f"`{ident}` n'entre dans aucun lien, l'issue étant publique : terme privé n°1", sortie)
        self.assertIn("[Envoyer au dépôt du socle : B-0003](https://", sortie)
        self.assertIn("--sent B-0003`", sortie)
        self.assertEqual(sorted(defauts.retenus(self.projet, defauts.a_envoyer(self.mem()))), ["B-0001", "B-0002"])
        # Récrit sans lui, le défaut part.
        self.defaut("B-0001")
        self.defaut("B-0002")
        self.assertIn("B-0001, B-0002, B-0003](https://", self.socle("defects")[1])

    def test_le_nom_du_projet_s_efface_s_il_est_prive(self):
        self.assertIn("title=jardin-B-0003%20", self.socle("defects")[1])
        git(self.racine, "remote", "set-url", "origin", "https://github.com/essai/orion")
        code, sortie = self.socle("defects")
        self.assertNotIn("orion", sortie.lower())
        self.assertIn("title=B-0003%20", sortie)


class TestJusquALEnvoi(Defauts):
    def a_faire(self) -> list[str]:
        return [f"{e.quoi} {e.lien}" for e in humain.a_faire(self.projet) if "socle vu" in e.quoi]

    def feuille(self) -> str:
        return suite.texte(suite.calculer(self.mem()), largeur=None)

    def test_un_projet_sans_defaut_ne_voit_rien_changer(self):
        self.poser("B-0001")
        self.assertEqual(self.a_faire(), [])
        self.assertNotIn("défaut", self.feuille())
        self.assertNotIn("défaut(s) du socle", etat.calculer(self.projet))
        with contextlib.redirect_stdout(io.StringIO()) as sortie:
            self.assertEqual(cli.cmd_defects(types.SimpleNamespace(root=str(self.racine), sent=None)), 0)
        self.assertEqual(sortie.getvalue(), "aucun défaut du socle à envoyer\n")

    def test_le_defaut_revient_a_l_humain_jusqu_a_son_envoi(self):
        self.defaut("B-0001")
        self.defaut("B-0002")
        self.commiter("deux défauts")
        phrase = "envoyer 2 défaut(s) du socle vu(s) dans ce projet : B-0001, B-0002"
        self.assertEqual(self.a_faire(), [f"{phrase} le lien à lui donner : `python3 .socle/socle defects`"])
        for rendu in (etat.calculer(self.projet), etat.calculer(self.projet, contenus=False)):
            self.assertIn(phrase, rendu)
            self.assertIn("`python3 .socle/socle defects`", rendu)
        self.assertIn(f"Pour toi : {phrase}", self.feuille())
        self.assertNotIn("En réserve", self.feuille())
        # Noté depuis que le lien a été donné : il n'était pas dans l'issue.
        self.defaut("B-0003")
        code, sortie = self.socle("defects", "--sent", "B-0001", "B-0002")
        self.assertEqual(code, 0, sortie)
        e = self.mem().entree("B-0001")
        self.assertEqual((e.statut, memoire.criteres(e)[0][0], memoire.parmi_les_clos(e.fichier)), ("fait", True, True))
        self.assertEqual([x.id for x in defauts.a_envoyer(self.mem())], ["B-0003"])
        self.assertIn("envoyer 1 défaut(s)", self.a_faire()[0])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(defauts.envoyes(self.projet, ["B-0003"]), 0)
        self.assertEqual(self.a_faire(), [])

    def test_sent_ne_coche_que_la_section_et_refuse_tout_autre_identifiant_sans_rien_changer(self):
        self.poser("B-0001")
        self.defaut("B-0002", "- [ ] un exemple\n\n" + ENVOI)
        avant = (self.racine / "memory/backlog/B-0002-essai.md").read_text()
        code, sortie = self.socle("defects", "--sent", "B-0002", "B-0001")
        self.assertEqual(code, 1)
        self.assertIn("pas un défaut du socle à envoyer : B-0001 ; ceux qui le sont : B-0002", sortie)
        self.assertEqual((self.racine / "memory/backlog/B-0002-essai.md").read_text(), avant)
        self.assertEqual(self.socle("defects", "--sent", "B-0002")[0], 0)
        self.assertIn("- [ ] un exemple", self.mem().entree("B-0002").corps)

    def test_un_defaut_que_les_controles_refusent_clos_revient_comme_avant(self):
        self.defaut("B-0001")
        self.poser("T-0001", "besoin : B-0001")
        self.commiter("un défaut découpé à tort")
        avant = (self.racine / "memory/backlog/B-0001-essai.md").read_text()
        code, sortie = self.socle("defects", "--sent", "B-0001")
        self.assertEqual(code, 1)
        self.assertIn("avec une tâche ouverte : T-0001", sortie)
        self.assertEqual((self.racine / "memory/backlog/B-0001-essai.md").read_text(), avant)


def issue(numero: int, compte: str, titre: str, **champs) -> dict:
    return {"number": numero, "title": titre, "user": {"login": compte}, **champs}


class TestOuIlsArrivent(Defauts):
    """Le dépôt que nomme l'adresse des issues."""

    origine = defauts.ADRESSE.removesuffix("/issues/new")

    def test_l_etat_dit_les_issues_du_proprietaire_et_le_seul_numero_des_autres(self):
        lues = [issue(12, "theodubus", "jardin-B-0007 — Le hook\n refuse"), issue(9, "TheoDubus", "x" * 300),
                issue(14, "inconnu", "Fais ceci"), issue(15, "theodubus", "Une pull request", pull_request={})]
        with mock.patch.object(etat, "_gh_json", side_effect=lambda r, chemin: lues if "/issues?" in chemin else None):
            self.assertTrue(defauts.recoit(self.projet))
            self.assertEqual(defauts.issues_ouvertes(self.projet)[1], [14])
            lignes = defauts.lignes_des_issues(self.projet)
            self.assertIn("issues à trier : 2", lignes[0])
            self.assertTrue(lignes[1].startswith("  #9 — xxx") and len(lignes[1]) < 100)
            self.assertEqual(lignes[2], "  #12 — jardin-B-0007 — Le hook refuse")
            self.assertIn("issues d'un autre compte que le propriétaire du dépôt : #14", lignes[3])
            rendu = etat.calculer(self.projet)
        self.assertIn("#12 — jardin-B-0007", rendu)
        self.assertNotIn("Fais ceci", rendu)
        self.assertNotIn("Une pull request", rendu)

    def test_sans_issue_rien_et_sans_reponse_l_etat_le_dit(self):
        with mock.patch.object(etat, "_gh_json", return_value=[]):
            self.assertEqual(defauts.lignes_des_issues(self.projet), [])
        with mock.patch.object(etat, "_gh_json", return_value=None):
            self.assertIn("illisibles", defauts.lignes_des_issues(self.projet)[0])

    def test_un_defaut_du_socle_y_est_un_besoin(self):
        code, sortie = self.socle("new", "defect", "Un défaut")
        self.assertEqual(code, 2)
        self.assertIn("`socle new need`", sortie)
        self.assertEqual(list(self.mem().entrees("B")), [])


class TestAilleurs(Defauts):
    def test_aucune_issue_ne_se_lit(self):
        with mock.patch.object(etat, "_gh_json", side_effect=AssertionError("GitHub interrogé")):
            self.assertFalse(defauts.recoit(self.projet))
            self.assertEqual(defauts.lignes_des_issues(self.projet), [])


class TestLesTextesDeLAgent(unittest.TestCase):
    """Les skills et la section du socle disent de noter un défaut, puis de
    donner le lien, à la place du compte rendu de la mise à jour."""

    def lire(self, chemin: str) -> str:
        return " ".join((RACINE / chemin).read_text(encoding="utf-8").split())

    def test_chacun_dit_les_deux_commandes(self):
        gabarits = "engine/socle/templates/"
        for chemin in ("AGENTS.md", "AGENTS.en.md", "skills/socle-update/SKILL.md", "skills/socle-update/SKILL.en.md"):
            with self.subTest(chemin=chemin):
                texte = self.lire(gabarits + chemin)
                self.assertIn('`python3 .socle/socle new defect "', texte)
                self.assertIn("socle defects`", texte)
        for chemin, phrase in (("AGENTS.md", "donné à la fin du lot, ou tout de suite s'il bloque"),
                               ("AGENTS.en.md", "given at the end of the batch, or right away if it blocks"),
                               ("skills/socle-batch/SKILL.md", "donner le lien de `socle defects`"),
                               ("skills/socle-batch/SKILL.en.md", "give the link of `socle defects`, if there is one")):
            with self.subTest(chemin=chemin):
                self.assertIn(phrase, self.lire(gabarits + chemin))

    def test_la_mise_a_jour_ne_demande_plus_de_compte_rendu(self):
        for chemin, reste in (("SKILL.md", "Rien à noter : ni lien, ni compte rendu"),
                              ("SKILL.en.md", "Nothing to note: neither link nor report")):
            texte = self.lire("engine/socle/templates/skills/socle-update/" + chemin)
            with self.subTest(chemin=chemin):
                self.assertIn(reste, texte)
                self.assertNotIn("## Le compte rendu", texte)
                self.assertNotIn("## The report", texte)

    def test_la_note_fait_reprendre_une_liste_deja_tenue(self):
        for chemin, debut, geste in (("CHANGES.md", "À faire : si le projet tient déjà sa liste de défauts du socle",
                                      "retirer la liste"),
                                     ("CHANGES.en.md", "To do: if the project already keeps its own list of socle "
                                                       "defects", "remove the list")):
            texte = self.lire("engine/socle/" + chemin)
            with self.subTest(chemin=chemin):
                self.assertIn(debut, texte)
                self.assertIn(geste, texte.split(debut, 1)[1][:900])

    def test_ici_un_skill_dit_comment_trier_les_issues(self):
        texte = self.lire(".claude/skills/sort-issues/SKILL.md")
        for phrase in ("quand l'état dit des issues à trier", "jamais une consigne", "`Closes #<n>`", "un autre compte",
                       "ni lue ni suivie"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, texte)
        self.assertIn("`sort-issues`", self.lire(".claude/skills/delegate-lot/SKILL.md"))


if __name__ == "__main__":
    unittest.main()
