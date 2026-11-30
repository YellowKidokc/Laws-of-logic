"""Model-relative operations; not diagnoses of organizations."""
from math import isfinite
def scalar_dynamics(initial, multiplier, offset, steps):
    if type(steps) is not int or not 0<=steps<=10_000 or not all(isfinite(v) for v in (initial,multiplier,offset)):
        raise ValueError("finite scalar parameters and 0..10000 steps required")
    x=[initial]
    for _ in range(steps):
        next_value=multiplier*x[-1]+offset
        if not isfinite(next_value): raise ValueError("nonfinite state")
        x.append(next_value)
    return {'trace':x,'asymptotic_contraction':abs(multiplier)<1}

def pure_nash(payoffs):
    """Finite rectangular bimatrix (payoff_a,payoff_b); pure equilibria only."""
    if not payoffs or not payoffs[0] or any(len(r)!=len(payoffs[0]) for r in payoffs):
        raise ValueError("nonrectangular or empty game")
    if any(len(p)!=2 or any(not isfinite(v) for v in p) for row in payoffs for p in row):
        raise ValueError("invalid payoffs")
    return [(i,j) for i,row in enumerate(payoffs) for j,(a,b) in enumerate(row)
            if a==max(r[j][0] for r in payoffs) and b==max(p[1] for p in row)]

def weak_components(nodes, edges):
    """Weak components of explicit edges, ignoring direction."""
    g={n:set() for n in nodes}
    for a,b in edges:
        if a not in g or b not in g: raise ValueError("unknown node")
        g[a].add(b);g[b].add(a)
    remaining=set(g);out=[]
    while remaining:
        stack=[min(remaining)]; component=set()
        while stack:
            n=stack.pop()
            if n in remaining:
                remaining.remove(n);component.add(n);stack.extend(g[n]&remaining)
        out.append(sorted(component))
    return out
