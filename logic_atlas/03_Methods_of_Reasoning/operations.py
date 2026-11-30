"""Operations with explicitly provided observations and constraints."""
from itertools import product
from math import prod,isfinite
def finite_constraints(domains, allowed):
    """Allowed-table constraints on named variables. Not general nonlinear optimization."""
    if any(not d for d in domains.values()): return []
    if prod(map(len,domains.values()))>100_000: raise ValueError("constraint enumeration limit")
    tables=[(tuple(keys),set(map(tuple,rows))) for keys,rows in allowed]
    if any(set(keys)-domains.keys() or any(len(row)!=len(keys) for row in rows) for keys,rows in tables):
        raise ValueError("malformed constraint")
    out=[]
    for values in product(*domains.values()):
        x=dict(zip(domains,values))
        if all(tuple(x[k] for k in keys) in rows for keys,rows in tables): out.append(x)
    return out

def explaining_candidates(observations, candidates):
    """Return candidates whose supplied predictions cover observations; no 'best' assumption."""
    obs=set(observations)
    return sorted(name for name,predicted in candidates.items() if obs <= set(predicted))

def nearest_cases(target, cases):
    """Hamming distance for completely observed categorical records on the same keys."""
    if not target: raise ValueError("expected explicit features")
    if any(row.keys()!=target.keys() for row in cases.values()): raise ValueError("feature schema mismatch")
    return sorted((sum(row[k]!=v for k,v in target.items()),name) for name,row in cases.items())
