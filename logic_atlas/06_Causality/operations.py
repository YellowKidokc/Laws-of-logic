"""Deterministic acyclic SCM; graph and structural equations are assumptions."""
def topological_order(parents):
    if any(set(ps)-parents.keys() for ps in parents.values()): raise ValueError("unknown parent")
    out=[]; remaining=set(parents)
    while remaining:
        ready=sorted(n for n in remaining if not set(parents[n]) & remaining)
        if not ready: raise ValueError("directed cycle")
        out.extend(ready); remaining.difference_update(ready)
    return out

def evaluate_scm(parents, equations, exogenous, interventions=None):
    """Programmatic callables only; never constructs code from external input."""
    do=dict(interventions or {})
    if set(equations)!=parents.keys() or set(do)-parents.keys(): raise ValueError("unknown or missing equation")
    result={}
    for n in topological_order(parents):
        result[n] = do[n] if n in do else equations[n]({p:result[p] for p in parents[n]},dict(exogenous))
    return result

def paired_potential_outcomes(y1,y0):
    """Only for simulations/supplied pairs; both outcomes are generally unobserved in real units."""
    if not y1 or len(y1)!=len(y0): raise ValueError("known aligned pairs required")
    return sum(a-b for a,b in zip(y1,y0))/len(y1)

def fault_tree(node, events):
    """Deterministic AND/OR gate evaluation, not a claim of event independence."""
    if isinstance(node,str):
        if type(events.get(node)) is not bool: raise ValueError("unknown event state")
        return events[node]
    op,*children=node
    if op not in ('and','or') or not children: raise ValueError("bad gate")
    vals=[fault_tree(c,events) for c in children]
    return all(vals) if op=='and' else any(vals)
