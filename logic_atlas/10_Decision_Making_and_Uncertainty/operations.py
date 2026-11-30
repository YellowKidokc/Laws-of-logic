"""Decision criteria depend on supplied utilities, probabilities and objectives."""
from math import isfinite,isclose
from random import Random

def _table(rows):
    lengths={len(v) for v in rows.values()}
    if len(lengths)!=1 or not min(lengths) or any(not isfinite(x) for r in rows.values() for x in r):
        raise ValueError("payoff vectors must have shared nonempty finite outcomes")
    return min(lengths)

def _probs(p,n):
    if len(p)!=n or any(not isfinite(v) or not 0<=v<=1 for v in p) or not isclose(sum(p),1,abs_tol=1e-12):
        raise ValueError("invalid scenario probabilities")

def expected_utilities(payoffs, probability):
    _probs(probability,_table(payoffs))
    return {a:sum(p*u for p,u in zip(probability,v)) for a,v in payoffs.items()}

def pareto_front(payoffs):
    """All criteria maximize; transform costs before calling."""
    _table(payoffs)
    return sorted(k for k,v in payoffs.items()
                  if not any(all(a>=b for a,b in zip(w,v)) and any(a>b for a,b in zip(w,v))
                             for w in payoffs.values()))

def minimax_losses(losses):
    _table(losses)
    worst={a:max(v) for a,v in losses.items()}
    return {'worst_losses':worst,'minimizers':sorted(a for a,v in worst.items() if v==min(worst.values()))}

def evpi(payoffs, probability):
    """Expected value of perfect information in the same utility units, before cost."""
    eu=expected_utilities(payoffs,probability)
    return sum(p*max(row[i] for row in payoffs.values()) for i,p in enumerate(probability))-max(eu.values())

def discrete_monte_carlo(values, probability, *, trials, seed):
    _probs(probability,len(values))
    if type(trials) is not int or not 1<=trials<=100_000 or not all(isfinite(v) for v in values):
        raise ValueError("invalid trials or values")
    return {'seed':seed,'trials':trials,'mean':sum(Random(seed).choices(values,weights=probability,k=trials))/trials}
