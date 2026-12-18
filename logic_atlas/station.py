"""Local document station. All interactive input lives in main()."""
import argparse
import csv
import json
import re
import shutil
import tempfile
import zipfile
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

from run_job import ROOT, run, save
from packet_report import hashes
from reading_layer import classify, fingerprint
import argument_coach

RULES = {
    "Operator": "causes?|creates?|changes?|acts?|produces?",
    "Readout": "observed?|measures?|evidence|results?|counts?",
    "Boundary": "if|unless|only|except|limits?",
    "Invariant": "always|never|must|necessarily|every",
    "Transition": "then|before|after|becomes?|until",
    "State": "is|are|was|were|remains?",
}


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "head"):
            self.hidden += 1
        elif tag in ("p", "li", "div", "br", "tr", "h1", "h2", "h3"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "head"):
            self.hidden = max(0, self.hidden - 1)
        elif tag in ("p", "li", "div", "tr", "h1", "h2", "h3"):
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def extract(path):
    ext = path.suffix.lower()
    if ext == ".docx":
        with zipfile.ZipFile(path) as doc:
            body = ElementTree.fromstring(doc.read("word/document.xml"))
        text = "\n".join("".join(t.text or "" for t in p.iterfind(".//{*}t"))
                         for p in body.iterfind(".//{*}p"))
    elif ext == ".pdf":
        from pypdf import PdfReader
        text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    elif ext in (".txt", ".md", ".html", ".htm"):
        text = path.read_text(encoding="utf-8-sig")
        if ext.startswith(".ht"):
            parser = Reader()
            parser.feed(text)
            parser.close()
            text = "".join(parser.parts)
    else:
        raise ValueError("Unsupported format " + ext)
    if not text.strip():
        raise ValueError("No readable text. Scans may need OCR.")
    return text


def review(path, packet):
    text = extract(path)
    packet.mkdir()
    (packet / "source.txt").write_text(text, encoding="utf8")
    report = ["# Document review", "", "English keyword matches only. No formal verdict.",
              "Line numbers refer to source.txt in the packet."]
    findings = argument_coach.analyze(text)
    coaching = argument_coach.render(findings)
    save(packet / "coach.json", findings)
    (packet / "coach.md").write_text(coaching, encoding="utf8")
    report.extend(["", coaching])
    results = {}
    for category, pattern in RULES.items():
        matches = [{"line": i, "quote": line.strip()} for i, line in enumerate(text.splitlines(), 1)
                   if re.search(r"\b(?:" + pattern + r")\b", line, re.I)]
        results[category] = matches
        report.extend(["", f"## {category} ({len(matches)})", ""])
        for row in matches:
            report.extend(["    " + str(row["line"]) + "  " + row["quote"], ""])
    matches = classify(text)
    report.extend(["", "## Atlas candidates", "",
                   "Generated, unreviewed guidance. Check each cue in context.", ""])
    if not matches:
        report.append("No literal Atlas cues found.")
    for key, match in matches.items():
        row = match["classification"]
        first = match["hits"][0]
        report.extend([f"### {key} {row['entry']} ({row['family']})", "",
                       f"First match on line {first['line']} — {first['cue']}", "",
                       row["use_when"], "", "Limits — " + row["do_not_use_when"], ""])
    save(packet / "classifications.json", {"catalog_hash": fingerprint(), "matches": matches})
    save(packet / "results.json", results)
    save(packet / "rules.json", RULES)
    save(packet / "manifest.json", {"sha256": hashes(packet)})
    (packet / "report.md").write_text("\n".join(report), encoding="utf8")


def queue(folder):
    listing = folder / "_queue.csv"
    metadata = {}
    if listing.exists():
        with listing.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                item = row["item"].replace("\\", "/")
                if item in metadata or not (folder / item).resolve().is_relative_to(folder.resolve()):
                    raise ValueError("Duplicate or invalid queue item")
                metadata[item] = (int(row["priority"] or 100), row["series"] or "General", row["group"] or "")
    for file in folder.rglob("*"):
        if file.is_file() and file != listing and file.resolve().is_relative_to(folder.resolve()):
            metadata.setdefault(file.relative_to(folder).as_posix(), (100, "General", ""))
    return sorted(metadata.items(), key=lambda pair: (*pair[1], pair[0]))


def slug(value):
    return re.sub(r"[^\w-]", "-", value)[:40]


def process(source, output, settings, force=False, single=None):
    source, output = source.resolve(), output.resolve()
    if not source.is_dir() or output.is_relative_to(source) and single is None:
        raise ValueError("Choose an existing inbox and a separate output folder outside it")
    items = queue(source) if single is None else [(single, (100, "General", ""))]
    output.mkdir(parents=True, exist_ok=True)
    failed = output / "_failed"
    failed.mkdir(exist_ok=True)
    count = 0
    version = sha256(Path(__file__).read_bytes() +
                     (ROOT / "argument_coach.py").read_bytes() +
                     (ROOT / "reading_layer/__init__.py").read_bytes()).hexdigest()
    for item, (priority, series, group) in items:
        path = source / item
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        name = "_".join([stamp, slug(series), slug(path.stem), slug(settings["station"])])
        print(priority, series, group, item)
        try:
            raw = path.read_bytes()
            formal = path.suffix.lower() == ".json"
            receipt = dict(item=item, priority=priority, series=series, group=group,
                           catalog_hash=fingerprint(),
                           station=settings["station"], input_hash=sha256(raw).hexdigest(),
                           method="formal" if formal else "keyword review", version=version)
            if not formal and not force and settings["skip_if_done"]:
                if completed(output, receipt):
                    print("Already processed")
                    continue
            with tempfile.TemporaryDirectory(dir=output) as tmp:
                snapshot = Path(tmp) / ("input" + path.suffix)
                snapshot.write_bytes(raw)
                packet = Path(tmp) / "packet"
                if formal:
                    ok = run(snapshot, packet)
                else:
                    review(snapshot, packet)
                    ok = True
                if formal:
                    receipt["operation_ids"] = list(json.loads((packet / "summary.json").read_bytes()))
                else:
                    receipt["candidate_ids"] = list(json.loads((packet / "classifications.json").read_bytes())["matches"])
                dest = output if ok else failed
                if not ok:
                    count += 1
                    print("Unexpected formal outcome")
                final = dest / name
                packet.rename(final)
                report = dest / (name + ".md")
                if formal:
                    body = (final / "report.md").read_text(encoding="utf8")
                    body = body.replace("](input.json)", f"]({name}/input.json)")
                    body = body.replace("](entries/", f"]({name}/entries/")
                    report.write_text(body, encoding="utf8")
                else:
                    shutil.copyfile(final / "report.md", report)
                save(dest / (name + ".receipt.json"), dict(receipt, run_id=name, passed=ok,
                     report_hash=sha256(report.read_bytes()).hexdigest()))
                print(report)
        except Exception as error:
            count += 1
            reason = f"{type(error).__name__}: {error}"
            save(failed / (name + ".json"), {"item": item, "reason": reason})
            print(reason)
    print(len(items), "items,", count, "failed")
    return count


def completed(output, receipt):
    for file in output.glob("*.receipt.json"):
        try:
            old = json.loads(file.read_bytes())
            if all(old.get(k) == v for k, v in receipt.items()):
                packet = output / file.name.removesuffix(".receipt.json")
                report = output / (packet.name + ".md")
                if (sha256(report.read_bytes()).hexdigest() == old["report_hash"]
                        and hashes(packet) == json.loads((packet / "manifest.json").read_bytes())["sha256"]
                        and report.read_bytes() == (packet / "report.md").read_bytes()):
                    return True
        except (ValueError, KeyError, OSError):
            continue
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["one", "inbox"])
    parser.add_argument("--file", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    settings = json.loads((ROOT / "station.json").read_bytes())
    folder = ROOT / settings["source_folder"]
    single = None
    output = args.output
    if args.mode == "one":
        path = args.file or Path(input("Document path: ").strip().strip('"'))
        folder, single = path.absolute().parent, path.name
        if not output:
            answer = input("Output folder (Enter for configured outbox): ").strip().strip('"')
            output = Path(answer) if answer else None
    return int(bool(process(folder, output or ROOT / settings["output_folder"], settings, args.force, single)))


if __name__ == "__main__":
    raise SystemExit(main())
