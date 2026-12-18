"""Collect one fresh run directory into a separate job packet."""
import json
import shutil
from reading_layer import catalog, fingerprint
import sys
from pathlib import Path


def collect(source, destination):
    entries = sorted(source.glob("*/metadata.json"))
    if not entries:
        raise ValueError("No entry metadata")
    summary = {}
    for file in entries:
        entry = file.parent.name
        rows = json.loads(file.with_name("results.json").read_text())
        if json.loads(file.read_text())["id"] != entry or not rows:
            raise ValueError(entry)
        if entry not in catalog():
            raise ValueError(entry)
        summary[entry] = {"checks": len(rows), "passed": sum(r["passed"] for r in rows),
                           "countermodels": sum(r["result"]["status"] == "countermodel" for r in rows)}
    destination.mkdir(parents=True)
    index = {"catalog_hash": fingerprint(), "families": {k: catalog()[k]["family"] for k in summary}}
    (destination / "classifications.json").write_text(json.dumps(index, indent=2), encoding="utf8")
    for file in entries:
        shutil.copytree(file.parent, destination / "entries" / file.parent.name)
        target = destination / "entries" / file.parent.name / "classification.json"
        target.write_text(json.dumps(catalog()[file.parent.name], indent=2), encoding="utf8")
    (destination / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


if __name__ == "__main__":
    print(collect(Path(sys.argv[1]), Path(sys.argv[2])))
