import itertools
import unittest
from atlas_sections import section

class Operations(unittest.TestCase):
    def test_fuzzy(self):
        self.assertEqual(section(1).fuzzy_zadeh(.25,.8),dict(conjunction=.25,disjunction=.8,negation_a=.75))
        with self.assertRaises(ValueError): section(1).fuzzy_zadeh(float("nan"),.8)

    def test_defeasible_stable_models(self):
        s=section(1)
        rules=[('flies', ['bird'], ['exception']), ('bird', [], [])]
        self.assertEqual(s.stable_models(rules), [('bird','flies')])
        self.assertEqual(s.stable_models(rules+[('exception', [], [])]), [('bird','exception')])
        self.assertEqual(s.stable_models([('odd', [], ['odd'])]), [])
        self.assertEqual(s.stable_models([]), [()])

    def test_modal_frame_conditions(self):
        self.assertTrue(section(1).check_frame(['0','1'],[('0','1'),('1','1')],'serial')['meets_requested_conditions'])
        self.assertFalse(section(1).check_frame(['0','1'],[('0','1'),('1','1')],'reflexive')['meets_requested_conditions'])

    def test_bayes(self):
        s=section(2)
        self.assertAlmostEqual(s.conditional_probability([.1,.9],[.9,.1])['posterior'][0],.5)
        self.assertEqual(s.conditional_probability([.1,.9],[0,0])['status'],'evidence_probability_zero')

    def test_ranked_revision(self):
        s=section(2); ranks={'old':0,'near':1,'far':2}
        self.assertEqual(s.revise_ranked_models(ranks,{'near','far'})['revised_models'],['near'])
        self.assertEqual(s.revise_ranked_models(ranks,set())['status'],'inconsistent_input')

    def test_constraint_enumeration(self):
        self.assertEqual(section(3).finite_constraints({'a':[0,1],'b':[0,1]},[(('a','b'),[(1,0)])]),[{'a':1,'b':0}])

    def test_covers_not_best(self):
        self.assertEqual(section(3).explaining_candidates(['seen'],{'B':['seen','unseen'],'A':['seen'],'C':[]}),['A','B'])

    def test_nearest_cases(self):
        self.assertEqual(section(3).nearest_cases({'x':1},{'D':{'x':0},'E':{'x':1}}),[(0,'E'),(1,'D')])

    def test_prediction_scope(self):
        self.assertEqual(section(4).test_prediction(10,11,.5)['scope'],'entire_tested_specification')
        self.assertFalse(section(4).test_prediction(10,11,.5)['within_stated_tolerance'])

    def test_mean_difference(self):
        self.assertEqual(section(4).difference_in_group_means([2,4],[1,1]),2)

    def test_fixed_meta(self):
        r=section(4).fixed_effect_meta([(1,1),(3,1)])
        self.assertEqual(r['estimate'],2)
        self.assertAlmostEqual(r['se'],.7071067812)

    def test_scenario_robustness(self):
        self.assertEqual(section(4).robustness_envelope({'base':4,'reversed':-1},0)['below_threshold'],['reversed'])

    def test_shortest_counterexample(self):
        s=section(5)
        graph={'a':['b','d'],'b':['c'],'d':['z'],'c':['z'],'z':[],'w':[]}
        self.assertEqual(s.reachability('a',graph,{'z'})['path'],['a','d','z'])
        self.assertEqual(s.reachability('a',graph,{'w'})['status'],'safe_in_given_graph')

    def test_entropy_and_sets(self):
        s=section(5)
        self.assertEqual(s.entropy([.5,.5]),1)
        self.assertEqual(s.entropy([1,0]),0)
        self.assertEqual(len(s.powerset(['a','a','b'])),4)

    def test_hoare_partial_not_termination(self):
        s=section(5)
        self.assertEqual(s.finite_hoare({'a'},{'a':[]},{'b'})['no_modeled_termination'],['a'])
        self.assertEqual(s.finite_hoare({'a'},{'a':['c']},{'b'})['status'],'counterexample')

    def test_intervention_breaks_incoming_equation_not_ancestors(self):
        s=section(6)
        p={'x':[],'y':['x']}; f={'x':lambda p,u: u['u'],'y':lambda p,u:2*p['x']}
        self.assertEqual(s.evaluate_scm(p,f,{'u':2}),{'x':2,'y':4})
        self.assertEqual(s.evaluate_scm(p,f,{'u':2},{'y':8}),{'x':2,'y':8})
        self.assertEqual(s.evaluate_scm(p,f,{'u':2},{'x':0}),{'x':0,'y':0})

    def test_cycle_rejected(self):
        with self.assertRaises(ValueError): section(6).topological_order({'x':['y'],'y':['x']})

    def test_paired_and_tree(self):
        s=section(6)
        self.assertEqual(s.paired_potential_outcomes([2,5],[1,2]),2)
        self.assertTrue(s.fault_tree(['and','a',['or','b','c']],{'a':True,'b':False,'c':True}))
        with self.assertRaises(ValueError): s.fault_tree(['or','a','unknown'],{'a':True})

    def test_argument_extensions(self):
        s=section(7)
        self.assertEqual(s.extensions('AB',[('A','B'),('B','A')])['preferred'],[('A',),('B',)])
        self.assertFalse(s.extensions('ABC',[('A','B'),('B','C'),('C','A')])['has_stable_extension'])

    def test_toulmin_slots_not_verdict(self):
        self.assertEqual(section(7).toulmin_slots(dict(claim='x',grounds='y'))['missing_required'],['warrant'])

    def test_tms_alt_reasons_and_cycles(self):
        s=section(8)
        rules=[('C',['A']),('C',['B']),('D',['E']),('E',['D'])]
        self.assertEqual(s.supported_closure('AB',rules,'A')['supported'],['B','C'])
        self.assertEqual(s.supported_closure('AB',rules,'AB')['supported'],[])

    def test_taxonomy_cycle(self):
        s=section(8)
        self.assertEqual(s.taxonomy_ancestors([('a','b'),('b','c')],'a'),['b','c'])
        with self.assertRaises(ValueError): s.taxonomy_ancestors([('a','b'),('b','a')],'a')

    def test_bm25_order(self):
        self.assertEqual([k for k,_ in section(8).bm25({'a':'match match'.split(),'b':['unrelated']},['match'])],['a','b'])

    def test_dynamics(self):
        self.assertEqual(section(9).scalar_dynamics(0,.5,1,3)['trace'],[0,1,1.5,1.75])

    def test_nash(self):
        self.assertEqual(section(9).pure_nash([[(3,3),(0,5)],[(5,0),(1,1)]]),[(1,1)])

    def test_components(self):
        self.assertEqual(section(9).weak_components('ABCD',[('A','B'),('C','B')]),[['A','B','C'],['D']])

    def test_decision_criteria(self):
        s=section(10); x={'A':[5,1],'B':[3,3],'C':[0,0]}
        self.assertEqual(s.expected_utilities(x,[.25,.75]),{'A':2,'B':3,'C':0})
        self.assertEqual(s.pareto_front(x),['A','B'])
        self.assertEqual(s.minimax_losses({'A':[1,5],'B':[3,3]})['minimizers'],['B'])
        self.assertAlmostEqual(s.evpi(x,[.25,.75]),.5)

    def test_monte_carlo_seed(self):
        s=section(10)
        self.assertEqual(s.discrete_monte_carlo([1,1],[.1,.9],seed=1,trials=10)['mean'],1)
        self.assertEqual(s.discrete_monte_carlo([1,2],[.1,.9],seed=42,trials=10),s.discrete_monte_carlo([1,2],[.1,.9],seed=42,trials=10))

    def test_diagnostic_no_default_truth(self):
        s=section(11)
        self.assertAlmostEqual(s.brier_score([.2,.8],[False,True]),.04)
        self.assertEqual(s.robust_z([1,1,1,4])['status'],'zero_mad')
        self.assertEqual(s.independent_uncertainty([1,1],[3,4]),5)
        self.assertAlmostEqual(s.signal_detection(5,5,5,5)['d_prime'],0)

    def test_hash_change(self):
        from hashlib import sha256
        s=section(11); digest=sha256(b'a').hexdigest()
        self.assertTrue(s.checksum_matches(b'a',digest))
        self.assertFalse(s.checksum_matches(b'b',digest))

if __name__=='__main__': unittest.main()
