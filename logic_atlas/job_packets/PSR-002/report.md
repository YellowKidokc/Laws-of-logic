# Does the assumed explanation principle imply an explanation for this contingent fact?

Classical propositional logic. Results depend on the supplied assumptions. A countermodel shows one way a claim can fail. Vacuous entailment flags inconsistent premises.

[Original input](input.json)

## 05.01 Axiomatic Method

4 of 4 expected outcomes matched. [Evidence](entries/05.01/results.json)

- Original claim — entails
- Negated claim — countermodel {"contingent": true, "explained": true}
- Remove axiom 1 — countermodel {"contingent": true, "explained": false}
- Restore original claim — entails

## 01.02 Noncontradiction

3 of 3 expected outcomes matched. [Evidence](entries/01.02/results.json)

- Noncontradiction — entails
- Remove outer negation — countermodel {"explained": false}
- Force conflicting facts — vacuous_entailment
