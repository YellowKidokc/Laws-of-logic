"""Small formal oracles: finite state, finite computation, probabilities."""
from collections import deque
from math import isclose,isfinite,log2
def reachability(initial, edges, forbidden):
    """A finite explicit transition graph; returns a shortest safety counterexample."""
    if initial not in edges or not set(forbidden)<=edges.keys() or any(b not in edges for nxt in edges.values() for b in nxt):
        raise ValueError("undeclared state")
    q=deque([(initial,)]); seen={initial}; bad=set(forbidden)
    while q:
        path=q.popleft()
        if path[-1] in bad: return {'status':'counterexample','path':list(path)}
        for nxt in edges[path[-1]]:
            if nxt not in seen: seen.add(nxt); q.append((*path,nxt))
    return {'status':'safe_in_given_graph','reachable':sorted(seen)}

def entropy(probabilities):
    p=tuple(probabilities)
    if not p or not all(isfinite(x) and 0<=x<=1 for x in p) or not isclose(sum(p),1,abs_tol=1e-12):
        raise ValueError("expected a normalized probability vector")
    return -sum(x*log2(x) for x in p if x)

def powerset(values):
    from itertools import combinations
    x=tuple(dict.fromkeys(values))
    if len(x)>16: raise ValueError("powerset enumeration limit")
    return [frozenset(s) for k in range(len(x)+1) for s in combinations(x,k)]

def finite_hoare(pre_states, transition, good_post):
    """Given transition graph of terminating outcomes; missing/empty outcome means no modeled termination."""
    required, good=set(pre_states), set(good_post)
    if not required<=transition.keys(): raise ValueError("unmodeled prestate")
    bad=[(src,dst) for src in sorted(required) for dst in transition[src] if dst not in good]
    return {'status':'counterexample' if bad else 'partial_correctness_in_model',
            'bad_pairs':bad,'no_modeled_termination':sorted(s for s in required if not transition[s]),
            'empty_precondition':not required}
