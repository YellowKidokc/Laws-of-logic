import tempfile
import unittest
from pathlib import Path

from station import process, queue


class Station(unittest.TestCase):
    def test_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inbox, out = root / "in", root / "out"
            inbox.mkdir()
            (inbox / "_queue.csv").write_text("item,priority,series,group\na.txt,9,A,A\nb.html,1,B,B\nc.txt,1,B,A\n")
            (inbox / "a.txt").write_text("Always check.")
            (inbox / "b.html").write_text("<script>never</script><p>If true</p>")
            self.assertEqual([i for i, _ in queue(inbox)], ["c.txt", "b.html", "a.txt"])
            settings = dict(station="test", skip_if_done=True)
            for force, expected in [(False, 2), (False, 2), (True, 4)]:
                self.assertEqual(process(inbox, out, settings, force), 1)
                self.assertEqual(len(list(out.glob("*.md"))), expected)
            report = next(out.glob("*_b_test.md")).read_text()
            self.assertIn("If true", report)
            self.assertNotIn("never", report)
            self.assertEqual((inbox / "a.txt").read_text(), "Always check.")
            self.assertEqual(len(list((out / "_failed").glob("*.json"))), 3)
