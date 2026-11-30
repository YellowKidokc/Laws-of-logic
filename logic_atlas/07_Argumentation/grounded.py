"""Three scoped epistemic operations. None is a universal truth score."""
from collections import defaultdict
from fractions import Fraction


def grounded(arguments, attacks):
    """Dung grounded labeling with a positive iteration trace."""
    arguments = set(arguments)
    incoming = {a: set() for a in arguments}
    outgoing = {a: set() for a in arguments}
    for a, b in attacks:
        if a not in arguments or b not in arguments:
            raise ValueError("attack endpoint is not a declared argument")
        incoming[b].add(a)
        outgoing[a].add(b)
    accepted = set()
    trace = []
    while True:
        attacked = {b for a in accepted for b in outgoing[a]}
        nxt = {a for a in arguments if incoming[a] <= attacked}
        if accepted == nxt:
            break
        trace.append(sorted(nxt - accepted))
        accepted = nxt
    return {"in": sorted(accepted), "out": sorted(attacked),
            "undecided": sorted(arguments - accepted - attacked), "rounds": trace}
