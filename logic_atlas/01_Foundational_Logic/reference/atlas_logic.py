"""Reference semantics. No external dependencies or evaluation of Python input."""
from dataclasses import dataclass
from itertools import product

OPS = {"atom": 1, "not": 1, "and": 2, "or": 2, "implies": 2, "iff": 2}
MAX_ATOMS = 16
MAX_FDE_ATOMS = 8


def name(value):
    if not isinstance(value, str) or not value:
        raise ValueError("expected a nonempty symbol")
    return value


def form(formula, arities):
    if not isinstance(formula, (list, tuple)) or not formula:
        raise ValueError("formula must be a nonempty array")
    op, *args = formula
    if not isinstance(op, str) or op not in arities or len(args) != arities[op]:
        raise ValueError(f"unknown operator or wrong arity: {op!r}")
    return op, args


def atoms(formula, *, fde=False, modal=False):
    ops = dict(OPS)
    if fde:
        del ops["implies"], ops["iff"]
    if modal:
        ops.update(box=1, diamond=1)
    op, args = form(formula, ops)
    if op == "atom":
        return {name(args[0])}
    return set().union(*(atoms(arg, fde=fde, modal=modal) for arg in args))


def _bool_connective(op, values):
    if op == "not":
        return not values[0]
    a, b = values
    return {
        "and": a and b,
        "or": a or b,
        "implies": not a or b,
        "iff": a == b,
    }[op]


def _classical(formula, valuation):
    op, *args = formula
    if op == "atom":
        return valuation[args[0]]
    return _bool_connective(op, [_classical(a, valuation) for a in args])


def classical_truth(formula, valuation):
    required = atoms(formula)
    if any(a not in valuation or type(valuation[a]) is not bool for a in required):
        raise ValueError("valuation must explicitly assign a Boolean to every referenced atom")
    return _classical(formula, valuation)


def classical_entails(premises, conclusion):
    """Exhaustive propositional search; separate vacuity from informative entailment."""
    premises = tuple(premises)
    variables = sorted(set().union(*(atoms(f) for f in (*premises, conclusion))))
    if len(variables) > MAX_ATOMS:
        raise ValueError(f"reference checker allows at most {MAX_ATOMS} atoms")
    count = 0
    for bits in product((False, True), repeat=len(variables)):
        valuation = dict(zip(variables, bits))
        if all(_classical(p, valuation) for p in premises):
            count += 1
            if not _classical(conclusion, valuation):
                return {"status": "countermodel", "entails": False,
                        "premises_satisfiable": True, "countermodel": valuation}
    return {"status": "entails" if count else "vacuous_entailment",
            "entails": True, "premises_satisfiable": bool(count), "countermodel": None}


@dataclass(frozen=True)
class FiniteModel:
    """Nonempty finite domain, explicit relation extensions, constants may co-denote."""
    domain: tuple
    relations: dict  # symbol -> (arity, finite set of tuples)
    constants: dict

    @classmethod
    def from_json(cls, value):
        return cls(tuple(value["domain"]),
                   {k: (v["arity"], tuple(tuple(row) for row in v["tuples"]))
                    for k, v in value["relations"].items()},
                   dict(value.get("constants", {})))

    def validate(self):
        for d in self.domain:
            name(d)
        universe = set(self.domain)
        if not universe or len(universe) != len(self.domain):
            raise ValueError("domain must contain distinct names and be nonempty")
        for c, v in self.constants.items():
            name(c)
            if v not in universe:
                raise ValueError(f"constant {c!r} is outside the domain")
        for predicate, (arity, extension) in self.relations.items():
            name(predicate)
            if type(arity) is not int or arity < 0:
                raise ValueError("relation arity must be a nonnegative integer")
            if any(len(row) != arity or not set(row) <= universe for row in extension):
                raise ValueError(f"invalid extension for {predicate!r}")


_FOL_OPS = {k: v for k, v in OPS.items() if k != "atom"}
_FOL_OPS.update(eq=2, rel=2, forall=2, exists=2)


def _term(term, model, variables):
    k, (symbol,) = form(term, {"var": 1, "const": 1})
    name(symbol)
    lookup = variables if k == "var" else model.constants
    if symbol not in lookup:
        raise ValueError(f"unbound variable or undeclared constant: {symbol!r}")
    return lookup[symbol]


def _validate_fol(f, model, bound):
    op, args = form(f, _FOL_OPS)
    if op in {"forall", "exists"}:
        variable, body = args
        _validate_fol(body, model, bound | {name(variable)})
    elif op == "eq":
        for term in args:
            _term(term, model, dict.fromkeys(bound))
    elif op == "rel":
        symbol, terms = args
        if name(symbol) not in model.relations:
            raise ValueError(f"undeclared relation: {symbol!r}")
        if not isinstance(terms, (list, tuple)) or len(terms) != model.relations[symbol][0]:
            raise ValueError(f"wrong term arity for {symbol!r}")
        for term in terms:
            _term(term, model, dict.fromkeys(bound))
    else:
        for child in args:
            _validate_fol(child, model, bound)


def _fol(f, model, environment):
    op, *args = f
    if op in {"forall", "exists"}:
        v, body = args
        truths = (_fol(body, model, environment | {v: element}) for element in model.domain)
        return all(truths) if op == "forall" else any(truths)
    if op == "eq":
        return _term(args[0], model, environment) == _term(args[1], model, environment)
    if op == "rel":
        symbol, terms = args
        return tuple(_term(t, model, environment) for t in terms) in model.relations[symbol][1]
    return _bool_connective(op, [_fol(a, model, environment) for a in args])


def finite_truth(sentence, model):
    """Truth of a closed first-order sentence in this supplied model, not validity."""
    model.validate()
    _validate_fol(sentence, model, set())
    return _fol(sentence, model, {})


def _fde(f, valuation):
    op, *args = f
    if op == "atom":
        return valuation[args[0]]
    a, b = _fde(args[0], valuation)
    if op == "not":
        return b, a
    c, d = _fde(args[1], valuation)
    return (a and c, b or d) if op == "and" else (a or c, b and d)


_STATUS = {(True, False): "true_only", (False, True): "false_only",
           (True, True): "both", (False, False): "neither"}
_VALUES = tuple(_STATUS)


def fde_truth(formula, valuation):
    """FDE negation/conjunction/disjunction, no classical conditional."""
    for a in atoms(formula, fde=True):
        v = valuation.get(a)
        if not (isinstance(v, tuple) and len(v) == 2 and all(type(x) is bool for x in v)):
            raise ValueError("provide both Boolean bits for each referenced atom")
    return _STATUS[_fde(formula, valuation)]


def fde_entails(premises, conclusion):
    """Truth-bit-preserving FDE consequence, exhaustive on the used atoms."""
    premises = tuple(premises)
    variables = sorted(set().union(*(atoms(f, fde=True) for f in (*premises, conclusion))))
    if len(variables) > MAX_FDE_ATOMS:
        raise ValueError(f"reference checker allows at most {MAX_FDE_ATOMS} atoms")
    for values in product(_VALUES, repeat=len(variables)):
        valuation = dict(zip(variables, values))
        if all(_fde(f, valuation)[0] for f in premises) and not _fde(conclusion, valuation)[0]:
            return {"entails": False, "countermodel": {a: _STATUS[v] for a, v in valuation.items()}}
    return {"entails": True, "countermodel": None}


def modal_truth(formula, world, successors, valuations):
    """Evaluate normal modal language on a supplied finite frame, possibly with dead ends."""
    required = atoms(formula, modal=True)
    worlds = set(valuations)
    if not worlds or world not in worlds or set(successors) != worlds:
        raise ValueError("give a start world and explicit successors for every world")
    if any(set(edges) - worlds for edges in successors.values()):
        raise ValueError("successors must be declared worlds")
    for w in worlds:
        if any(a not in valuations[w] or type(valuations[w][a]) is not bool for a in required):
            raise ValueError("assign every referenced atom at every world")

    def at(f, w):
        op, *args = f
        if op == "atom":
            return valuations[w][args[0]]
        if op in {"box", "diamond"}:
            results = (at(args[0], target) for target in successors[w])
            return all(results) if op == "box" else any(results)
        return _bool_connective(op, [at(a, w) for a in args])

    return at(formula, world)


def intuitionistic_truth(formula, world, order, forcing):
    """Propositional Kripke forcing on a finite preorder with monotone atoms.

    order maps each world to every world at or above it (not only immediate edges);
    forcing maps worlds to collections of positively forced atomic names.
    """
    atoms(formula)  # validate syntax
    worlds = set(forcing)
    if world not in worlds or set(order) != worlds:
        raise ValueError("give a start world and an explicit preorder")
    above = {w: set(order[w]) for w in worlds}
    forced = {w: set(forcing[w]) for w in worlds}
    if any(w not in above[w] or not above[w] <= worlds for w in worlds):
        raise ValueError("order must be reflexive and only reference declared worlds")
    if any(not above[v] <= above[w] for w in worlds for v in above[w]):
        raise ValueError("order must be transitive")
    if any(not forced[w] <= forced[v] for w in worlds for v in above[w]):
        raise ValueError("atomic forcing must be persistent")
    # Undeclared formula atoms are unforced everywhere; unlike Boolean valuations,
    # forcing represents an exhaustive list of atoms that have been established.

    def at(f, w):
        op, *args = f
        if op == "atom":
            return args[0] in forced[w]
        if op == "not":
            return not any(at(args[0], v) for v in above[w])
        if op == "implies":
            return all(not at(args[0], v) or at(args[1], v) for v in above[w])
        if op == "iff":
            return all(at(args[0], v) == at(args[1], v) for v in above[w])
        return _bool_connective(op, [at(a, w) for a in args])

    return at(formula, world)


def temporal_truth(formula, index, trace):
    """Finite-word LTL: strong next X, globally G, finally F, strong until U."""
    ops = dict(OPS, X=1, G=1, F=1, U=2)

    def required(f):
        op, args = form(f, ops)
        if op == "atom":
            return {name(args[0])}
        return set().union(*(required(a) for a in args))

    symbols = required(formula)
    if type(index) is not int or not 0 <= index < len(trace):
        raise ValueError("index must identify one point in the nonempty trace")
    if any(a not in point or type(point[a]) is not bool for point in trace for a in symbols):
        raise ValueError("assign all referenced atoms at every point")

    def evaluate(f):
        op, *args = f
        if op == "atom":
            return [point[args[0]] for point in trace]
        operands = [evaluate(a) for a in args]
        head = operands[0]
        if op == "X":
            return head[1:] + [False]
        if op in {"F", "G", "U"}:
            result = [False] * len(head)
            following = op == "G"
            for j in range(len(head) - 1, -1, -1):
                if op == "U":
                    following = operands[1][j] or (head[j] and following)
                elif op == "F":
                    following = head[j] or following
                else:
                    following = head[j] and following
                result[j] = following
            return result
        return [_bool_connective(op, values) for values in zip(*operands)]

    return evaluate(formula)[index]
