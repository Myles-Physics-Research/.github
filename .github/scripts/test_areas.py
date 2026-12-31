"""Regression cases for the three public directories. No network is used."""

from pathlib import Path
from tempfile import TemporaryDirectory
import re
import unittest
from unittest.mock import patch

import areas
import area_art
import area_directory as directory
import projects as p
from selection import PICKS
from test_projects import api, row


ORG = "Myles-Math-Research"


def topic(field, name, tags=(), en="", zh="", description=""):
    return areas.primary(field, dict(name=name, topics=tags, description=description), en, zh)


class Areas(unittest.TestCase):
    def test_real_sources_without_curated_answers(self):
        graph = ("combinatorics", "graph-theory", "crossing-number", "discrete-geometry")
        self.assertEqual(topic("Math", "notes", graph, "# A complete bipartite graph"), "discrete")
        self.assertEqual(topic("Math", "notes", graph, zh="# 完全二部图删去两条边"), "discrete")
        self.assertEqual(topic("Math", "cycle-clique-critical", graph), "discrete")
        self.assertEqual(topic("Math", "crossing", zh="# 交叉数"), "")
        self.assertEqual(topic("Math", "four-state-tree-reconstruction",
                               ["broadcasting-on-trees", "information-theory"]), "probability")
        self.assertEqual(topic("Math", "new", ["convex-geometry", "dynamical-systems"],
                               "# A floating hexagon", "# 六边形的周期"), "dynamical-systems")
        self.assertEqual(topic("Math", "notes", ["numerical-linear-algebra"]), "numerical-analysis")
        self.assertEqual(topic("Physics", "bounce-spectrum-depth", ["gravitational-waves", "cosmology"]),
                         "cosmology")
        self.assertEqual(topic("Physics", "new", ["black-hole-evaporation"]), "gravity")
        self.assertEqual(topic("Physics", "quantum-clock-readout", ["quantum-information", "quantum-measurement"]),
                         "quantum-mechanics")
        self.assertEqual(topic("AI", "softmax-robustness", ["language-models", "shared-softmax"],
                               "# Equal entropy in a shared softmax head"), "language-models")
        self.assertEqual(topic("AI", "softmax-branch-survival"), "memory")
        self.assertEqual(topic("AI", "softmax-tail-mass"), "attention")
        self.assertEqual(topic("AI", "centered-maxrl-weights", ["language-models"]), "reinforcement-learning")

    def test_other_areas_and_explicit_ties(self):
        for field, keys in areas.AREAS.items():
            self.assertGreater(len(keys), 5)
            self.assertTrue(set(areas.TOPICS[field]) <= areas.PARENTS[field].keys())
            for key in keys:
                self.assertEqual(topic(field,"opaque",["area-" + key]), key)
                for lang in ("zh", "en"):
                    self.assertTrue(areas.title(field, key, lang))
        self.assertEqual(topic("Math", "new", ["topology", "area-matrix"]), "matrix")
        self.assertFalse(topic("Math","notes",["area-topology","area-matrix"]))
        self.assertFalse(topic("Math","no-idea",["python","lean4","formal-verification"]))
        self.assertEqual(topic("Physics","navier-stokes"), "fluid-dynamics")
        self.assertEqual(topic("Math","navier-stokes"), "differential-equations")

    def test_every_area_has_wide_and_narrow_art(self):
        # Repo checkouts on Actions are named .github. Use the owner in the profile instead.
        match = re.search("Myles-(AI|Math|Physics)-Research/", (p.PROFILE/"README.md").read_text(encoding="utf8"))
        self.assertIsNotNone(match)
        field = match[1]
        names = [*areas.AREAS[field], "studies"]
        paths, files = area_art.directory(p.PROFILE, field, names)
        self.assertEqual(set(names), set(paths))
        for key in names:
            for lang in ("en","zh"):
                for suffix in ("", "-xs", "-m", "-tab"):
                    svg = f"{paths[key]}-{lang}{suffix}.svg"
                    if paths[key].startswith("auto/"):
                        self.assertIn(svg[5:], files)
                    else:
                        self.assertTrue((p.PROFILE/"art"/svg).is_file())
        self.assertTrue(all(v["area"] in areas.AREAS[field] for v in PICKS.values()))

    def test_growth_no_timing_or_unrelated_matches(self):
        def choose(n):
            rows = [dict(id=i, name=f"coral-reefs-{i}", topics=["coral-reefs"],
                         description="Coral reefs under changing tides") for i in range(n)]
            return areas.plan("Math", rows, {}, {})
        self.assertTrue(all(c.area=="studies" and c.subject=="coral-reefs"
                            for c in choose(4).values()))
        self.assertTrue(all(c.area=="coral-reefs" for c in choose(5).values()))
        rows = [dict(id=i, name="formal-verification-"+str(i), topics=["formal-verification"],
                     description="Formal verification") for i in range(10)]
        self.assertTrue(all(c.area=="studies" and not c.subject for c in areas.plan("Math", rows, {}, {}).values()))


class EndToEnd(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        for filename in p.PROFILES:
            (self.folder/filename).write_text(
                "Intro\n\n"+directory.MARKER+"\n\n"+p.START+"\n"+p.END+"\n\nEnd\n",encoding="utf8")

    def cycle(self, rows, read=lambda *_: None):
        p.sync(ORG, self.folder, api(*rows,org=ORG), read)
        return [(self.folder/f).read_text(encoding="utf8") for f in p.PROFILES]

    def test_one_project_appears_immediately_and_cache_recovers(self):
        item = row("primes",ORG,id=920,topics=["number-theory"])
        en,zh = self.cycle([item])
        self.assertIn('alt="Number theory"', en)
        self.assertIn('alt="数论"', zh)
        self.assertNotIn("New projects", en)
        self.assertNotIn("新增项目", zh)
        self.assertNotIn("alt=\"Topology\"",en)
        self.assertIn("/primes\"",en)
        self.assertEqual([en,zh],self.cycle([item],lambda *_: self.fail("unexpected read")))
        self.assertEqual([en,zh],self.cycle([item]))
        (self.folder/"art/auto/number-theory-en.svg").unlink()
        self.assertEqual([en,zh],self.cycle([item]))
        self.assertTrue((self.folder/"art/auto/number-theory-en.svg").is_file())
        renamed=dict(item,name="renamed")
        en2,zh2=self.cycle([renamed])
        self.assertIn("/renamed\"",en2)
        self.assertNotIn("/primes\"",zh2)
        self.assertNotIn("/renamed\"",self.cycle([])[0])

    def test_one_card_per_id_folds_count_and_reclassification(self):
        rows = [row("note-"+str(k),ORG,id=350+k,topics=["graph-theory"]) for k in range(7)]
        first = self.cycle(rows)
        for text in first:
            self.assertEqual(text.count("<details>"),1)
            self.assertEqual(text.split("<details>")[0].count("open-"),2)
            self.assertEqual(text.count("open-"),7)
        self.assertIn("Show 5 more",first[0])
        self.assertIn("展开其余 5 项",first[1])
        with self.assertRaises(ValueError):
            self.cycle([*rows,dict(rows[0],name="duplicate-id")])
        self.assertEqual(self.cycle(rows),first)
        changed = [dict(rows[0],topics=["area-probability"]),*rows[1:]]
        self.assertIn('alt="Probability"',self.cycle(changed)[0])

    def test_uncertain_fallback_and_broken_art_keep_content(self):
        rows=[row("sample-topic",ORG,id=20),row("ramsey",ORG,id=21)]
        with patch.object(area_art,"bundle",side_effect=ValueError("bad art")):
            en,zh=self.cycle(rows)
        self.assertIn("### Independent studies",en)
        self.assertIn("### 图论与组合数学",zh)
        for text in (en,zh):
            self.assertEqual(text.count("open-"),2)
        with self.assertRaises(ValueError):
            directory.verify(p,ORG,en,["sample-topic"])

    def test_curated_label_survives_rename_and_stale_links_disappear(self):
        chosen={100:dict(area="matrix",checked="initial",en="Question?",zh="问题？",
                         pdf="main.pdf",lean="Check.lean",chinese=True)}
        item=row("new-name",ORG,id=100,pushed_at="initial")
        with patch.object(directory,"PICKS",chosen):
            en,zh=self.cycle([item],lambda *_: self.fail("no initial fetch"))
            self.assertIn("/new-name/blob/main/Check.lean",en)
            self.assertIn("/new-name/blob/main/README.zh.md",zh)
            en,zh=self.cycle([dict(item,pushed_at="next")])
            self.assertNotIn("Check.lean",en)
            self.assertNotIn("README.zh.md",zh)
            self.assertIn("问题？",zh)
