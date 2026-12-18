"""Run selected operations in isolation from earlier jobs."""
import json
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from collect_job import collect
from packet_report import hashes, render

ROOT = Path(__file__).resolve().parent
OPERATIONS = {
    "05.01": ("Axiomatic Method", ROOT / "05_Mathematical_and_Formal_Verification/05.01_axiomatic_method/operation.py"),
    "01.02": ("Noncontradiction", ROOT / "01_Foundational_Logic/01.02_noncontradiction/operation.py"),
}


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf8")


def run(source, destination):
    raw = source.read_bytes()
    job = json.loads(raw)
    selected = job["entries"]
    if not selected or len(set(selected)) != len(selected) or not set(selected) <= OPERATIONS.keys():
        raise ValueError("Select distinct supported operations")
    engine = runpy.run_path(str(OPERATIONS["05.01"][1]))
    with TemporaryDirectory() as directory:
        for key in selected:
            name, script = OPERATIONS[key]
            folder = Path(directory) / key
            folder.mkdir()
            rows = []
            for case in runpy.run_path(str(script))["cases_for"](job):
                rows.append(engine["check"](dict(zip(("name", "axioms", "facts", "claim", "expected"), case, strict=True))))
            save(folder / "metadata.json", {"id": key, "name": name, "logic": "classical propositional",
                                            "script": script.relative_to(ROOT).as_posix()})
            save(folder / "results.json", rows)
        summary = collect(Path(directory), destination)
    (destination / "input.json").write_bytes(raw)
    save(destination / "manifest.json", {"version": 1, "sha256": hashes(destination)})
    render(destination)
    return all(s["passed"] == s["checks"] for s in summary.values())


if __name__ == "__main__":
    sys.exit(0 if run(Path(sys.argv[1]), Path(sys.argv[2])) else 1)
