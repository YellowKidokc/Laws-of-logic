"""Diagnostics, never automatic verdicts of error, intent, or misconduct."""
from math import isfinite,sqrt
from statistics import NormalDist, median
from hashlib import sha256

def brier_score(probability, observed):
    """Binary event forecasts; jointly evaluates calibration and resolution."""
    if not probability or len(probability)!=len(observed) or any(type(y) is not bool for y in observed) or any(not isfinite(p) or not 0<=p<=1 for p in probability):
        raise ValueError("explicit binary outcomes and corresponding probabilities required")
    return sum((p-y)**2 for p,y in zip(probability,observed))/len(observed)

def robust_z(values):
    if not values or not all(isfinite(x) for x in values): raise ValueError("expected finite observations")
    m=median(values); mad=median(abs(x-m) for x in values)
    return {'status':'zero_mad' if not mad else 'diagnostic_only',
            'scores':None if not mad else [(x-m)*.6744897501960817/mad for x in values]}

def independent_uncertainty(sensitivity, standard_uncertainties):
    """First-order propagation for independent inputs (no covariance terms)."""
    if not sensitivity or len(sensitivity)!=len(standard_uncertainties) or not all(isfinite(x) for x in sensitivity) or any(not isfinite(u) or u<0 for u in standard_uncertainties):
        raise ValueError("expected matched finite sensitivities and nonnegative uncertainties")
    return sqrt(sum((s*u)**2 for s,u in zip(sensitivity,standard_uncertainties)))

def signal_detection(hits, misses, false_alarms, correct_rejects):
    """Equal-variance Gaussian d-prime; loglinear half-count correction on all cells."""
    if any(type(n) is not int or n<0 for n in (hits,misses,false_alarms,correct_rejects)) or not (hits+misses and false_alarms+correct_rejects):
        raise ValueError("need both signal-present and signal-absent trials")
    hr=(hits+.5)/(hits+misses+1);fr=(false_alarms+.5)/(false_alarms+correct_rejects+1)
    z=NormalDist().inv_cdf
    return {'hit_rate_corrected':hr,'false_alarm_rate_corrected':fr,'d_prime':z(hr)-z(fr)}

def checksum_matches(data, expected_sha256):
    return sha256(data).hexdigest()==expected_sha256
