"""Structured argument records and exhaustive finite attack-graph semantics."""
from itertools import combinations
def extensions(arguments, attacks):
    a = sorted(set(arguments)); r=set(map(tuple,attacks))
    if len(a)>14 or any(x not in a or y not in a for x,y in r): raise ValueError("out of bounds or unknown endpoint")
    admitted=[]; stable=[]
    for size in range(len(a)+1):
        for choice in combinations(a,size):
            x=set(choice)
            if any(u in x and v in x for u,v in r): continue
            targets={v for u,v in r if u in x}; attackers={u for u,v in r if v in x}
            if attackers<=targets: admitted.append(x)
            if set(a)-x <= targets: stable.append(choice)
    preferred=[tuple(sorted(x)) for x in admitted if not any(x<y for y in admitted)]
    return {'preferred':preferred,'stable':stable,'has_stable_extension':bool(stable)}

def toulmin_slots(record):
    """Presence of annotations only; not truth, sufficiency, or logical validity."""
    required=('claim','grounds','warrant')
    optional=('backing','qualifier','rebuttal')
    absent=[k for k in required if not record.get(k)]
    return {'complete_minimum_schema':not absent,'missing_required':absent,
            'annotated_optional':[k for k in optional if record.get(k)]}
