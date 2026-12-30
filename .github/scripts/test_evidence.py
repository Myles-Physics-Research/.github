"""Offline checks for evidence outside the curated vocabulary."""

import unittest

from classify import classify
from sections import plan


def assignments(en="", zh="", description="", topics=(), count=3, prefix="coral-reefs"):
    rows = [dict(name=f"{prefix}-{i}", description=description, topics=list(topics))
            for i in range(count)]
    intros = {row["name"]: (en, zh) for row in rows}
    return {item.primary for item in plan("Math", rows, intros).values()}


class EmergingEvidenceTests(unittest.TestCase):
    def test_either_title_or_description_can_confirm_a_term(self):
        for evidence in (dict(en="# Coral reefs"), dict(zh="# 珊瑚礁（Coral reefs）"),
                         dict(description="A survey of coral-reefs"),
                         dict(en="# Coral reefs", prefix="survey", topics=["coral-reefs"])):
            with self.subTest(evidence=evidence):
                self.assertEqual(assignments(**evidence), {"coral-reefs"})
                self.assertEqual(assignments(count=2, **evidence), {""})
        self.assertEqual(assignments(zh="# 珊瑚礁研究"), {""})
        self.assertEqual(assignments(zh="# 代数拓扑"), {"topology"})

    def test_one_source_must_contain_the_whole_phrase(self):
        self.assertEqual(assignments("# Coral", "# Reefs"), {""})
        self.assertEqual(assignments("# Coral", description="Reefs and atolls"), {""})
        self.assertEqual(assignments(zh="# Coral", description="Reefs and atolls"), {""})
        self.assertEqual(assignments(description="Coral / reefs"), {""})

    def test_urls_and_templates_do_not_confirm_a_term(self):
        for noise in ("https://example.org/coral-reefs", "www.example.org/coral/reefs",
                      "example.org/coral-reefs", "[Coral reefs](index.md)",
                      "<a href='index.md'>Coral reefs</a>", "Coral reefs template",
                      "Starter kit for coral reefs", "Coral reefs 项目模板"):
            with self.subTest(noise=noise):
                self.assertEqual(assignments(description=noise), {""})
                self.assertEqual(assignments(zh="# " + noise), {""})
        self.assertEqual(assignments(en="# Hello world", prefix="hello-world"), {""})

    def test_ambiguous_projects_do_not_seed_a_new_section(self):
        self.assertEqual(assignments("# Coral reefs", topics=["topology", "number-theory"]), {""})
        self.assertEqual(assignments("# Coral reefs", description="Topology and number theory"), {""})
        self.assertEqual(assignments("# Topology", "# 数论", "Coral reefs"), {""})
        self.assertEqual(assignments("# Coral reefs", topics=["topology"]), {"topology"})

    def test_short_chinese_terms_keep_word_boundaries(self):
        self.assertEqual(classify("Math", {"description": "多数论证不适用"}), ())
        self.assertEqual(classify("Math", {"description": "少数论文引用了该方法"}), ())
        self.assertEqual(classify("Math", {"description": "解析数论的新问题"}), ("number-theory",))


if __name__ == "__main__":
    unittest.main()
