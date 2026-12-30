"""Offline checks for automatic chapters and missing illustrations."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import plates
import projects
import sections
from test_projects import api, row, TEXT


def layout(field):
    parts = [TEXT, "Hand-picked work"]
    for k in (*sections.EXISTING[field], sections.SERIES):
        parts.append(f"<!-- projects:auto:{k}:start -->\n<!-- projects:auto:{k}:end -->")
    return "\n\n".join(parts) + "\n"


class Chapters(TestCase):
    def test_subjects(self):
        for field, topics in sections.TOPICS.items():
            keys = set(topics) - set(sections.EXISTING[field])
            self.assertEqual(set(filter(None, plates.SUBJECTS[field])), keys)
            indices = {plates.preferred(field, k) for k in keys}
            self.assertEqual(len(keys), len(indices))
            self.assertLess(max(indices), len(plates.SUBJECTS[field]))
            self.assertGreaterEqual(plates.preferred(field, 'coral-reefs'), len(plates.SUBJECTS[field]))

    def test_independent_evidence(self):
        def decision(term, count, intro):
            names = [f"{term}-{i}" for i in range(count)]
            return sections.plan("Math", [row(n) for n in names],
                                 {n: (intro, "") for n in names})
        for term, n, intro in [("coral-reefs", 2, "# Coral reefs"),
                               ("coral-reefs", 3, "# Other things"),
                               ("working-draft", 3, "# Working draft"),
                               ("public-release", 3, "# Public release")]:
            self.assertTrue(all(not r.primary for r in decision(term, n, intro).values()))
        term = "coral-reefs"
        self.assertTrue(all(r.primary == term for r in decision(term, 3, "# Coral reefs").values()))

    def test_reject_lost_marker(self):
        text = layout("Physics").replace("auto:light:end", "auto:orbits:end")
        with self.assertRaises(ValueError):
            projects.parse(text, "Myles-Physics-Research")

    def test_fresh_layouts_without_moving_prior_chapters(self):
        # Deliberate hash collisions. Assignment is by date of the third member.
        names = ("zeta-stars", "beta-clouds", "terra-firma", "copper-mines", "alpha-rays")
        unit = projects.parse(layout("Math"), "Myles-Math-Research")
        routes, chosen = {}, {}
        offset = len(plates.SUBJECTS["Math"])

        def allocate(field, key, used):
            n = plates.select(field, key, used)
            self.assertEqual(chosen.setdefault(key, n), n)
            return n, {}

        with patch.object(plates, "render", side_effect=allocate), patch.object(
                plates, "preferred", return_value=offset):
            for term in names:
                new = {term + str(i): sections.Route(term) for i in range(3)}
                routes = {**new, **routes}
                projects.arrange("Math", [unit, unit], routes)
            routes = {"another": sections.Route(names[-1]), **routes}
            projects.arrange("Math", [unit, unit], routes)
        self.assertEqual(list(chosen.values()), [offset+i for i in (0, 1, 2, 3, 0)])

    def test_growth_and_safe_fallback(self):
        org = "Myles-Math-Research"
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            intro = layout("Math")
            for filename in projects.PROFILES:
                (folder / filename).write_text(intro, encoding="utf8")

            def cycle(n):
                rows = [row(f"coral-reefs-{i}", org=org) for i in range(n)]
                projects.sync(org, folder, api(*rows, org=org), lambda *_: "# Coral reefs")
                docs = [(folder / f).read_text(encoding="utf8") for f in projects.PROFILES]
                for doc in docs:
                    self.assertEqual(doc.count("Hand-picked work"), 1)
                    for item in rows:
                        self.assertEqual(doc.count(f'github.com/{org}/{item["name"]}'), 1)
                    self.assertEqual(projects.parse(doc, org).covered, set())
                return docs

            self.assertIn("New projects", cycle(2)[0])
            with patch.object(plates, "drawing", return_value="<g/>"):
                self.assertIn("新增项目", cycle(3)[1])
                self.assertFalse((folder / "art/auto").exists())

            def bundle(_field, key, used):
                svg = '<svg xmlns="http://www.w3.org/2000/svg"/>'
                return 1, {f"{key}-{lang}{s}.svg": svg for lang in ("en", "zh") for s in plates.SIZES}

            with patch.object(plates, "render", side_effect=bundle):
                docs = cycle(3)
                self.assertIn("auto/coral-reefs-en-xs.svg", docs[0])
                self.assertIn("auto/coral-reefs-zh-tab.svg", docs[1])
                self.assertNotIn("New projects", docs[0])
                self.assertEqual(len(list((folder / "art/auto").glob("*.svg"))), 8)
                self.assertEqual(cycle(3), docs)
                self.assertIn("2026 · 1 project", cycle(4)[0])
                self.assertNotIn("auto/coral-reefs-", cycle(1)[0])
                self.assertEqual(cycle(0), [intro, intro])
