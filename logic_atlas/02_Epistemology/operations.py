"""Credence and finite belief-set operations; neither establishes objective truth."""
from math import isclose,isfinite
def conditional_probability(prior, likelihood):
    """Discrete Bayes; zero evidence probability is undefined."""
    prior, likelihood = tuple(prior),tuple(likelihood)
    if not prior or len(prior)!=len(likelihood) or not isclose(sum(prior),1,abs_tol=1e-12) or not all(isfinite(v) and 0<=v<=1 for v in prior+likelihood):
        raise ValueError("invalid probability vectors")
    joint = [p*l for p,l in zip(prior,likelihood)]
    z = sum(joint)
    if z==0: return {'status':'evidence_probability_zero','posterior':None}
    return {'status':'conditional_on_inputs','posterior':[j/z for j in joint]}

def revise_ranked_models(ranks, new_fact_models):
    """One finite total-preorder revision. Current beliefs = formulas true in the rank minima."""
    m=set(new_fact_models)
    if not ranks or set(m)-ranks.keys() or any(type(r) is not int or r<0 for r in ranks.values()):
        raise ValueError("expected a nonempty ranked model universe and known model IDs")
    prior=set(k for k,v in ranks.items() if v==min(ranks.values()))
    if not m: return {'status':'inconsistent_input','prior_models':sorted(prior),'revised_models':[]}
    best=min(ranks[i] for i in m)
    return {'status':'revised_under_fixed_preorder','prior_models':sorted(prior),
            'revised_models':sorted(i for i in m if ranks[i]==best)}
