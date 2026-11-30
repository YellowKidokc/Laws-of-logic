"""Narrow numerical/method checks; experimental design and provenance are external."""
from math import isfinite, sqrt
from statistics import mean

def test_prediction(prediction, observed, abs_tolerance, *, auxiliaries_checked=False):
    if not all(isfinite(v) for v in (prediction,observed,abs_tolerance)) or abs_tolerance<0:
        raise ValueError("finite inputs and nonnegative tolerance required")
    distance=abs(observed-prediction)
    return {'within_stated_tolerance':distance<=abs_tolerance,'absolute_error':distance,
            'scope':'entire_tested_specification', 'auxiliaries_checked_attested':bool(auxiliaries_checked)}

def difference_in_group_means(treatment, control):
    """Point estimator; randomization, missingness, compliance and inference are not certified."""
    if not treatment or not control or not all(isfinite(v) for v in (*treatment,*control)):
        raise ValueError("two nonempty groups of finite outcomes required")
    return mean(treatment)-mean(control)

def fixed_effect_meta(effects_and_se):
    """Inverse-variance pooling under independent estimates, common effect, supplied SEs."""
    rows=list(effects_and_se)
    if not rows or any(not isfinite(x) or not isfinite(s) or s<=0 for x,s in rows):
        raise ValueError("finite estimates and positive standard errors required")
    w=[1/s**2 for _,s in rows]; z=sum(w)
    return {'estimate':sum(a*x for a,(x,_) in zip(w,rows))/z, 'se':sqrt(1/z)}

def robustness_envelope(scenarios, threshold):
    """Enumerated, named scenarios only. This does not certify omitted assumptions."""
    if not scenarios or not isfinite(threshold) or not all(isfinite(x) for x in scenarios.values()):
        raise ValueError("expected finite scenario outputs")
    return {'min':min(scenarios.values()),'max':max(scenarios.values()),
            'below_threshold':sorted(k for k,v in scenarios.items() if v<threshold)}
