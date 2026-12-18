"""Offline packet verification and Markdown rendering."""
import json
import sys
from hashlib import sha256
from pathlib import Path


def hashes(root):
    return {p.relative_to(root).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file()
            and p not in (root / "manifest.json", root / "report.md")}


def render(root):
    manifest = json.loads((root / "manifest.json").read_bytes())
    if manifest["sha256"] != hashes(root):
        raise ValueError("Packet evidence changed")
    job = json.loads((root / "input.json").read_bytes())
    summary = json.loads((root / "summary.json").read_bytes())
    lines = ["# " + job["question"], "", "Classical propositional logic. "
             "Results depend on the supplied assumptions. A countermodel shows one way a claim can fail. "
             "Vacuous entailment flags inconsistent premises.", "", "[Original input](input.json)"]
    for key in job["entries"]:
        folder = root / "entries" / key
        meta = json.loads((folder / "metadata.json").read_bytes())
        counts = summary[key]
        lines.extend(["", f"## {key} {meta['name']}", "",
                      f"{counts['passed']} of {counts['checks']} expected outcomes matched. "
                      f"[Evidence](entries/{key}/results.json)", ""])
        classification = folder / "classification.json"
        if classification.exists():
            record = json.loads(classification.read_bytes())
            lines.extend([f"Atlas family — {record['family']} ({record['enrich']['status']})",
                          "", record["guard"], ""])
        for row in json.loads((folder / "results.json").read_bytes()):
            result = row["result"]
            witness = result["countermodel"]
            details = "" if witness is None else " " + json.dumps(witness)
            flag = "" if row["passed"] else " **Unexpected**"
            lines.append(f"- {row['name']} — {result['status']}{details}{flag}")
    output = root / "report.md"
    if output.is_symlink() or (output.exists() and output.stat().st_nlink > 1):
        raise ValueError("Linked report path")
    output.write_text("\n".join(lines) + "\n", encoding="utf8")


if __name__ == "__main__":
    render(Path(sys.argv[1]))
