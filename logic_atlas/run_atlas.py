#!/usr/bin/env python3
"""Run one explicitly allowlisted atlas operation. Use --list for names."""
from argparse import ArgumentParser
import json
from pathlib import Path
from atlas_sections import section, ROOT

# Positional arguments and named fields must follow the target function's docstring.
# Programmatic callables and bytes are deliberately not accepted through JSON.
OPS={
1:'fuzzy_zadeh stable_models check_frame classical_equivalent',
2:'conditional_probability revise_ranked_models',
3:'finite_constraints explaining_candidates nearest_cases',
4:'test_prediction difference_in_group_means fixed_effect_meta robustness_envelope',
5:'reachability entropy finite_hoare',
6:'topological_order paired_potential_outcomes fault_tree',
7:'extensions toulmin_slots',
8:'supported_closure taxonomy_ancestors bm25',
9:'scalar_dynamics pure_nash weak_components',
10:'expected_utilities pareto_front minimax_losses evpi discrete_monte_carlo',
11:'brier_score robust_z independent_uncertainty signal_detection',
}

def evaluate(request):
    number=request['section']; op=request['operation']
    if type(number) is not int or number not in OPS or op not in OPS[number].split():
        raise ValueError("unlisted JSON operation; see --list")
    return {'section':number,'operation':op,'result':getattr(section(number),op)(
        *request.get('args',[]),**request.get('kwargs',{}))}

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('request',nargs='?',type=Path)
    p.add_argument('--list',action='store_true')
    a=p.parse_args()
    try:
        if a.list: report={i:v.split() for i,v in OPS.items()}
        else:
            req=json.loads((a.request or ROOT/'run_examples.json').read_text(encoding='utf-8'))
            report=[evaluate(r) for r in req] if isinstance(req,list) else evaluate(req)
        print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))
    except (ValueError,KeyError,IndexError,TypeError,OSError,ArithmeticError,RecursionError) as exc:
        p.exit(2,f'Invalid request: {exc}\n')

if __name__=='__main__': main()
