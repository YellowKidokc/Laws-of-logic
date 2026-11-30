"""Independent comparisons to known upstream APIs. Optional exact versions; no installs."""
import json,itertools,sys,unittest
from importlib.metadata import version
from atlas_sections import section,ROOT
sys.path.insert(0,str(ROOT/"01_Foundational_Logic"/"reference"))
from atlas_logic import classical_entails

PIN={'sympy':'1.14.0','scipy':'1.17.0','scikit-learn':'1.8.0'}

def main():
    actual={p:version(p) for p in PIN}
    if actual!=PIN: raise ValueError(f"for the exact replay expected {PIN}, got {actual}")
    from sympy import symbols,Not,And,Or,Implies
    from sympy.logic.inference import satisfiable
    p,q=symbols('P Q')
    P,Q=['atom','P'],['atom','Q']
    paired=[(P,p),(Q,q),(['not',P],Not(p)),
            (['and',P,Q],And(p,q)),(['or',P,Q],Or(p,q)),
            (['implies',P,Q],Implies(p,q))]
    checks=0
    for (a,sa),(b,sb),(c,sc) in itertools.product(paired,repeat=3):
        answer=classical_entails([a,b],c)
        if answer['entails'] != (satisfiable(And(sa,sb,Not(sc))) is False):
            raise AssertionError(f"entailment mismatch: {(a,b,c)}")
        if answer['premises_satisfiable'] != (satisfiable(And(sa,sb)) is not False):
            raise AssertionError(f"premise satisfiability mismatch: {(a,b)}")
        witness=answer['countermodel']
        if witness is not None:
            sub={p:witness.get('P',False),q:witness.get('Q',False)}
            if not(bool(sa.subs(sub)) and bool(sb.subs(sub)) and not bool(sc.subs(sub))):
                raise AssertionError(f"bad witness: {(a,b,c,witness)}")
        checks+=1
    from scipy.stats import entropy
    for dist in ([0,1],[.5,.5],[.1,.2,.7]):
        if abs(section(5).entropy(dist)-entropy(dist,base=2))>1e-12: raise AssertionError("entropy mismatch")
    from sklearn.metrics import brier_score_loss
    for probs,observed in [([.1,.9],[False,True]),([.9,.2],[False,True]),([0,1],[False,True])]:
        if abs(section(11).brier_score(probs,observed)-brier_score_loss(observed,probs))>1e-12:
            raise AssertionError("Brier mismatch")
    print(json.dumps({'versions':actual,'comparison_cases':{'classical':checks,'entropy':3,'binary_brier':3},
                      'scope':'differential fixtures, not proofs of correctness or all upstream library functions',
                      'status':'all_matched'},sort_keys=True,indent=2))
if __name__=='__main__': main()
