import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from packet_report import render
from run_job import ROOT, run


class Packet(unittest.TestCase):
    def test_rebuild_and_tamper(self):
        with TemporaryDirectory() as base:
            packet = Path(base) / "job"
            source = ROOT / "psr_job.json"
            self.assertTrue(run(source, packet))
            self.assertEqual(source.read_bytes(), (packet / "input.json").read_bytes())
            report = packet / "report.md"
            original = report.read_bytes()
            report.write_text("old")
            render(packet)
            self.assertEqual(original, report.read_bytes())
            with self.assertRaises(FileExistsError):
                run(source, packet)
            (packet / "entries/05.01/results.json").write_text("[]")
            with self.assertRaises(ValueError):
                render(packet)

    def test_unexpected_verdict(self):
        with TemporaryDirectory() as base:
            source = Path(base) / "question.json"
            job = json.loads((ROOT / "psr_job.json").read_bytes())
            job.update(entries=["05.01"], expected="countermodel")
            source.write_text(json.dumps(job))
            packet = Path(base) / "packet"
            self.assertFalse(run(source, packet))
            self.assertIn("Unexpected", (packet / "report.md").read_text())
