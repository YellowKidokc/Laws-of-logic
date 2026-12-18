def cases_for(job):
    claim = job["claim"]
    contradiction = ["and", claim, ["not", claim]]
    yield "Noncontradiction", [], [], ["not", contradiction], "entails"
    yield "Remove outer negation", [], [], contradiction, "countermodel"
    yield "Force conflicting facts", [], [claim, ["not", claim]], claim, "vacuous_entailment"
