#!/usr/bin/env python3
"""Replay the written examples or evaluate one local JSON request."""
from argparse import ArgumentParser
from json import dump, load
from pathlib import Path
import sys
from atlas_logic import (FiniteModel, classical_entails, fde_entails, finite_truth,
                         intuitionistic_truth, modal_truth, temporal_truth)
from atlas_methods import belief_bounds, combine_dempster, fca_closure, grounded, mass_assignment


def assignment(data):
    return mass_assignment(data["frame"], ((r["subset"], r["mass"]) for r in data["masses"]))


def check(req):
    mode = req["mode"]
    if mode == "classical":
        return classical_entails(req["premises"], req["conclusion"])
    if mode == "finite_fol":
        return {"true_in_model": finite_truth(req["sentence"], FiniteModel.from_json(req["model"]))}
    if mode == "fde":
        return fde_entails(req["premises"], req["conclusion"])
    if mode == "modal":
        return {"true_at_world": modal_truth(req["formula"], req["world"], req["successors"],
                                             req["valuations"])}
    if mode == "intuitionistic":
        return {"forced_at_world": intuitionistic_truth(req["formula"], req["world"], req["order"], req["forcing"])}
    if mode == "temporal":
        return {"true_at_index": temporal_truth(req["formula"], req["index"], req["trace"])}
    if mode == "grounded":
        return grounded(req["arguments"], req["attacks"])
    if mode in {"belief_bounds", "dempster_combine"}:
        left = assignment(req["assignment"])
        if mode == "belief_bounds":
            return {k: str(v) for k, v in belief_bounds(left, req["hypothesis"]).items()}
        (frame, masses), conflict = combine_dempster(
            left, assignment(req["right"]),
            distinct_sources_attested=req.get("distinct_sources_attested", False))
        return {"frame": sorted(frame), "conflict": str(conflict), "masses": [
            {"subset": subset, "mass": str(m)}
            for subset, m in sorted((sorted(s), m) for s, m in masses.items())]}
    if mode == "fca":
        extent, intent = fca_closure(req["attributes"], req["objects"], req["seed"])
        return {"extent": extent, "closed_intent": intent}
    raise ValueError(f"unsupported semantics: {mode!r}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("request", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        source = args.request or Path(__file__).with_name("examples.json")
        with source.open(encoding="utf-8") as f:
            request = load(f)
        if isinstance(request, list):
            answer = [{"id": r["id"], "mode": r["mode"], "result": check(r)} for r in request]
        else:
            answer = check(request)
        dump(answer, sys.stdout, indent=2, sort_keys=True)
        print()
    except (KeyError, ValueError, TypeError, IndexError, RecursionError, OSError) as exc:
        parser.exit(2, f"Invalid request: {exc}\n")


if __name__ == "__main__":
    main()
