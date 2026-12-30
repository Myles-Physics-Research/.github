"""Contract and portability tests for the SVG fragments (no rendering backend)."""

from unittest import TestCase, main
from xml.etree import ElementTree as ET

import motifs


class MotifTests(TestCase):
    fields = ("AI", "Math", "Physics")

    def test_fixed_art_does_not_follow_the_slug(self):
        plates = set()
        for field in self.fields:
            for index in (0, 1):
                art = motifs.draw(field, "review", index)
                self.assertEqual(art, motifs.draw(field, "new-title", index))
                plates.add(art)
        self.assertEqual(len(plates), 6)

    def test_unreviewed_variants_stay_in_a_small_envelope(self):
        for field in self.fields:
            choices = {motifs.draw(field, f"section-{i}") for i in range(100)}
            self.assertLessEqual(len(choices), 6)
            self.assertGreaterEqual(len(choices), 2)
            for art in choices:
                root = ET.fromstring(art)
                self.assertTrue(root[0].get("d").startswith("M6 48"))
                self.assertLess(len(art), 12000)
                for element in root.iter():
                    self.assertIn(element.tag, {"g", "path", "circle", "ellipse"})
                    self.assertNotIn("id", element.attrib)
                    for name, value in element.attrib.items():
                        self.assertNotIn(name, ("style", "href", "filter"))
                        if name in ("fill", "stroke"):
                            self.assertIn(value, {"none", "currentColor", "url(#blue)",
                                                  "url(#gold)", "url(#s)"})

    def test_key_is_never_rendered(self):
        key = 'x"><title>untrusted</title>'
        for field in self.fields:
            art = motifs.draw(field, key)
            self.assertEqual(art, motifs.draw(field, key))
            self.assertNotIn("untrusted", art)

    def test_invalid_approval_index(self):
        for value in (-1, 2, True, 1.0, "0"):
            with self.assertRaises(ValueError):
                motifs.draw("AI", "name", value)


if __name__ == "__main__":
    main()
