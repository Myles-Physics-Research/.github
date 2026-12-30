"""Offline checks. Run python3 -B .github/scripts/test_classify.py."""

import unittest

from classify import classify, readme_title
from vocabulary import TOPICS


def repo(name="project", description=None, topics=()):
    return dict(name=name, description=description, topics=list(topics))


class ClassifyTests(unittest.TestCase):
    def test_specific_bilingual_metadata(self):
        for field, metadata, expected in [
            ("AI", repo("ROBotiCS-dynamics"), "robotics"),
            ("AI", repo(topics=["computer-vision"]), "vision"),
            ("Math", repo("Number_Theory"), "number-theory"),
            ("Math", repo(description="研究图论中的几个问题。"), "graph-theory"),
            ("Math", repo("loopover-5x5"), "puzzles"),
            ("Physics", repo("isco-pressure-bounds"), "orbits"),
            ("Physics", repo(description="量子光学中的测量问题"), "quantum-optics"),
            ("Physics", repo(topics=["gravitational-waves"]), "gravitational-waves"),
        ]:
            with self.subTest(field=field, metadata=metadata):
                self.assertEqual(classify(field, metadata), (expected,))

    def test_unknown_weak_and_cross_field_text(self):
        for field, metadata in [
            ("AI", repo("attention", "An agent with a network model for training.")),
            ("AI", repo("model", "学习、生成、推理、模型、网络和问题")),
            ("Math", repo("matrix", "Proof of a new bound in Lean.")),
            ("Physics", repo("field", "Space, time, motion, energy and light.")),
            ("Physics", repo("discovery", "ISCO2 and disco")),
            ("Math", repo("topologyXYZ", "Microtopology")),
            ("Math", repo("computer-vision", "A robotics system.")),
            ("AI", repo("new-direction", topics=["novel-github-key"])),
            ("AI", dict(name=None, description=None, topics=None)),
            ("AI", dict(name="", topics="robotics")),
            ("Other", repo("robotics")),
        ]:
            with self.subTest(field=field, metadata=metadata):
                self.assertEqual(classify(field, metadata), ())

    def test_title_is_weaker_than_metadata(self):
        self.assertEqual(classify("Math", repo(), "# Graph theory"), ("graph-theory",))
        self.assertEqual(classify("Math", repo(), zh="数论\n==="), ("number-theory",))
        self.assertEqual(classify("Math", repo("topology"), "# Graph theory"), ("topology",))
        self.assertEqual(classify("Math", repo(), "# Graph theory", "# 数论"), ())
        self.assertEqual(classify("Math", repo(), "This text mentions graph theory."), ())

    def test_readme_noise(self):
        for noise in [
            "# README for robotics", "# Installation for robotics", "# 使用说明 computer vision",
            "# [Robotics](guide.md)", "# [Robotics][1]", "# ![Robotics](img.png)",
            "# <a href='guide'>Robotics</a>", "# https://example.org/robotics",
            "<!--\n# Robotics\n-->", "<pre>\n# Robotics\n</pre>",
            "~~~python\n# Robotics\n~~~", "```python\n# Robotics\n```", "```\n# Robotics",
            "    # Robotics", "> # Robotics", "# `Robotics`",
            "---\ntitle: robotics\n---\n# New work", "## References\n# Robotics",
            "# Other work\n## Related work\nRobotics",
        ]:
            with self.subTest(noise=noise):
                self.assertEqual(classify("AI", repo(), noise), ())
        self.assertEqual(classify("AI", repo(description="See https://example.org/robotics")), ())

    def test_title_is_safe_as_secondary_evidence(self):
        self.assertEqual(readme_title("# [My topic](abc.md)"), "")
        self.assertEqual(readme_title("# <a href='index'>What is my topic?</a>"), "")
        self.assertEqual(readme_title("# Quick start for this topic"), "")
        self.assertEqual(readme_title("~~~\n# Fake heading\n~~~\n# Real heading"), "Real heading")
        self.assertEqual(readme_title("<!-- h -->\n# A topic [Link](https://example.org)"), "A topic")
        self.assertEqual(readme_title(None), "")

    def test_cross_topics_primary_and_limit(self):
        joint = repo("graph-theory-and-topology")
        self.assertEqual(classify("Math", joint), ())
        joint["description"] = "Topology of the underlying space"
        self.assertEqual(classify("Math", joint), ("topology", "graph-theory"))
        joint["topics"] = ["topology", "graph-theory", "number-theory"]
        self.assertEqual(classify("Math", joint), ("topology", "graph-theory"))
        joint["topics"].reverse()
        self.assertEqual(classify("Math", joint), ("topology", "graph-theory"))

    def test_equal_unordered_evidence_abstains(self):
        ambiguous = repo(topics=["topology", "number-theory", "topology"])
        self.assertEqual(classify("Math", ambiguous), ())
        self.assertEqual(classify("Math", ambiguous, "# Number theory", "# 数论"),
                         ("number-theory", "topology"))
        rival_tags = ["graph-theory", "number-theory"]
        self.assertEqual(classify("Math", repo("topology", topics=rival_tags)), ())
        self.assertEqual(classify("Math", repo("topology", topics=["topology", *rival_tags])),
                         ("topology",))
        self.assertEqual(classify("Math", repo(description="Topology and number theory")), ())
        self.assertEqual(classify("AI", repo(description="Model training",
                                             topics=["training", "inference"])), ())
        self.assertEqual(classify("AI", repo("robotics", topics=["computer-vision"])),
                         ("robotics", "vision"))
        repeated = repo(description="Computer vision", topics=["computer-vision", "robotics"])
        self.assertEqual(classify("AI", repeated, "# Computer vision"), ())
        self.assertEqual(classify("AI", repeated, "# Robotics and computer vision"), ())

    def test_every_output_is_allowlisted(self):
        for field, topics in TOPICS.items():
            for key, (_, _, phrases) in topics.items():
                guesses = [classify(field, repo(description=phrase)) for phrase in phrases]
                with self.subTest(field=field, key=key):
                    self.assertIn((key,), guesses)
                    for keys in guesses:
                        self.assertLessEqual(len(keys), 2)
                        self.assertTrue(set(keys) <= set(topics))


if __name__ == "__main__":
    unittest.main()
