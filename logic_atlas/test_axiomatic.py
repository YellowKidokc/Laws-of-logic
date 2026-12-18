import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from collect_job import collect

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / "05_Mathematical_and_Formal_Verification/05.01_axiomatic_method/operation.py"


class Axiomatic(unittest.TestCase):
    def test_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, packet = Path(tmp)/"run", Path(tmp)/"packet"
            subprocess.run([sys.executable, "-B", SCRIPT, source], check=True)
            summary = collect(source, packet)
            self.assertEqual(summary["05.01"], {"checks": 11, "passed": 11, "countermodels": 6})
            rows = json.loads((packet/"entries/05.01/results.json").read_text())
            self.assertEqual(rows[0]["result"], rows[6]["result"])
            self.assertEqual(rows[3]["result"]["countermodel"],
                             {"contingent": True, "explained": True, "unique_explanation": False})
            with self.assertRaises(FileExistsError):
                collect(source, packet)

    def test_optional_solver(self):
        try:
            import sympy as s
        except ImportError:
            self.skipTest("optional SymPy oracle")

        def translate(form):
            op, *args = form
            if op == "atom":
                return s.Symbol(args[0])
            return {"not": s.Not, "implies": s.Implies, "iff": s.Equivalent}[op](*map(translate, args))

        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, "-B", SCRIPT, tmp], check=True)
            for row in json.loads((Path(tmp)/"05.01/results.json").read_text()):
                theory = s.And(*map(translate, row["axioms"] + row["facts"]))
                failure = theory & ~translate(row["claim"])
                status = "entails"
                if s.satisfiable(theory) is False:
                    status = "vacuous_entailment"
                elif s.satisfiable(failure) is not False:
                    status = "countermodel"
                    model = row["result"]["countermodel"]
                    self.assertEqual(failure.subs({s.Symbol(k): v for k, v in model.items()}), s.true)
                self.assertEqual(row["result"]["status"], status, row["name"])
