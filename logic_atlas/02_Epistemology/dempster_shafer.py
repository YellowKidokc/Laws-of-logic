"""Three scoped epistemic operations. None is a universal truth score."""
from collections import defaultdict
from fractions import Fraction


def mass_assignment(frame, rows):
    """Build a sparse normalized mass map. Exact masses use int, str, or Fraction."""
    frame = frozenset(frame)
    if not frame:
        raise ValueError("frame must be nonempty")
    masses = defaultdict(Fraction)
    for subset, amount in rows:
        subset = frozenset(subset)
        if not subset or not subset <= frame:
            raise ValueError("mass can only be assigned to nonempty subsets of the frame")
        if type(amount) not in (int, str, Fraction):
            raise ValueError("represent a mass as an exact integer, fraction, or decimal string")
        amount = Fraction(amount)
        if amount < 0:
            raise ValueError("negative mass is invalid")
        masses[subset] += amount
    if sum(masses.values()) != 1:
        raise ValueError("masses must sum to 1")
    return frame, {key: value for key, value in masses.items() if value}


def belief_bounds(assignment, hypothesis):
    frame, masses = assignment
    hypothesis = frozenset(hypothesis)
    if not hypothesis <= frame:
        raise ValueError("hypothesis must be a subset of the frame")
    belief = sum((m for s, m in masses.items() if s <= hypothesis), Fraction())
    plausibility = sum((m for s, m in masses.items() if s & hypothesis), Fraction())
    return {"belief": belief, "plausibility": plausibility}


def combine_dempster(left, right, *, distinct_sources_attested=False):
    """Return unnormalized conflict and normalized masses, or reject total conflict."""
    if distinct_sources_attested is not True:
        raise ValueError("explicitly attest source distinctness; this code cannot test it")
    frame, left_masses = left
    right_frame, right_masses = right
    if frame != right_frame:
        raise ValueError("mass assignments must use the same frame")
    combined = defaultdict(Fraction)
    for a, ma in left_masses.items():
        for b, mb in right_masses.items():
            combined[a & b] += ma * mb
    conflict = combined.pop(frozenset(), Fraction())
    if conflict == 1:
        raise ValueError("total conflict: normalized Dempster combination is undefined")
    return (frame, {s: m / (1 - conflict) for s, m in combined.items()}), conflict
