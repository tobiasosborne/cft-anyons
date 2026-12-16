"""Exact arithmetic for the two 81-dimensional Haagerup tops (HJ5).

The small input table comes from Arhancet I, Proposition 10.31 and the
public article-I-v14-supplements-v01 data. Pass the original release ZIP to
verify the table, including the change of basis and all 25 Griess products.
Only JSON data are read. No code from the release is executed.
"""
from argparse import ArgumentParser
import ast
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = "Haagerup-c8-article-I-v14-supplements-v01/calculs-sources/"
TABLES = {
    "cas-II/commutant_griess.json":
        "74fee05bd4aa6266e172ccd38dcf15b9c5ac0ea77c52a2587ac2d3d00faf9bfd",
    "generation-forte/griess_B_II.json":
        "91f372b78bd335d730f224cdb9c74ecd0663c4ba79117534f38e1574b2edebf8",
}
# First row of the Gram matrix in the raw basis beginning with omega_C.
PAIRINGS = (Q(9, 5), Q(3, 2), Q(-28, 25), Q(-8, 3), Q(3, 10))
# Diagonals on the two extremal momentum states, before orthogonalising.
RAW = ((Q(1, 5), Q(1, 6), Q(-2, 15), Q(-4, 9), Q(0)),
       (Q(1, 5), Q(1, 6), Q(-2, 15), Q(-4, 9), Q(1, 18)))
# Each pair represents the rational and sqrt(13) coefficients.
F2 = ((Q(80, 171), 0), (Q(-13, 114), Q(1, 114)), (Q(-25, 228), Q(-5, 228)),
      (Q(7, 152), Q(-1, 152)), (0, Q(4, 19)))
X = ((0, 0), (1, 0), (Q(5, 4), Q(15, 52)), (Q(-3, 8), Q(3, 104)), (-2, -2))
# Simple-root coordinates of H'' and edges of E6 + A2 in the supplement.
CARTAN = (4, 5, 7, 10, 7, 4, 2, 2)
EDGES = ((0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (6, 7))


def extremal(node):
    """Enumerate the minuscule orbit in Dynkin coordinates and maximise H''."""
    labels = tuple(int(i in (0, node)) for i in range(8))
    seen, todo = {labels}, [labels]
    while todo:
        d = todo.pop()
        for i, t in enumerate(d):
            if t:
                w = list(d)
                w[i] -= 2*t
                for a, b in EDGES:
                    if i == a or i == b:
                        w[b if i == a else a] += t
                w = tuple(w)
                if w not in seen:
                    todo.append(w)
                    seen.add(w)
    weights = {d: sum(a*b for a, b in zip(CARTAN, d)) for d in seen}
    peak = max(weights.values())
    return len(seen), peak, sorted(d for d in seen if weights[d] == peak)


def adapted(v):
    """Pass from g0 = omega_C to b0 = g0/2, bj perpendicular to g0."""
    return (v[0]/2,) + tuple(a - p*v[0]/PAIRINGS[0] for a, p in zip(v[1:], PAIRINGS[1:]))


def top_values(v):
    b = adapted(v)

    def evaluate(field):
        return tuple(sum(y*z for y, z in zip(b, column)) for column in zip(*field))

    h2 = tuple(2*x for x in evaluate(F2))
    h1 = (v[0]-h2[0], -h2[1])
    return {"x": evaluate(X), "h1": h1, "h2": h2}


def check_release(path):
    def read(name):
        data = archive.read(ROOT+name)
        if hashlib.sha256(data).hexdigest() != TABLES[name]:
            raise ValueError(f"Different supplementary data in {name}")
        return json.loads(data)

    with ZipFile(path) as archive:
        raw = read("cas-II/commutant_griess.json")["II"]
        target = read("generation-forte/griess_B_II.json")["prod"]
    if tuple(map(Q, raw["gram"][0])) != PAIRINGS:
        raise ValueError("Unexpected Gram row")
    # Change-of-basis matrix bj = sum_i rows[j][i] gi.
    rows = list(zip(*(adapted(tuple(Q(i == j) for j in range(5))) for i in range(5))))
    for i, a in enumerate(rows):
        for j, b in enumerate(rows):
            old = [Q(0)]*5
            for k, x in enumerate(a):
                for l, y in enumerate(b):
                    p = raw["struct"][f"{min(k,l)},{max(k,l)}"]
                    for s, z in enumerate(p):
                        old[s] += x*y*Q(z)
            new = [sum(x*Q(y) for x, y in zip(column, target[f"{i},{j}"]))
                   for column in zip(*rows)]
            if old != new:
                raise ValueError(f"Griess product mismatch at {(i, j)}")
    for node, expected in zip((6, 7), RAW):
        size, peak, line = extremal(node)
        if (size, peak, len(line)) != (81, 6, 1):
            raise ValueError("Wrong top orbit")
        d = line[0]
        values = []
        for basis in raw["basis"]:
            value = Q(0)
            for key, coefficient in basis.items():
                momentum, modes = ast.literal_eval(key)
                if any(momentum):
                    continue
                if tuple(m for m, i in modes) != (1, 1):
                    raise ValueError("Unexpected oscillator diagonal")
                value += Q(coefficient)*d[modes[0][1]]*d[modes[1][1]]
            values.append(value)
        if tuple(values) != expected:
            raise ValueError(f"Top diagonal mismatch for node {node}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--release", type=Path, help="article I v14 supplements ZIP")
    args = parser.parse_args()
    if args.release:
        check_release(args.release)
        print("Verified both supplementary tables, 25 products and 10 diagonals")
    for node, raw in zip((6, 7), RAW):
        print(f"A2 fundamental node {node} (indices start at 0)")
        for label, (a, b) in top_values(raw).items():
            print(f"  {label} = {a} + ({b}) sqrt(13)")


if __name__ == "__main__":
    main()
