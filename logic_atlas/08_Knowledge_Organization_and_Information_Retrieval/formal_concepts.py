"""Three scoped epistemic operations. None is a universal truth score."""
from collections import defaultdict
from fractions import Fraction


def fca_closure(attributes, rows, seed):
    """Return (extent, closed intent) for a finite fully specified binary context."""
    all_attrs = set(attributes)
    seed = set(seed)
    if not seed <= all_attrs:
        raise ValueError("undeclared seed attribute")
    rows = {obj: set(attrs) for obj, attrs in rows.items()}
    if any(not attrs <= all_attrs for attrs in rows.values()):
        raise ValueError("undeclared row attribute")
    extent = {obj for obj, attrs in rows.items() if seed <= attrs}
    intent = all_attrs.intersection(*(rows[obj] for obj in extent))
    return sorted(extent), sorted(intent)
