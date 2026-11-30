"""Additional bounded semantics. Degrees are not probabilities."""
from itertools import combinations
from math import isfinite

def fuzzy_zadeh(a, b):
    """Fixed standard negation plus min/max, not every fuzzy logic."""
    if any(type(x) not in (int,float) or not isfinite(x) or not 0 <= x <= 1 for x in (a,b)):
        raise ValueError("expected membership degrees in [0,1]")
    return dict(conjunction=min(a,b), disjunction=max(a,b), negation_a=1-a)

def stable_models(rules):
    """Small normal ground programs: each (head, positive_body, negative_body)."""
    rules = [(h, frozenset(p), frozenset(n)) for h,p,n in rules]
    heads = sorted({h for h,_,_ in rules})
    if len(heads) > 14: raise ValueError("reference bound: 14 head atoms")
    result = []
    for k in range(len(heads)+1):
        for choice in combinations(heads,k):
            m, closure = set(choice), set()
            while True:
                nxt = closure | {h for h,p,n in rules if not n & m and p <= closure}
                if nxt == closure: break
                closure = nxt
            if closure == m: result.append(choice)
    return result

def check_frame(worlds, edges, *required):
    """Structural assumptions for a stipulated accessibility relation."""
    w, r = set(worlds), set(map(tuple,edges))
    if not w or any(a not in w or b not in w for a,b in r):
        raise ValueError("need a nonempty frame and valid edge endpoints")
    checks = {
        'serial': all(any((a,b) in r for b in w) for a in w),
        'reflexive': all((a,a) in r for a in w),
        'symmetric': all((b,a) in r for a,b in r),
        'transitive': all((a,d) in r for a,b in r for c,d in r if b==c),
    }
    return {'meets_requested_conditions': all(checks[k] for k in required), **checks}

def classical_equivalent(left, right, assumptions=()):
    """Equivalence in explicit consistent Boolean context. Never merge under vacuity."""
    from atlas_sections import ROOT
    from importlib.util import spec_from_file_location,module_from_spec
    import sys
    module_name="_atlas_foundation_reference"
    if module_name not in sys.modules:
        spec=spec_from_file_location(module_name,ROOT/"01_Foundational_Logic"/"reference"/"atlas_logic.py")
        module=module_from_spec(spec)
        sys.modules[module_name]=module
        spec.loader.exec_module(module)
    checker=sys.modules[module_name].classical_entails
    r=checker(assumptions,("iff",left,right))
    status={"entails":"equivalent_in_context","countermodel":"different_in_context",
            "vacuous_entailment":"inconsistent_context_no_merge"}[r["status"]]
    return {'status':status,'countermodel':r['countermodel'],'premises_satisfiable':r['premises_satisfiable']}
