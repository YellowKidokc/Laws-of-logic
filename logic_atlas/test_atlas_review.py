import json
import re
import tempfile
import unittest
from pathlib import Path

from station import review


class AtlasReview(unittest.TestCase):
    def test_review_and_document_contract(self):
        root = Path(__file__).resolve().parent
        html = (root.parent / "papers/Consilience-Argument-Coach.html").read_text(encoding="utf8")
        ids = re.findall(r"atom:\{\s*id:'([^']+)", html)
        notes = json.loads(re.search(r"var reviews=(.+);", html)[1])
        self.assertEqual(len(ids), 19)
        self.assertCountEqual(ids, notes.keys())
        for fields in notes.values():
            self.assertEqual(len(fields), 4)
            self.assertTrue(all(field.strip() for field in fields))
        with tempfile.TemporaryDirectory() as tmp:
            packet = Path(tmp) / "sample"
            review(root / "coach_example.txt", packet)
            rows = json.loads((packet / "coach.json").read_bytes())
            self.assertTrue(rows)
            for row in rows:
                self.assertTrue(row["line"] and row["quote"] and row["lessons"])
                for lesson in row["lessons"]:
                    self.assertTrue(lesson["title"] and lesson["risk"] and lesson["repair"])
