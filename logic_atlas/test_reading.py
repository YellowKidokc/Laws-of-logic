import csv
import unittest
from pathlib import Path

from reading_layer import catalog, classify


class Reading(unittest.TestCase):
    def test_alignment(self):
        with Path(__file__).with_name("CATALOG.csv").open(encoding="utf-8-sig") as stream:
            names = {row["id"]: row["entry"] for row in csv.DictReader(stream)}
        self.assertEqual(names, {k: row["entry"] for k, row in catalog().items()})

    def test_candidate(self):
        hit = classify("Introduction\nLaw of Identity")["01.01"]
        self.assertEqual(hit["hits"][0]["line"], 2)
        self.assertIn("checker_questions", hit["classification"])
