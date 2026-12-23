"""T-0371 (B-0514, ADR-0173) : `socle private convert` rend privée toute la
mémoire d'un projet, les mots de l'humain intacts, sous une demande validée."""

import contextlib
import io
import re
import shutil
import tempfile
import tomllib
import unittest
import unittest.mock
from pathlib import Path

from socle import (checks_memory as controles_memoire, cli, config, context as contexte, conversion, human as humain,
                   identifiers as identifiants, language as langue, memory as memoire, private as prive,
                   requests as demandes, utils as outils)
from tests import depots_modeles
from tests.test_attendus import git

P = "P"  # un identifiant privé en clair dans ce fichier public serait une fuite
COUCHES = ("canonique", "backlog", "decisions", "journal", "consignes", "demandes")
CONTROLES = ["memoire.format", "memoire.references", "memoire.prive", "memoire.lectures", "memoire.preuves",
             "memoire.backlog", "memoire.formes", "memoire.ordre", "memoire.gabarit", "memoire.reserve",
             "memoire.budgets", "memoire.ajout-seul", "memoire.collisions", "demandes.contrat", "demandes.reponses",
             "docs.copie", "prive.acces", "prive.verrou"]

CONSIGNE = """
## C-0001 — Le format court

> statut : en vigueur · source : J-2026-12-01-A · date : 2026-12-01

> Pour B-0001 : format court,
> voir `docs/notes.md` et memory/active.md

— J-2026-12-01-A, sur B-0001.
"""
JOURNAL = """<!-- socle: couche=journal zone=publique -->
# Journal — 2026-12

## J-2026-12-01-A — Le premier jour de B-0001

> ref : B-0001, commit:{sha}

Théo, sur B-0001 et [sa demande](../requests/D-0001-doubler.md), écrit :

> Fais B-0001, pas B-0002 ; memory/backlog/ me va

Voir `memory/backlog/closed/B-0002-un-besoin-clos.md`, [la doc](../../docs/notes.md), `memory/backlog/`,
`docs/B-0001.txt`, B-0001/B-0002, https://exemple.fr/blob/x/memory/active.md#B-0001 et `ailleurs:memory/active.md`.
Relevé dans `calc.py` et commit:{sha}.

```text
B-0001 dans un bloc de code
```

## J-2026-12-01-B — Une consigne levée, rangée

### C-0002 — Une vieille consigne

> statut : levée · source : J-2026-12-01-A · date : 2026-12-01 · levée-par : D-0002

> Attends-moi sur B-0002
"""
DECISION = """<!-- socle: couche=decisions zone=publique -->
# ADR-0001 — Doubler par deux fois

> statut : acceptée · date : 2026-12-01 · source : B-0001@{b1}, D-0001@{d1} · lu : decisions@e3b0c442

## Contexte

Tiré de B-0001@{b1}, de sa version d'avant B-0001@00000000, et de C-0001@{c1}.
"""
BESOIN = """<!-- socle: couche=backlog zone=publique -->
# B-000{n} — {titre}

> statut : {statut} · origine : J-2026-12-01-A · lu : backlog@e3b0c442{ref}

Le double de `calc.py`.

## Satisfait quand

- [{x}] `calc.py` double
"""
FAIT = """
## F-0001 — `double` double

> statut : mesuré · preuve : commit:{sha}

Lu dans commit:{sha}.
"""
TACHE = """<!-- socle: couche=backlog zone=publique -->
# T-0001 — Doubler

> statut : ouvert · origine : commit:{sha} · besoin : B-0001 · après : D-0001 · lu : backlog@e3b0c442

Voir [le besoin](B-0001-un-besoin.md#b-0001--un-besoin).

## Fait quand

- [ ] Un test
"""


def decrire(titre: str) -> str:
    return re.sub(r"\W+", "-", titre.lower())


class Projet(unittest.TestCase):
    """Un projet installé dont chaque couche a une entrée publique, et le
    clone de son dépôt privé, encore vide."""

    langue_ = "fr"
    couches: tuple[str, ...] = COUCHES

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-conversion-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.racine = self.dossier / "projet"
        self.racine.mkdir()
        depots_modeles.initialiser(self.racine)
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        (self.racine / "docs").mkdir()
        (self.racine / "docs/notes.md").write_text("# Notes\n\nLe double.\n")
        (self.racine / "docs/B-0001.txt").write_text("Une pièce jointe.\n")
        depots_modeles.installer(self.racine, langue_memoire=self.langue_)
        for f in (self.racine / "memory/journal").glob("*.md"):
            f.unlink()
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text() + '\n[private]\nmode = "compagnon"\nreview = "aucune"\nlayers = '
                       + str(list(self.couches)).replace("'", '"') + "\n")
        with (self.racine / ".gitignore").open("a") as f:
            f.write("memory/private/\n")
        self.prive = self.racine / "memory/private"
        self.prive.mkdir()
        depots_modeles.initialiser(self.prive)
        (self.prive / "README.md").write_text("Mémoire privée.\n")
        self.commit("installation", self.prive)
        prive.ecrire_verrou(self.racine, prive.commit_compagnon(self.racine))
        self.sha = self.commit("Le projet")[:10]
        self.ecrire()
        self.base = self.commit("La mémoire")
        git(self.racine, "checkout", "-q", "-b", "travail")

    def ecrire(self):
        m = self.racine / "memory"
        for d in ("journal", "backlog/closed", "decisions", "requests", "archives"):
            (m / d).mkdir(parents=True, exist_ok=True)
        (m / "journal/2026-12.md").write_text(JOURNAL.format(sha=self.sha))
        (m / "backlog/B-0001-un-besoin.md").write_text(BESOIN.format(n=1, titre="Un besoin", statut="ouvert", ref="", x=" "))
        (m / "backlog/closed/B-0002-un-besoin-clos.md").write_text(BESOIN.format(
            n=2, titre="Un besoin clos", statut="fait", ref=" · ref : ce commit", x="x"))
        (m / "backlog/T-0001-doubler.md").write_text(TACHE.format(sha=self.sha))
        (m / "archives/vieux.md").write_text("# Vieux\n\nB-0001, `nulle/part.md`.\n")
        for f, texte in (("canonical.md", FAIT.format(sha=self.sha)), ("directives.md", CONSIGNE)):
            (m / f).write_text((m / f).read_text().rstrip("\n") + "\n" + texte)
        self.repondre("D-0001", "Doubler B-0001", "On double B-0001 ?", "Oui,\nmais \"vite\" : B-0001")
        self.repondre("D-0002", "Lever la consigne", "Lever C-0002 ?", "Oui", date="2026-12-02")
        mem = memoire.Memoire.charger(self.racine)
        (m / "decisions/ADR-0001-doubler.md").write_text(DECISION.format(**{
            k: memoire.empreinte_entree(mem.entree(i)) for k, i in (("b1", "B-0001"), ("c1", "C-0001"), ("d1", "D-0001"))}))

    def repondre(self, ident: str, titre: str, question: str, citation: str, date: str = "2026-12-01",
                 dossier: str = "memory/requests", reponse: str = "valider", section: str = "Question posée"):
        zone = "privee" if "private" in dossier else "publique"
        chemin = f"{dossier}/{ident}-{'doubler' if ident == 'D-0001' else decrire(titre)}.md"
        texte = (f"<!-- socle: couche=demandes zone={zone} -->\n# {ident} — {titre}\n\n> date : {date} · forme : séance\n\n"
                 f"## {section}\n\n{question}\n")
        (self.racine / dossier).mkdir(parents=True, exist_ok=True)
        (self.racine / chemin).write_text(texte)
        demandes.ecrire_reponse(self.racine, demandes.charger(self.racine, None, chemin, texte), reponse, "", "Théo", date,
                                canal="conversation", citation=citation)

    def autoriser(self, **options):
        self.repondre(options.pop("ident", "D-0003"), "Convertir la mémoire", "L'agent lance `socle private convert` ?",
                      "Oui", **options)

    def commit(self, message: str, depot: Path | None = None) -> str:
        depot = depot or self.racine
        git(depot, "add", "-A")
        git(depot, "commit", "-qm", message, "--no-verify")
        return git(depot, "rev-parse", "HEAD").strip()

    def projet(self) -> config.Projet:
        return config.Projet.charger(self.racine)

    def socle(self, *args) -> tuple[int, str]:
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(sortie):
            code = cli.main(["--root", str(self.racine), *args])
        return code, sortie.getvalue()

    def convertir(self) -> str:
        code, sortie = self.socle("private", "convert")
        self.assertEqual(code, 0, sortie)
        return sortie

    def livrer(self) -> str:
        """La conversion commitée des deux côtés, son verrou avancé."""
        self.commit("La mémoire convertie", self.prive)
        self.assertEqual(self.socle("private", "lock")[0], 0)
        return self.commit("La mémoire devient privée")

    def refuse(self) -> str:
        """Le refus de la commande, qui n'a rien écrit."""
        def arbre() -> dict:
            return {p.relative_to(self.racine).as_posix(): p.read_bytes() for p in (self.racine / "memory").rglob("*")
                    if p.is_file() and ".git" not in p.parts}
        avant = arbre()
        code, sortie = self.socle("private", "convert")
        self.assertEqual(code, 1, sortie)
        self.assertIn("refus, rien n'est écrit : ", sortie)
        self.assertEqual(arbre(), avant)
        return sortie

    def constats(self, **options) -> list[str]:
        """Les erreurs des contrôles de la mémoire."""
        ctx = contexte.Contexte(self.projet(), **{"etage": "agent", "base": self.base, **options})
        return [f"{c.controle} {c.chemin}:{c.ligne} {c.message}" for c in contexte.executer(ctx, CONTROLES).erreurs()]

    def lire(self, chemin: str) -> str:
        return (self.racine / chemin).read_text()


class TestConversion(Projet):
    def test_la_memoire_convertie_passe_les_controles(self):
        self.assertEqual(self.constats(), [])
        self.autoriser()
        sortie = self.convertir()
        self.assertIn("12 entrée(s) et 3 réponse(s)", sortie)
        self.assertIn("l'historique public garde l'ancien texte", sortie)
        # Rien ne reste en public que ce que les contrôles y exigent.
        restes = [c for c in outils.fichiers_courants(self.racine) if conversion.a_convertir(c)]
        self.assertEqual(restes, ["memory/active.md", "memory/canonical.md"])
        self.assertEqual(sorted(p.name for p in (self.racine / "memory").iterdir()),
                         ["active.md", "backlog", "canonical.md", "decisions", "private", "requests"])  # leur `.gitkeep`
        self.assertIn("Dans la mémoire privée du projet.", self.lire("memory/active.md"))
        tete = self.livrer()
        self.assertEqual(self.constats(), [])
        for etage in ("git", "ci"):
            with self.subTest(etage):
                self.assertEqual(self.constats(etage=etage, tete=tete), [])
        # La branche fusionnée, le travail suivant part de la mémoire privée.
        self.base = tete
        self.assertEqual(self.constats(), [])

    def test_chaque_identifiant_prend_un_p_et_chaque_chemin_suit(self):
        self.autoriser()
        self.convertir()
        journal = self.lire("memory/private/journal/2026-12.md")
        for attendu in (f"## {P}J-2026-12-01-A — Le premier jour de {P}B-0001",
                        f"> ref : {P}B-0001, commit:{self.sha}",
                        f"[sa demande](../requests/{P}D-0001-doubler.md)",
                        f"`memory/private/backlog/closed/{P}B-0002-un-besoin-clos.md`", "[la doc](../../../docs/notes.md)",
                        f"`memory/private/backlog/`,\n`docs/B-0001.txt`, {P}B-0001/{P}B-0002, "
                        "https://exemple.fr/blob/x/memory/active.md#B-0001 et `ailleurs:memory/active.md`.",
                        # Des mots que quelqu'un a écrits.
                        "\n> Fais B-0001, pas B-0002 ; memory/backlog/ me va\n", "\nB-0001 dans un bloc de code\n",
                        f"### {P}C-0002 — Une vieille consigne", "\n> Attends-moi sur B-0002\n"):
            self.assertIn(attendu, journal)
        self.assertIn(f"[le besoin]({P}B-0001-un-besoin.md#pb-0001--un-besoin)",
                      self.lire(f"memory/private/backlog/{P}T-0001-doubler.md"))
        self.assertEqual(self.lire("memory/private/archives/vieux.md"), "# Vieux\n\nB-0001, `nulle/part.md`.\n")
        # La citation d'une version présente suit l'entrée, celle d'une version
        # passée perd son empreinte.
        mem = memoire.Memoire.charger(self.racine)
        b1, c1 = (memoire.empreinte_entree(mem.entree(P + i)) for i in ("B-0001", "C-0001"))
        self.assertIn(f"Tiré de {P}B-0001@{b1}, de sa version d'avant {P}B-0001, et de {P}C-0001@{c1}.",
                      self.lire(f"memory/private/decisions/{P}ADR-0001-doubler.md"))
        # Un identifiant cité par l'humain mène à l'entrée privée.
        code, sortie = self.socle("show", "B-0002")
        self.assertEqual(code, 0)
        self.assertIn(f"B-0002 est dans la mémoire privée : {P}B-0002", sortie)

    def test_les_identifiants_entre_guillemets_restent(self):
        """Revue de L-0115 : au journal, une parole courte de l'humain se cite
        entre guillemets, sur une ou plusieurs lignes."""
        chemin = "memory/journal/2026-12.md"
        dits = ("« Fais B-0001\net pas « B-0002 » ni B-0001/B-0002 »", "« Laisse B-0001.\n\nEt B-0002 aussi »",
                "“B-0002 d'abord”", '"B-0001, puis\nB-0002"', "« B-0002, jamais refermé")
        (self.racine / chemin).write_text(self.lire(chemin).replace(
            "Relevé dans", "\n\n".join(f"Sur B-0001, il dit : {d}" for d in dits) + "\n\nRelevé, B-0002, dans"))
        self.base = self.commit("Ce qu'il a dit")
        self.assertEqual(self.constats(), [])
        self.autoriser()
        self.convertir()
        journal = self.lire("memory/private/journal/2026-12.md")
        for d in dits:
            with self.subTest(d):
                self.assertIn(f"Sur {P}B-0001, il dit : {d}\n", journal)
        self.assertIn(f"Relevé, {P}B-0002, dans", journal)
        self.livrer()
        self.assertEqual(self.constats(), [])

    def test_un_ancien_numero_dit_mene_a_l_entree_privee(self):
        """Seconde revue de L-0115 : une entrée renumérotée garde son ancien
        numéro dans les paroles d'alors."""
        besoin, journal = "memory/backlog/B-0001-un-besoin.md", "memory/journal/2026-12.md"
        (self.racine / besoin).write_text(self.lire(besoin).replace("statut : ouvert", "statut : ouvert · ancien : B-0009"))
        (self.racine / journal).write_text(self.lire(journal).replace("> Fais B-0001,", "> Fais B-0009, « B-0009 »,")
                                           + "\n« Et B-0009 ? »\n")
        self.base = self.commit("Renuméroté")
        self.autoriser()
        self.convertir()
        self.assertIn("« Et B-0009 ? »", self.lire("memory/private/journal/2026-12.md"))
        self.livrer()
        self.assertEqual(self.constats(), [])
        code, sortie = self.socle("show", "B-0009")
        self.assertEqual(code, 0, sortie)
        self.assertIn(f"B-0009 est dans la mémoire privée : {P}B-0001", sortie)
        mem = memoire.Memoire.charger(self.racine)
        self.assertEqual([mem.en_prive(i) and mem.en_prive(i).id for i in ("B-0009", "B-0002", "B-0099", f"{P}B-0001")],
                         [f"{P}B-0001", f"{P}B-0002", None, None])

    def test_un_chemin_et_une_citation_lue_suivent_meme_entre_guillemets(self):
        """Personne ne dicte une empreinte, et un chemin mort ne mène à rien."""
        b1 = memoire.empreinte_entree(memoire.Memoire.charger(self.racine).entree("B-0001"))
        apres = conversion.convertir({
            "memory/journal/2026-12.md": JOURNAL.format(sha=self.sha).replace(
                "Relevé dans", f"« B-0001@{b1}, `memory/active.md`, `docs/B-0001.txt` » dans"),
            **{c: self.lire(c) for c in ("memory/active.md", "memory/backlog/B-0001-un-besoin.md")}})
        neuve = memoire.empreinte_entree(memoire.analyser(f"memory/private/backlog/{P}B-0001-un-besoin.md", apres[
            f"memory/private/backlog/{P}B-0001-un-besoin.md"]).entrees[0])
        self.assertIn(f"« {P}B-0001@{neuve}, `memory/private/active.md`, `docs/B-0001.txt` »",
                      apres["memory/private/journal/2026-12.md"])

    def test_chaque_reponse_garde_les_mots_de_l_humain(self):
        avant = {c: self.lire(c) for c in outils.fichiers_courants(self.racine) if memoire.est_reponse(c)}
        self.autoriser()
        self.convertir()
        self.assertEqual(len(avant), 2)
        for c, texte in avant.items():
            apres = self.lire(c.replace("requests/", f"private/requests/{P}"))
            changees = [(a, b) for a, b in zip(texte.splitlines(), apres.splitlines(), strict=True) if a != b]
            self.assertEqual([a.split(" = ")[0] for a, _ in changees], ["empreinte"])
            self.assertEqual({**tomllib.loads(texte), "empreinte": ""}, {**tomllib.loads(apres), "empreinte": ""})
        self.assertEqual([f for d in demandes.toutes(self.racine) for f in demandes.verifier_reponse(d)], [])
        self.assertIn("\n> Pour B-0001 : format court,\n> voir `docs/notes.md` et memory/active.md\n",
                      self.lire("memory/private/directives.md"))

    def test_les_mots_de_l_humain_d_un_fichier(self):
        self.assertEqual(conversion.paroles("memory/directives.md", self.lire("memory/directives.md")),
                         ["> Pour B-0001 : format court,", "> voir `docs/notes.md` et memory/active.md"])
        # Une consigne sans ligne citée : rien ne dit où finit sa parole.
        self.assertEqual(conversion.paroles("memory/directives.md", "<!-- socle: couche=consignes zone=publique -->\n"
                                            "## C-0009 — Courte\n\n> statut : en vigueur\n\nFais B-0001.\n"),
                         ["", "", "Fais B-0001."])
        self.repondre("D-0009", "Une décision", "Je veux B-0001, et vite.", "Je veux", section="Décision donnée")
        chemin = "memory/requests/D-0009-une-décision.md"
        self.assertIn("Je veux B-0001, et vite.", conversion.paroles(chemin, self.lire(chemin)))
        apres = conversion.convertir({c: self.lire(c) for c in outils.fichiers_courants(self.racine)
                                      if conversion.a_convertir(c)})
        self.assertIn("\nJe veux B-0001, et vite.\n", apres[conversion.chemin_converti(chemin, {"D-0009"})])
        # Entre guillemets, les identifiants que quelqu'un a dits, et eux seuls.
        self.assertEqual(conversion.paroles("memory/journal/2026-12.md", "<!-- socle: couche=journal zone=publique -->\n"
                                            "## J-2026-12-01-A — « B-0001 »\n\nB-0002, « B-0003@12345678 et B-0004 ».\n"),
                         ["B-0001", "B-0004"])
        self.assertEqual(conversion.paroles("memory/journal/2026-12.md", self.lire("memory/journal/2026-12.md")),
                         ["> Attends-moi sur B-0002", "B-0001", "B-0002"])

    def test_le_fichier_public_d_un_fichier_converti(self):
        publics = {c for c in outils.fichiers_courants(self.racine) if conversion.a_convertir(c)}
        idents = conversion.identifiants({c: self.lire(c) for c in publics})
        self.assertEqual({conversion.chemin_d_origine(conversion.chemin_converti(c, idents)) for c in publics}, publics)

    def test_un_document_public_qui_cite_une_entree_est_nomme(self):
        (self.racine / "docs/notes.md").write_text("# Notes\n\nTiré de ADR-0001 et de B-0001.\n")
        (self.racine / "calc.py").write_text("def double(x):  # B-0002\n    return 2 * x\n")
        self.autoriser()
        sortie = self.convertir()
        self.assertIn("2 fichier(s) public(s) citent une entrée devenue privée", sortie)
        self.assertIn("  docs/notes.md:3 — ADR-0001, B-0001", sortie)
        self.assertIn("  calc.py:1 — B-0002", sortie)

    def test_une_seconde_conversion_demande_une_autre_validation(self):
        self.autoriser()
        self.convertir()
        self.livrer()
        self.assertIn("la mémoire publique n'a aucune entrée", self.refuse())
        (self.racine / "memory/backlog").mkdir(exist_ok=True)
        (self.racine / "memory/backlog/B-0007-un-autre.md").write_text(
            BESOIN.format(n=7, titre="Un autre", statut="ouvert", ref="", x=" "))
        self.assertIn("la zone privée a déjà memory/private/active.md", self.refuse())
        # La demande qui l'autorisait est privée, et la base l'avait : une autre
        # conversion ne s'en réclame plus.
        ctx = contexte.Contexte(self.projet(), etage="agent", base=self.base)
        self.assertTrue(ctx.conversion)
        self.assertEqual(contexte.Contexte(self.projet(), etage="agent", base="HEAD").conversion, {})


class TestRefus(Projet):
    def test_hors_d_une_memoire_privee(self):
        p = self.racine / ".socle/policy.toml"
        p.write_text(p.read_text().split("\n[private]\nmode = ")[0])
        with self.assertRaisesRegex(ValueError, "aucune mémoire privée dans la politique"):
            conversion.convertir_le_projet(self.projet(), "2026-12-23")

    def test_sans_demande_validee(self):
        self.assertIn("aucune demande validée ne nomme `socle private convert`", self.refuse())
        # Refusée par l'humain, ou qui ne nomme pas la commande.
        self.autoriser(reponse="refuser")
        self.repondre("D-0004", "Convertir la mémoire", "On convertit la mémoire ?", "Oui")
        self.assertIn("aucune demande validée ne nomme `socle private convert`", self.refuse())
        self.autoriser(ident="D-0005")
        self.convertir()

    def test_une_reponse_qui_ne_porte_plus_sur_sa_demande(self):
        self.autoriser()
        p = self.racine / "memory/requests/D-0001-doubler.md"
        p.write_text(p.read_text().replace("On double", "On triple"))
        self.assertIn("memory/requests/D-0001-doubler.answer.toml ne porte pas sur le texte présent de sa demande",
                      self.refuse())

    def test_ce_qui_manque_se_dit(self):
        self.autoriser()
        (self.prive / "brouillon.md").write_text("Un brouillon.\n")
        self.assertIn("le dépôt privé a des changements sans commit", self.refuse())
        (self.prive / "brouillon.md").unlink()
        passation = self.racine / "memory/handoff.md"
        passation.write_text("<!-- socle: couche=passation zone=publique -->\n# Passation\n")
        self.assertIn("une passation attend (memory/handoff.md)", self.refuse())
        passation.unlink()
        double = self.racine / "memory/backlog/B-0001-un-double.md"
        double.write_text(self.lire("memory/backlog/B-0001-un-besoin.md"))
        self.assertIn("défini(s) plusieurs fois : B-0001", self.refuse())
        double.unlink()
        (self.prive / "backlog").mkdir()
        (self.prive / f"backlog/{P}B-0001-prive.md").write_text(
            BESOIN.format(n=1, titre="Privé", statut="ouvert", ref="", x=" ").replace("# B-", f"# {P}B-")
            .replace("publique", "privee"))
        self.commit("une entrée privée", self.prive)
        self.assertIn(f"la zone privée a déjà {P}B-0001", self.refuse())
        (self.prive / ".git").rename(self.dossier / "ailleurs")
        shutil.rmtree(self.prive)
        self.assertIn("mémoire privée indisponible", self.refuse())

    def test_deux_entrees_au_meme_etat_se_relisent(self):
        """Le filet : ce que la conversion ne redirait pas n'est pas écrit."""
        self.autoriser()
        vraie = conversion.convertir

        def infidele(*args, **options):
            return {c: t.replace("Pour B-0001 : format court", "Pour B-0001 : format long") for c, t in
                    vraie(*args, **options).items()}
        with unittest.mock.patch.object(conversion, "convertir", infidele):
            self.assertIn("la mémoire convertie ne redit pas la mémoire publique : memory/directives.md", self.refuse())


class TestCouchesPubliques(Projet):
    couches = ("canonique", "backlog", "decisions", "journal")

    def test_une_couche_que_la_politique_garde_en_public(self):
        self.autoriser()
        self.assertIn("la politique garde en public consignes, demandes", self.refuse())


class TestAjoutSeul(Projet):
    """La base d'une branche qui a converti se relit telle que la conversion
    la rend : ce qui s'y perd ou s'y change se voit."""

    def setUp(self):
        super().setUp()
        self.autoriser()
        self.convertir()

    def changer(self, chemin: str, avant: str, apres: str) -> list[str]:
        """Les constats d'une conversion livrée avec ce changement."""
        texte = self.lire(chemin)
        self.assertIn(avant, texte)
        (self.racine / chemin).write_text(texte.replace(avant, apres))
        self.livrer()
        return self.constats()

    def test_un_mot_de_l_humain_change(self):
        constats = self.changer("memory/private/directives.md", "format court,", "format long,")
        self.assertTrue(any("son texte exact a changé" in c for c in constats), constats)

    def test_une_reponse_changee(self):
        constats = self.changer(f"memory/private/requests/{P}D-0001-doubler.answer.toml", "vite", "lentement")
        self.assertTrue(any("réponse humaine modifiée ou supprimée" in c for c in constats), constats)

    def test_une_entree_du_journal_perdue(self):
        texte = self.lire("memory/private/journal/2026-12.md")
        debut, fin = texte.index(f"## {P}J-2026-12-01-B"), texte.index(f"\n## {P}J-2026-12-", texte.index("Attends-moi")) \
            if f"\n## {P}J-2026-12-" in texte[texte.index("Attends-moi"):] else len(texte)
        constats = self.changer("memory/private/journal/2026-12.md", texte[debut:fin], "")
        self.assertTrue(any(f"entrée de journal `{P}J-2026-12-01-B` supprimée" in c for c in constats), constats)

    def test_sans_la_demande_validee_rien_n_est_converti(self):
        """Une mémoire convertie à la main, sans l'accord de l'humain, est une
        mémoire publique supprimée."""
        p = self.racine / f"memory/private/requests/{P}D-0003-convertir-la-mémoire.answer.toml"
        p.write_text(p.read_text().replace('"valider"', '"refuser"'))
        self.livrer()
        constats = self.constats()
        self.assertTrue(any("entrée de journal `J-2026-12-01-A` supprimée" in c for c in constats), constats)

    def test_la_base_ne_se_relit_convertie_que_sous_la_demande(self):
        projet = self.projet()
        mem = memoire.Memoire.charger(self.racine)
        base = memoire.Memoire.charger(self.racine, self.base)
        relue = conversion.base_convertie(projet, None, mem, self.base, base)
        self.assertEqual(relue[f"memory/private/requests/{P}D-0001-doubler.md"],
                         self.lire(f"memory/private/requests/{P}D-0001-doubler.md"))
        # La demande, déjà privée à la base, ne compte plus.
        self.assertEqual(conversion.base_convertie(projet, None, mem, self.base, mem), {})
        mem.fichiers = {c: f for c, f in mem.fichiers.items() if "/journal/" not in c}
        self.assertEqual(conversion.base_convertie(projet, None, mem, self.base, base), {})
        # Comparées, deux mémoires converties le sont sans leurs empreintes.
        nues = conversion.sans_empreintes(memoire.Memoire.charger(self.racine).definitions())
        self.assertIn(f"Tiré de {P}B-0001, de sa version", nues[f"{P}ADR-0001"][0].corps)
        self.assertNotIn("@", nues[f"{P}ADR-0001"][0].meta["source"])

    def test_une_vieille_validation_n_est_pas_ajoutee_par_la_conversion(self):
        tete = self.livrer()
        for rev in (None, tete):
            self.assertEqual([d.id for d in demandes.validations_ajoutees(self.racine, self.base, rev)], [f"{P}D-0003"])
        ctx = contexte.Contexte(self.projet(), etage="agent", base=self.base)
        self.assertEqual(sorted(ctx.memoire_base.definitions()),
                         sorted(P + i for i in conversion.identifiants(
                             {c: outils.lire_a(self.racine, self.base, c) for c in outils.fichiers_a(self.racine, self.base)
                              if conversion.a_convertir(c)})))

    def test_une_entree_changee_sur_la_branche_avant_la_conversion(self):
        """Sa citation, présente à la base, est passée à la conversion."""
        tete = git(self.racine, "stash", "create").strip()
        self.assertTrue(tete)
        for p in list(self.prive.iterdir()):
            if p.name not in (".git", "README.md"):
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        git(self.racine, "checkout", "-q", "-f", "travail")
        self.autoriser()
        p = self.racine / "memory/backlog/B-0001-un-besoin.md"
        p.write_text(p.read_text().replace("Le double de", "Le double exact de"))
        self.convertir()
        self.assertNotIn("@", self.lire(f"memory/private/decisions/{P}ADR-0001-doubler.md").split("Tiré de ")[1].split(",")[0])
        self.livrer()
        self.assertEqual(self.constats(), [])

    def test_une_reponse_dont_la_demande_cite_une_entree_changee_avant_la_conversion(self):
        """Revue de L-0115 : la demande, à la base, cite la version présente
        du besoin ; à la tête, une version passée. L'empreinte de la réponse
        diffère, les mots de l'humain non."""
        for p in list(self.prive.iterdir()):
            if p.name not in (".git", "README.md"):
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        git(self.racine, "checkout", "-q", "-f", "travail")
        git(self.racine, "clean", "-qfd", "memory")
        b1 = memoire.empreinte_entree(memoire.Memoire.charger(self.racine).entree("B-0001"))
        self.repondre("D-0005", "Garder", f"On garde B-0001@{b1} ?", "Oui")
        self.base = self.commit("Une demande qui cite le besoin")
        p = self.racine / "memory/backlog/B-0001-un-besoin.md"
        p.write_text(p.read_text().replace("Le double de", "Le double exact de"))
        self.autoriser()
        self.convertir()
        demande, reponse = (f"memory/private/requests/{P}D-0005-garder{s}" for s in (".md", ".answer.toml"))
        self.assertIn(f"On garde {P}B-0001 ?", self.lire(demande))
        tete = self.livrer()
        for options in ({}, {"etage": "ci", "tete": tete}):
            with self.subTest(options):
                self.assertEqual(self.constats(**options), [])
        # Un mot de la réponse, ou de la demande sous une empreinte refaite.
        texte, question = self.lire(reponse), self.lire(demande)
        avant = {reponse: texte, demande: question.replace(f"{P}B-0001", f"{P}B-0001@{b1}")}
        self.assertTrue(conversion.meme_reponse(reponse, avant, {reponse: texte, demande: question}))
        self.assertFalse(conversion.meme_reponse(reponse, avant, {reponse: texte, demande: None}))
        dit = f"memoire.ajout-seul {reponse}:None réponse humaine modifiée ou supprimée : elle est définitive"
        (self.racine / reponse).write_text(texte.replace('"Oui"', '"Oui, vite"'))
        self.assertIn(dit, self.constats())
        autre = question.replace("On garde", "On jette")
        (self.racine / demande).write_text(autre)
        (self.racine / reponse).write_text(texte.replace(outils.sha256(question), outils.sha256(autre)))
        self.assertEqual(demandes.verifier_reponse(demandes.charger(self.racine, None, demande, autre)), [])
        self.assertIn(dit, self.constats())


class TestCloreAvantDeConvertir(Projet):
    def test_une_entree_close_avant_la_conversion_garde_les_reponses_et_le_journal(self):
        """Seconde revue de L-0115 : close, l'entrée que citent une demande et
        le journal par leur chemin a changé de dossier à la tête."""
        self.repondre("D-0005", "Garder", "On garde `memory/backlog/B-0001-un-besoin.md` ?", "Oui")
        p = self.racine / "memory/journal/2026-12.md"
        p.write_text(p.read_text() + "\n## J-2026-12-02-A — Un chemin\n\nVoir `memory/backlog/B-0001-un-besoin.md` et "
                                     "[le besoin](../backlog/B-0001-un-besoin.md).\n")
        self.base = self.commit("Une demande qui cite le besoin par son chemin")
        ouvert = self.racine / "memory/backlog/B-0001-un-besoin.md"
        (self.racine / "memory/backlog/closed" / ouvert.name).write_text(ouvert.read_text().replace(
            "statut : ouvert", "statut : fait · ref : ce commit").replace("- [ ]", "- [x]"))
        ouvert.unlink()
        t = self.racine / "memory/backlog/T-0001-doubler.md"
        t.write_text(t.read_text().replace("(B-0001-un-besoin.md#", "(closed/B-0001-un-besoin.md#"))
        self.autoriser()
        self.convertir()
        clos = f"backlog/closed/{P}B-0001-un-besoin.md"
        self.assertIn(f"On garde `memory/private/{clos}` ?", self.lire(f"memory/private/requests/{P}D-0005-garder.md"))
        self.assertIn(f"Voir `memory/private/{clos}` et [le besoin](../{clos}).",
                      self.lire("memory/private/journal/2026-12.md"))
        self.livrer()
        # Sa tâche reste ouverte : ce n'est pas l'objet de l'essai.
        self.assertEqual([c for c in self.constats() if not c.startswith("memoire.formes")], [])


class TestValidationPerimee(Projet):
    """Revue de L-0115 : une validation que la conversion a renommée passait
    pour ajoutée par elle, et ce qu'elle nomme pour intact depuis (D-0189)."""

    CLE = "active_days"

    def seuil(self, valeur: int):
        p = self.racine / ".socle/guardrails.toml"
        p.write_text(re.sub(rf"(?m)^{self.CLE} = \d+", f"{self.CLE} = {valeur}", p.read_text()))

    def ecrire(self):
        super().ecrire()
        self.repondre("D-0004", "Relâcher", f"`staleness.{self.CLE}` passe de 7 à 10 jours ?", "Oui")
        p = self.racine / "memory/backlog/T-0001-doubler.md"
        p.write_text(p.read_text().replace("- [ ] Un test", "- [ ] Relâcher sous D-0004"))

    def fusionner(self, sha: str):
        git(self.racine, "update-ref", "refs/remotes/origin/main", sha)
        self.base = sha

    def cliquet(self) -> list[str]:
        ctx = contexte.Contexte(self.projet(), etage="ci", base=self.base, tete=self.commit("Le seuil"))
        return [c.message for c in contexte.executer(ctx, ["cliquet.garde-fous"]).erreurs()]

    def convertie_et_fusionnee(self):
        self.autoriser()
        self.convertir()
        self.fusionner(self.livrer())

    def test_ce_qu_elle_nomme_a_change_avant_la_conversion(self):
        self.seuil(10)
        self.fusionner(self.commit("Relâché, sous D-0004"))
        self.seuil(30)
        refus = "dont ce qu'elle nomme a changé depuis sa demande"
        self.assertTrue(any(f"D-0004, {refus}" in m for m in self.cliquet()))
        git(self.racine, "reset", "-q", "--hard", "HEAD^")
        self.convertie_et_fusionnee()
        self.seuil(30)
        constats = self.cliquet()
        self.assertTrue(any(refus in m for m in constats), constats)

    def test_ce_qu_elle_nomme_n_a_pas_bouge(self):
        """Le témoin sain : la conversion n'épuise pas une validation."""
        git(self.racine, "update-ref", "refs/remotes/origin/main", self.base)
        self.convertie_et_fusionnee()
        self.seuil(10)
        self.assertEqual(self.cliquet(), [])

    def refusee_dans_un_depot_neuf(self):
        self.convertie_et_fusionnee()
        self.seuil(30)
        constats = self.cliquet()
        self.assertTrue(any("dont la demande n'a pas son historique dans ce clone" in m for m in constats), constats)

    def test_un_depot_neuf_dont_le_premier_commit_porte_la_memoire_publique(self):
        shutil.rmtree(self.racine / ".git")
        depots_modeles.initialiser(self.racine)
        self.commit("Le premier commit")
        self.refusee_dans_un_depot_neuf()

    def test_un_depot_neuf_dont_la_memoire_publique_n_a_jamais_ete_commitee(self):
        """Rien ne dit de quand date une demande arrivée avec la conversion."""
        shutil.rmtree(self.racine / ".git")
        depots_modeles.initialiser(self.racine)
        (self.racine / "memory/requests").rename(self.dossier / "demandes")
        self.commit("Le premier commit")
        (self.dossier / "demandes").rename(self.racine / "memory/requests")
        self.refusee_dans_un_depot_neuf()


class TestDepotNeuf(Projet):
    """Un dépôt neuf, qui reprend une mémoire sans son historique."""

    def setUp(self):
        super().setUp()
        self.ancien = self.sha
        p = self.racine / "memory/journal/2026-12.md"
        p.write_text(p.read_text().replace("Relevé dans `calc.py`", "Relevé dans `docs/ancien.md`, [un lien](../perdu.md)"))
        shutil.rmtree(self.racine / ".git")
        depots_modeles.initialiser(self.racine)
        self.autoriser()

    def test_ce_que_le_depot_n_a_pas_devient_du_texte(self):
        self.assertIn("7 référence(s) que ce dépôt n'a pas", self.convertir())
        note = next(l for l in self.lire("memory/private/journal/2026-12.md").splitlines() if "socle private convert" in l)
        ident = note.split()[1]
        journal = self.lire("memory/private/journal/2026-12.md")
        self.assertIn(f"> ref : {P}B-0001, commit {self.ancien}\n", journal)
        self.assertIn(f"Relevé dans docs/ancien.md, un lien (../perdu.md) et commit {self.ancien}.", journal)
        self.assertIn(f"> statut : mesuré · preuve : {ident} (commit {self.ancien})", self.lire("memory/private/canonical.md"))
        self.assertIn(f"origine : {ident} (commit {self.ancien}) · besoin", self.lire(f"memory/private/backlog/{P}T-0001-doubler.md"))
        # Avant le premier commit, comme après.
        self.commit("La mémoire convertie", self.prive)
        self.socle("private", "lock")
        self.assertEqual(self.constats(base=None), [])
        self.base = self.commit("Le premier commit")
        self.assertEqual(self.constats(), [])

    def test_convertie_apres_un_premier_commit_la_base_se_relit_de_meme(self):
        self.base = self.commit("La mémoire publique")
        git(self.racine, "checkout", "-q", "-b", "travail")
        self.convertir()
        self.livrer()
        self.assertEqual(self.constats(), [])


class TestEnAnglais(Projet):
    langue_ = "en"

    def test_l_en_tete_et_l_entree_de_journal_sont_dans_la_langue_du_projet(self):
        self.autoriser()
        self.convertir()
        self.assertTrue(self.lire("memory/private/directives.md").startswith("<!-- socle: layer=directives zone=private -->"))
        self.assertIn("The public memory becomes private, by `socle private convert`",
                      self.lire("memory/private/journal/2026-12.md"))
        self.assertIn("In the project's private memory.", self.lire("memory/canonical.md"))
        self.livrer()
        self.assertEqual(self.constats(), [])


class TestAlentour(Projet):
    def test_le_p_d_un_identifiant_ne_compte_pas_au_budget(self):
        texte = f"# {P}B-0001 — Voir memory/private/backlog/{P}B-0002-x.md\n"
        self.assertEqual(memoire.taille("memory/private/backlog/x.md", texte),
                         len("# B-0001 — Voir memory/backlog/".encode()) + len(f"{P}B-0002-x.md\n"))
        self.assertEqual(memoire.taille("memory/backlog/x.md", texte), len(texte.encode()))

    def test_les_archives_privees_ne_sont_pas_de_la_documentation(self):
        self.assertLessEqual({"memory/archives/**", "memory/private/archives/**"}, set(self.projet().exclusions_docs()))

    def test_une_reponse_privee_deja_vue_n_est_plus_a_citer(self):
        """L'état cherchait la réponse privée dans le dépôt public, et la
        disait nouvelle à chaque démarrage."""
        p = self.racine / "memory/requests/D-0001-doubler.answer.toml"
        p.write_text(p.read_text().replace('canal = "conversation"', 'canal = "terminal"'))
        self.autoriser()
        self.convertir()
        self.assertEqual([e.quoi.split(" — ")[0] for e in humain.fait_par_l_humain(self.projet())], [f"{P}D-0001"])
        self.commit("La mémoire convertie", self.prive)
        self.socle("private", "lock")
        self.commit("La mémoire devient privée\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nSocle-Agent: claude-code")
        self.assertEqual(humain.fait_par_l_humain(self.projet()), [])


if __name__ == "__main__":
    unittest.main()
