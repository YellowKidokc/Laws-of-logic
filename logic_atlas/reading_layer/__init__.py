"""Shared Atlas classification records and literal source matches."""
import json
import re
from functools import lru_cache
from hashlib import sha256
from pathlib import Path


@lru_cache(maxsize=1)
def catalog():
    records = {}
    for path in sorted(Path(__file__).parent.glob("*.json")):
        for record in json.loads(path.read_bytes()):
            key = record["id"]
            if key in records or record["folder"] != path.stem:
                raise ValueError(f"Check classification {key} in {path}")
            records[key] = record
    if len(records) != 146:
        raise ValueError("Expected the complete 146-entry Atlas")
    return records


def fingerprint():
    return sha256(json.dumps(catalog(), sort_keys=True).encode()).hexdigest()


def classify(text):
    matches = {}
    lines = text.splitlines()
    for key, record in catalog().items():
        cues = [record["entry"], *record["detection_cues"]]
        terms = sorted({s.strip() for s in cues if s.strip()}, key=lambda s: (-len(s), s))
        pattern = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, terms)) + r")(?!\w)", re.I)
        hits = [{"line": i, "cue": hit.group()} for i, line in enumerate(lines, 1)
                if (hit := pattern.search(line))]
        if hits:
            matches[key] = {"classification": record, "hits": hits}
    return matches
