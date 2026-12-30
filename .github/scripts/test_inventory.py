"""Offline regression checks for the directory's rolling inventory."""

from datetime import date, timedelta
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

import inventory as inv
from test_projects import api, row, TEXT, ORG


class ReviewTests(TestCase):
    def test_age_and_coverage(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            report = folder / "inventory.json"
            header = folder / "header.svg"
            header.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding="utf8")
            title = f'<img src="https://raw.githubusercontent.com/{ORG}/.github/main/profile/header.svg">'
            base = title + "\n" + TEXT
            for doc in inv.projects.PROFILES:
                (folder / doc).write_text(base + f"[project](https://github.com/{ORG}/x)", encoding="utf8")
            get = api(row("x"), row("fork", fork=True))
            start = date(2026, 12, 27)
            self.assertTrue(inv.refresh(ORG, folder, report, start, get))
            old = report.read_bytes()
            self.assertEqual(json.loads(old)["status"], "ok")
            for n in (0, 1, 27):
                self.assertFalse(inv.refresh(ORG, folder, report, start + timedelta(days=n),
                                             Mock(side_effect=AssertionError)))
            due = start + timedelta(days=28)
            with self.assertRaises(TimeoutError):
                inv.refresh(ORG, folder, report, due, Mock(side_effect=TimeoutError))
            self.assertEqual(report.read_bytes(), old)
            (folder / "README.md").write_text(base, encoding="utf8")
            header.write_text("broken", encoding="utf8")
            with patch("builtins.print") as note:
                self.assertTrue(inv.refresh(ORG, folder, report, due, get))
                self.assertIn("::warning::", note.call_args_list[0].args[0])
            result = json.loads(report.read_bytes())
            self.assertEqual(result["profiles"]["en"]["missing_public_projects"], ["x"])
            self.assertEqual(result["language_mismatches"], 1)
            self.assertEqual(result["invalid_or_missing_images"], ["header.svg"])
            self.assertEqual(result["checked_on"], due.isoformat())
            self.assertTrue(inv.due(report, ORG, start))
            report.write_text("invalid", encoding="utf8")
            self.assertTrue(inv.due(report, ORG, due))
