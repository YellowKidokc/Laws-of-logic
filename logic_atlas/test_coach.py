import unittest
from pathlib import Path
from argument_coach import analyze, render


class Coach(unittest.TestCase):
    def test_support(self):
        rows = analyze(Path(__file__).with_name("coach_example.txt").read_text())
        self.assertEqual(len(rows[-1]["nearby_support"]), 2)
        self.assertEqual(rows[-1]["claim"], "the universe has a cause.")
        self.assertIn("boundary case", render(rows))

    def test_direction(self):
        row = analyze("We left because it rained.")[0]
        self.assertEqual(row["claim"], "We left")
        self.assertEqual(row["nearby_support"], [(1, "it rained.")])
        self.assertEqual(analyze("A cat slept."), [])
        self.assertFalse(analyze("Another subject.\n\nThus we left.")[0]["nearby_support"])
