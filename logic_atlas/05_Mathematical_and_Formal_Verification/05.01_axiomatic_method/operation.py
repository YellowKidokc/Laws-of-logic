"""Run classical propositional checks and write one entry's evidence."""
import json
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "01_Foundational_Logic/reference"))
import atlas_logic as logic


def check(case):
    premises = case["axioms"] + case["facts"]
    claim = case["claim"]
    result = logic.classical_entails(premises, claim)
    witness = result["countermodel"]
    if witness is not None:
        if not all(logic.classical_truth(p, witness) for p in premises) or logic.classical_truth(claim, witness):
            raise ValueError("Invalid countermodel")
    return dict(case, result=result, passed=result["status"] == case["expected"])


def cases_for(job):
    axioms, facts, claim = job["axioms"], job["facts"], job["claim"]
    expected = job["expected"]
    yield "Original claim", axioms, facts, claim, expected
    if expected == "entails":
        yield "Negated claim", axioms, facts, ["not", claim], "countermodel"
    for index in range(len(axioms)):
        reduced = axioms[:index] + axioms[index+1:]
        if str(index) in job.get("without_axiom", {}):
            yield f"Remove axiom {index+1}", reduced, facts, claim, job["without_axiom"][str(index)]
    yield "Restore original claim", axioms, facts, claim, expected


def cases():
    a, b = ["atom", "contingent"], ["atom", "explained"]
    rule = ["implies", a, b]
    na, nb = ["not", a], ["not", b]
    yield "baseline", [rule], [a], b, "entails"
    yield "missing fact", [rule], [], b, "countermodel"
    yield "missing principle", [], [a], b, "countermodel"
    yield "unsupported uniqueness", [rule], [a], ["atom", "unique_explanation"], "countermodel"
    yield "affirming consequent", [rule], [b], a, "countermodel"
    yield "conflict", [rule], [a, nb], b, "vacuous_entailment"
    yield "replay", [rule], [a], b, "entails"
    # SymPy 1.14 test_entails, with A and B renamed.
    yield "web1", [rule], [nb], a, "countermodel"
    yield "web2", [["iff", a, b]], [a], b, "entails"
    yield "web3", [], [], ["implies", rule, ["implies", na, nb]], "countermodel"
    yield "web4", [], [], ["implies", rule, ["implies", nb, na]], "entails"


def run():
    keys = ("name", "axioms", "facts", "claim", "expected")
    return [check(dict(zip(keys, row))) for row in cases()]


if __name__ == "__main__":
    results = run()
    target = Path(sys.argv[1]) / "05.01"
    target.mkdir(parents=True)
    metadata = {
        "id": "05.01", "version": 1, "logic": "classical propositional, exhaustive, <=16 atoms",
        "theme": "01.04, one fact. Contingency implies explanation is assumed for the baseline.",
        "scope": "No empirical or metaphysical verdict. Uniqueness is a separate proposition.",
        "web1-4": "https://github.com/sympy/sympy/blob/1.14.0/sympy/logic/tests/test_inference.py#L1 (test_entails, in order)",
        "sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                   for p in (Path(__file__), Path(logic.__file__))},
    }
    for name, data in (("metadata", metadata), ("results", results)):
        (target / (name + ".json")).write_text(json.dumps(data, indent=2) + "\n")
    sys.exit(0 if all(r["passed"] for r in results) else 1)
