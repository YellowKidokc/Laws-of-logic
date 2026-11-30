from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import subprocess
import sys
import unittest
from atlas_logic import (FiniteModel, classical_entails, classical_truth, fde_entails,
                         fde_truth, finite_truth, intuitionistic_truth, modal_truth,
                         temporal_truth)
from atlas_methods import belief_bounds, combine_dempster, fca_closure, grounded, mass_assignment

P, Q = ("atom", "P"), ("atom", "Q")
N = lambda p: ("not", p)
X = ("var", "x")


class Classical(unittest.TestCase):
    def test_two_laws(self):
        for law in (("or", P, N(P)), N(("and", P, N(P)))):
            self.assertEqual(classical_entails([], law)["status"], "entails")

    def test_modus_ponens(self):
        self.assertTrue(classical_entails([("implies", P, Q), P], Q)["entails"])

    def test_affirming_consequent(self):
        counter = classical_entails([("implies", P, Q), Q], P)
        self.assertEqual(counter["countermodel"], {"P": False, "Q": True})

    def test_vacuity_visible(self):
        r = classical_entails([P, N(P)], Q)
        self.assertEqual(r["status"], "vacuous_entailment")
        self.assertFalse(r["premises_satisfiable"])

    def test_no_unassigned_defaults(self):
        with self.assertRaises(ValueError):
            classical_truth(("or", P, Q), {"P": True})

    def test_bad_formula_not_ignored(self):
        with self.assertRaises(ValueError):
            classical_entails([P, N(P)], ("explains", P))

    def test_atom_limit(self):
        with self.assertRaisesRegex(ValueError, "at most"):
            classical_entails([("atom", str(i)) for i in range(17)], P)


class Predicate(unittest.TestCase):
    m = FiniteModel(("a", "b"), {"F": (1, {("a",)})}, {"c": "a", "d": "a", "e": "b"})

    def test_reflexivity(self):
        self.assertTrue(finite_truth(("forall", "x", ("eq", X, X)), self.m))

    def test_constants_may_corefer(self):
        self.assertTrue(finite_truth(("eq", ("const", "c"), ("const", "d")), self.m))
        self.assertFalse(finite_truth(("eq", ("const", "c"), ("const", "e")), self.m))

    def test_quantifiers(self):
        relation = ("rel", "F", [X])
        self.assertTrue(finite_truth(("exists", "x", relation), self.m))
        self.assertFalse(finite_truth(("forall", "x", relation), self.m))

    def test_open_formula_rejected(self):
        with self.assertRaisesRegex(ValueError, "unbound"):
            finite_truth(("eq", X, X), self.m)

    def test_empty_domain_rejected(self):
        with self.assertRaisesRegex(ValueError, "nonempty"):
            finite_truth(("forall", "x", ("eq", X, X)), FiniteModel((), {}, {}))

    def test_bad_relation_arity_rejected(self):
        with self.assertRaisesRegex(ValueError, "arity"):
            finite_truth(("rel", "F", []), self.m)


class Alternatives(unittest.TestCase):
    def test_contradiction_does_not_explode_fde(self):
        r = fde_entails([P, N(P)], Q)
        self.assertFalse(r["entails"])
        self.assertEqual(r["countermodel"]["P"], "both")

    def test_fde_neither_is_not_false_only(self):
        self.assertEqual(fde_truth(P, {"P": (False, False)}), "neither")
        self.assertEqual(fde_truth(N(P), {"P": (False, False)}), "neither")

    def test_fde_invalid_classical_conditional(self):
        with self.assertRaises(ValueError):
            fde_entails([], ("implies", P, Q))

    def test_box_diamond_dead_end(self):
        frames, values = {"w": []}, {"w": {"P": False}}
        self.assertTrue(modal_truth(("box", P), "w", frames, values))
        self.assertFalse(modal_truth(("diamond", P), "w", frames, values))
        self.assertFalse(modal_truth(P, "w", frames, values))

    def test_intuitionistic_lem_not_forced_at_root(self):
        order, force = {"w": ["w", "v"], "v": ["v"]}, {"w": [], "v": ["P"]}
        self.assertFalse(intuitionistic_truth(("or", P, N(P)), "w", order, force))
        self.assertTrue(intuitionistic_truth(("or", P, N(P)), "v", order, force))
        self.assertTrue(intuitionistic_truth(("implies", P, P), "w", order, force))

    def test_intuitionistic_nonmonotone_model_rejected(self):
        with self.assertRaisesRegex(ValueError, "persistent"):
            intuitionistic_truth(P, "w", {"w":["w", "v"],"v":["v"]}, {"w":["P"],"v":[]})

    def test_temporal_terminal_rules(self):
        trace = [{"P": True, "Q": False}]
        self.assertFalse(temporal_truth(("X", P), 0, trace))
        self.assertFalse(temporal_truth(("U", P, Q), 0, trace))
        self.assertTrue(temporal_truth(("G", P), 0, trace))

    def test_temporal_until_right_now_even_without_left(self):
        self.assertTrue(temporal_truth(("U", P, Q), 0, [{"P": False, "Q": True}]))


class Methods(unittest.TestCase):
    def test_dung_defense_trace(self):
        self.assertEqual(grounded("abc", [("a", "b"), ("b", "c")]),
                         {"in":["a","c"],"out":["b"],"undecided":[],"rounds":[["a"],["c"]]})

    def test_dung_loop_or_mutual_attack(self):
        for args, attacks in [("a",[("a","a")]), ("ab",[("a","b"),("b","a")])]:
            self.assertEqual(grounded(args, attacks)["undecided"], list(args))

    def test_dung_unknown_nodes(self):
        with self.assertRaises(ValueError):
            grounded("a", [("a", "b")])

    def test_ds_exact_bounds(self):
        a = mass_assignment("pn", [("p", "1/4"), ("pn", "3/4")])
        self.assertEqual(belief_bounds(a, "p"), {"belief": Fraction(1,4), "plausibility": Fraction(1)})

    def test_ds_requires_distinctness_and_surfaces_conflict(self):
        a = mass_assignment("pn", [("p", "1/2"), ("pn", "1/2")])
        b = mass_assignment("pn", [("n", "1/2"), ("pn", "1/2")])
        with self.assertRaisesRegex(ValueError, "distinct"):
            combine_dempster(a, b)
        c, k = combine_dempster(a, b, distinct_sources_attested=True)
        self.assertEqual(k, Fraction(1,4))
        self.assertEqual(belief_bounds(c, "p"), {"belief": Fraction(1,3), "plausibility": Fraction(2,3)})

    def test_ds_total_conflict(self):
        with self.assertRaisesRegex(ValueError, "total conflict"):
            combine_dempster(mass_assignment("pn",[("p", 1)]),
                             mass_assignment("pn",[("n", 1)]), distinct_sources_attested=True)

    def test_ds_bad_mass(self):
        with self.assertRaises(ValueError):
            mass_assignment("pn", [("p", "1/4")])

    def test_fca_empty_extent_closes_to_all_attributes(self):
        self.assertEqual(fca_closure("ab", {"one": "a"}, "b"), ([], ["a", "b"]))

    def test_fca_closure_laws(self):
        context = {"a": "pq", "b": "q", "c": "qr"}
        all_attrs = "pqr"
        subsets = [set(s) for i in range(4) for s in combinations(all_attrs, i)]
        for a in subsets:
            ca = set(fca_closure(all_attrs, context, a)[1])
            self.assertTrue(a <= ca)
            self.assertEqual(ca, set(fca_closure(all_attrs, context, ca)[1]))
            for b in subsets:
                if a <= b:
                    self.assertTrue(ca <= set(fca_closure(all_attrs, context, b)[1]))


class EntryPoint(unittest.TestCase):
    def test_full_cli_demo(self):
        src = Path(__file__).with_name("run_logic.py")
        out = subprocess.check_output([sys.executable, str(src)], text=True)
        r = {item["id"]: item["result"] for item in json.loads(out)}
        self.assertEqual(len(r), 14)
        self.assertEqual(r["distinct-bodies-conflict-visible"]["conflict"], "3/10")
        self.assertFalse(r["no-assumed-PSR"]["true_in_model"])
        self.assertTrue(r["identity"]["true_in_model"])
        self.assertFalse(r["FDE-no-explosion"]["entails"])
        self.assertFalse(r["intuitionistic-LEM-countermodel"]["forced_at_world"])


if __name__ == "__main__":
    unittest.main()
