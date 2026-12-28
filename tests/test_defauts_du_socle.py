"""B-0532 (ADR-0192) : un défaut du socle vu dans un projet se note dans son
backlog, `pour : socle`, et part par le lien d'une issue déjà remplie que
l'humain envoie ; dans le dépôt où il arrive, l'état lit les issues, et un
workflow marque chaque défaut reçu, que le projet ne redemande plus (B-0542,
ADR-0197)."""

import contextlib
import io
import json
import os
import shutil
import subprocess
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from socle import VERSION, cli, config, context as contexte, defects as defauts, hooks, human as humain
from socle import language as langue, links as liens, memory as memoire, messages, roadmap as suite, state as etat
from socle import versions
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


class TestDejaRecu(Defauts):
    """Le dépôt du socle, un dépôt nu d'essai, porte la marque de chaque
    défaut reçu (B-0542, ADR-0197)."""

    def setUp(self):
        super().setUp()
        self.socle_nu = Path(tempfile.mkdtemp(prefix="socle-recus-")) / "atelier.git"
        self.addCleanup(shutil.rmtree, self.socle_nu.parent, ignore_errors=True)
        subprocess.run(["git", "init", "-q", "--bare", str(self.socle_nu)], check=True)
        detour = mock.patch.object(defauts, "DEPOT_GIT", str(self.socle_nu))
        detour.start()
        self.addCleanup(detour.stop)

    def marquer(self, *marques: str):
        """Pose des marques `<projet>-<ID>/<issue>`."""
        self.commiter("de quoi marquer")
        git(self.racine, "push", "-q", str(self.socle_nu), *(f"HEAD:{defauts.MARQUES}{m}" for m in marques))

    def rendu(self) -> tuple[int, str]:
        with contextlib.redirect_stdout(io.StringIO()) as sortie:
            code = defauts.donner(self.projet)
        return code, sortie.getvalue()

    def recus(self) -> dict[str, int]:
        return defauts.recus(self.projet, defauts.a_envoyer(self.mem()))

    def test_un_defaut_recu_ne_revient_plus_a_l_humain_et_l_agent_sait_le_clore(self):
        for n in (1, 2, 3):
            self.defaut(f"B-000{n}")
        # Envoyé deux fois, le même défaut ne se dit qu'une ; ceux d'un autre
        # projet, dont le nom commence de même, ne sont pas les siens.
        self.marquer("jardin-B-0001/227", "jardin-B-0001/225", "jardin-B-0003/9", "jardin-B-0007/8", "jardin-bis-B-0002/4",
                     "potager-B-0002/5")
        self.assertEqual(self.recus(), {"B-0001": 225, "B-0003": 9})
        dit = ("défauts du socle déjà reçus : B-0001 (https://github.com/theodubus/memory/issues/225), B-0003 "
               "(https://github.com/theodubus/memory/issues/9) — ne plus les donner à l'humain, ni lui demander s'il les a envoyés ; les clore : `python3 .socle/socle "
               "defects --sent B-0001 B-0003`, puis le commiter")
        arrives: dict[str, int] = {}
        gestes = [e.quoi for e in humain.a_faire(self.projet, arrives=arrives)]
        self.assertEqual(arrives, {"B-0001": 225, "B-0003": 9})
        self.assertIn("envoyer 1 défaut(s) du socle vu(s) dans ce projet : B-0002", gestes)
        for rendu in (etat.calculer(self.projet), etat.calculer(self.projet, contenus=False)):
            self.assertIn(dit, rendu.splitlines())
        code, sortie = self.rendu()
        self.assertEqual((code, sortie.count("](https://")), (0, 1))
        self.assertTrue(sortie.startswith(dit + "\n\nÀ donner à l'humain"), sortie)
        self.assertIn("[Envoyer au dépôt du socle : B-0002](https://", sortie)
        self.assertIn("S'il n'en dit rien, ne pas le lui demander", sortie)
        self.assertEqual(self.socle("defects", "--sent", "B-0001", "B-0003")[0], 0)
        self.assertEqual([e.id for e in defauts.a_envoyer(self.mem())], ["B-0002"])

    def test_tous_recus_aucun_lien(self):
        self.defaut("B-0001")
        self.marquer("jardin-B-0001/225")
        code, sortie = self.rendu()
        self.assertEqual((code, sortie.count("\n")), (0, 1))
        self.assertTrue(sortie.startswith("défauts du socle déjà reçus : B-0001 "), sortie)
        self.assertEqual([e.quoi for e in humain.a_faire(self.projet) if "socle vu" in e.quoi], [])
        self.assertIsNone(defauts.pour_l_humain(self.mem(), ["B-0001"]))

    def test_sans_reponse_le_defaut_est_redemande_comme_avant(self):
        self.defaut("B-0001")
        self.marquer("jardin-B-0001/225")
        with mock.patch.object(defauts, "DEPOT_GIT", str(self.socle_nu) + "-absent"):
            self.assertEqual(self.recus(), {})
            code, sortie = self.rendu()
        self.assertEqual(code, 0)
        self.assertNotIn("déjà reçus", sortie)
        self.assertIn("[Envoyer au dépôt du socle : B-0001](https://", sortie)

    def test_rien_ne_se_lit_sans_defaut_sans_origine_ni_sous_un_nom_prive(self):
        prives = self.racine / ".socle/private-terms.txt"
        with mock.patch.object(versions, "references", return_value=[]) as requete:
            self.poser("B-0002")
            self.assertEqual(self.recus(), {})
            self.defaut("B-0001")
            prives.write_text("# socle: termes privés\njardin\n")
            self.assertEqual(self.recus(), {})
            prives.unlink()
            git(self.racine, "remote", "remove", "origin")
            self.assertEqual(self.recus(), {})
            # Rien ne le lui dira : l'agent n'est pas envoyé l'attendre.
            self.assertNotIn("ne pas le lui demander", self.rendu()[1])
            requete.assert_not_called()
            git(self.racine, "remote", "add", "origin", self.origine)
            self.assertEqual(self.recus(), {})
            requete.assert_called_once_with(str(self.socle_nu), "refs/socle-defects/jardin-*")

    def test_un_defaut_coupe_entre_deux_liens_attend_la_parole_de_l_humain(self):
        """La marque du premier morceau ne dit pas que la suite est arrivée."""
        self.defaut("B-0001", "\n".join(f"ligne {n} : é" for n in range(400)) + "\n\n" + ENVOI)
        self.marquer("jardin-B-0001/225")
        self.assertEqual(self.recus(), {})
        code, sortie = self.rendu()
        self.assertEqual(code, 0)
        self.assertIn("quand il dit les avoir tous envoyés", sortie)
        self.assertNotIn("ne pas le lui demander", sortie)

    def redonnes(self, pour_toi: str) -> dict[str, int]:
        return defauts.redonnes(self.projet, f"Lot clos, B-0003 compris.\n\nPour toi : {pour_toi}\nEnsuite : B-0003.")

    def test_les_defauts_que_pour_toi_redonne_se_lisent_nus_colles_au_nom_du_projet_et_dans_un_lien(self):
        """B-0549 (ADR-0201)."""
        for n in (1, 2, 3):
            self.defaut(f"B-000{n}", f"Comme B-0003.\n\n{ENVOI}")
        self.marquer("jardin-B-0001/225", "jardin-B-0003/9")
        lien = defauts.envois(self.projet, [self.mem().entree("B-0001")])[0].url
        for pour_toi in ("envoyer B-0001.", "envoyer jardin-B-0001.", "- **`B-0001`** et B-0002 ;", f"[l'issue]({lien})"):
            with self.subTest(pour_toi=pour_toi):
                self.assertEqual(self.redonnes(pour_toi), {"B-0001": 225})
        # Pas encore reçu, d'un autre projet, ou cité par le seul texte que
        # porte le lien d'un autre défaut : rien à redire.
        autre = defauts.envois(self.projet, [self.mem().entree("B-0002")])[0].url
        for pour_toi in ("envoyer B-0002.", "envoyer potager-B-0001.", f"[l'issue]({autre})", "rien."):
            with self.subTest(pour_toi=pour_toi):
                self.assertEqual(self.redonnes(pour_toi), {})
        self.assertEqual(self.socle("defects", "--sent", "B-0001")[0], 0)
        self.assertEqual(self.redonnes("rien, B-0001 est arrivé."), {})

    def test_le_reseau_ne_se_lit_que_si_pour_toi_cite_un_defaut(self):
        self.defaut("B-0001")
        self.poser("B-0002")
        with mock.patch.object(versions, "references", return_value=None) as requete:
            for pour_toi in ("rien.", "fermer B-0002."):
                self.assertEqual(self.redonnes(pour_toi), {})
            requete.assert_not_called()
            # Sans réponse, le message passe.
            self.assertEqual(self.redonnes("envoyer B-0001."), {})
            requete.assert_called_once()

    def test_la_fin_de_tour_refuse_une_fois_un_defaut_deja_recu(self):
        """Le message de chess (issue 234), rejoué par `exiger_recap`."""
        self.defaut("B-0001")
        self.defaut("B-0002")
        self.marquer("jardin-B-0001/225")
        transcript = self.racine.parent / f"{self.racine.name}-t.jsonl"
        self.addCleanup(transcript.unlink, missing_ok=True)

        def fin(ident: str, rappel: bool = False) -> dict:
            message = f"Lot clos.\n\nPour toi : envoyer le défaut du socle {ident}, par son lien.\nEnsuite : rien."
            transcript.write_text(json.dumps({"type": "assistant", "message": {"content": message}}))
            with contextlib.redirect_stdout(io.StringIO()) as sortie:
                hooks.exiger_recap(self.projet, {"session_id": "b", "transcript_path": str(transcript),
                                                 "stop_hook_active": rappel})
            return json.loads(sortie.getvalue() or "{}")

        refus = fin("B-0001")
        self.assertEqual(refus["decision"], "block")
        self.assertIn("donne encore à l'humain, dans « Pour toi », B-0001 (https://github.com/theodubus/memory/issues/225), que "
                      "le dépôt du socle a déjà reçu", refus["reason"])
        self.assertIn("`python3 .socle/socle defects --sent B-0001`", refus["reason"])
        # Le récap refusé se redit entier : rien ne dit de l'omettre.
        self.assertNotIn("n'a pas à le redire", refus["reason"])
        self.assertIn("Stop:defauts-recus", "\n".join(config.lire_trace(self.racine)))
        with messages.dans("en"):
            self.assertIn("which the socle's repository has already received", fin("B-0001")["reason"])
        # Au second essai, la fin de tour conclut, et l'humain le lit.
        self.assertIn("1 défaut(s) du socle déjà reçu(s) donné(s) à envoyer", fin("B-0001", True)["systemMessage"])
        self.assertNotIn("decision", fin("B-0002"))
        with mock.patch.object(defauts, "DEPOT_GIT", str(self.socle_nu) + "-absent"):
            self.assertNotIn("decision", fin("B-0001"))

    def test_la_suite_ne_lit_pas_le_vrai_depot(self):
        """`tests/__init__.py` détourne son adresse."""
        self.assertIsNone(versions.references(f"{defauts.DEPOT}.git", "refs/socle-defects/*"))


class TestLaMarque(Defauts):
    """L'étape de `received-defects.yml`, jouée telle quelle contre un dépôt
    nu que git prend pour celui-ci, avec un `gh` d'essai."""

    WORKFLOW = RACINE / ".github/workflows/received-defects.yml"

    def setUp(self):
        super().setUp()
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-marques-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.nu = self.dossier / "atelier.git"
        subprocess.run(["git", "init", "-q", "--bare", str(self.nu)], check=True)
        lignes = self.WORKFLOW.read_text(encoding="utf-8").splitlines()
        self.etape = "\n".join(l[10:] for l in lignes[lignes.index("        run: |") + 1:])
        gh = self.dossier / "bin/gh"
        gh.parent.mkdir()
        gh.write_text('#!/bin/sh\necho "$@" >> "$ESSAI/appels"\ncat "$ESSAI/reponse.jsonl"\n')
        gh.chmod(0o755)

    def jouer(self, *issues: tuple[int, str | None]) -> str:
        travail = Path(tempfile.mkdtemp(dir=self.dossier))
        (self.dossier / "reponse.jsonl").write_text("".join(json.dumps({"number": n, "body": b}) + "\n" for n, b in issues))
        env = {**os.environ, "PATH": f"{self.dossier / 'bin'}:{os.environ['PATH']}", "ESSAI": str(self.dossier),
               "GH_TOKEN": "jeton", "GITHUB_REPOSITORY": "theodubus/memory", "GITHUB_REPOSITORY_OWNER": "theodubus",
               "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"url.{self.nu}.insteadOf",
               "GIT_CONFIG_VALUE_0": "https://x-access-token:jeton@github.com/theodubus/memory"}
        p = subprocess.run(["bash", "-c", self.etape], cwd=travail, env=env, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def marques(self) -> list[str]:
        return [r.removeprefix(defauts.MARQUES) for r in versions.references(str(self.nu), f"{defauts.MARQUES}*")]

    def test_chaque_defaut_d_une_issue_se_marque_une_fois(self):
        deux = "## jardin-B-0001 — Le hook\r\n\r\nTexte.\r\n\r\n## Détails\r\n\r\n## jardin-B-0002 — Un autre\r\n"
        self.assertEqual(self.jouer((12, deux), (13, None), (14, "Voir ## jardin-B-0003 — cité, et B-0004.")).count("marqué"), 2)
        self.assertEqual(self.marques(), ["jardin-B-0001/12", "jardin-B-0002/12"])
        # La suite d'un défaut coupé ne le marque pas ; un nouveau passage
        # n'ajoute que ce qui manque.
        sortie = self.jouer((12, deux), (15, "## mon.jeu_2-B-0040 — Un défaut"), (16, "## jardin-B-0005 (suite) — Long"),
                            (17, "## a..b-B-0001 — Un nom que git refuse"))
        self.assertEqual(sortie, "marqué : refs/socle-defects/mon.jeu_2-B-0040/15\n")
        self.assertEqual(self.marques(), ["jardin-B-0001/12", "jardin-B-0002/12", "mon.jeu_2-B-0040/15"])
        self.assertEqual(self.jouer((12, deux)), "aucun défaut nouveau à marquer\n")
        # Ni branche, ni étiquette, ni fichier.
        refs = git(self.nu, "for-each-ref", "--format=%(refname)").split()
        self.assertEqual(refs, [defauts.MARQUES + m for m in self.marques()])
        self.assertEqual(git(self.nu, "ls-tree", refs[0]), "")

    def test_le_texte_d_une_issue_ne_passe_pas_par_le_shell(self):
        lance = self.dossier / "lance"
        self.jouer((12, f"## $(touch {lance})-B-0001 — `touch {lance}`\n## x;y-B-0002 — z\n## -f-B-0003 — z"))
        self.assertFalse(lance.exists())
        self.assertEqual(self.marques(), ["-f-B-0003/12"])

    def test_seules_les_issues_du_proprietaire_se_lisent(self):
        self.jouer((12, "## jardin-B-0001 — Le hook"))
        appel = (self.dossier / "appels").read_text()
        self.assertIn("repos/theodubus/memory/issues?state=all&creator=theodubus&", appel)
        self.assertIn('select(has("pull_request") | not)', appel)
        self.assertIn("github.event.issue.user.login == github.repository_owner", self.WORKFLOW.read_text(encoding="utf-8"))

    def test_le_projet_reconnait_la_marque_du_lien_qu_il_a_donne(self):
        """D'un bout à l'autre : le texte du lien, tel que l'issue le reçoit,
        pose la marque que le projet cherche."""
        self.defaut("B-0001")
        self.defaut("B-0002")
        [(_, texte)] = self.issues()
        self.defaut("B-0003")  # noté depuis
        self.jouer((225, texte.replace("\n", "\r\n")))
        with mock.patch.object(defauts, "DEPOT_GIT", str(self.nu)):
            arrives = defauts.recus(self.projet, defauts.a_envoyer(self.mem()))
        self.assertEqual(arrives, {"B-0001": 225, "B-0002": 225})
        self.assertIn("defects --sent B-0001 B-0002`", defauts.dire_les_recus(arrives))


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

    def test_le_guide_ne_demande_plus_a_l_humain_de_dire_qu_il_a_envoye(self):
        """La revue de L-0130 : le guide disait encore « dites-le à
        l'agent », ce que la marque rend inutile (ADR-0197)."""
        for chemin, phrase, ancienne in (
                ("HELP.md", "Vous n'avez pas à le lui dire : ce dépôt marque chaque défaut reçu", "puis dites-le à l'agent"),
                ("HELP.en.md", "You do not have to tell the agent: that repository marks each defect it receives",
                 "then tell the agent")):
            texte = self.lire("engine/socle/" + chemin)
            with self.subTest(chemin=chemin):
                self.assertIn(phrase, texte)
                self.assertNotIn(ancienne, texte)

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
