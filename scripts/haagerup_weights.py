"""Exact second-stress weights for the Haagerup four-point test (HJ11).

With --release use the article I v14 supplements ZIP as in haagerup_tops.
Read only two JSON files. No third-party code or pickled data are loaded.
"""
from argparse import ArgumentParser
import ast
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from scripts import haagerup_tops as tops


CARTANS = ((0, -1, 1, 0, 1, 0, 0, 0), tops.CARTAN)
# Signed traces of the five g_j from HJ5 on the indicated horizontal type.
RAW = {
    ("b", 3, 1): "1/5 1/2 -2/5 0 0",
    ("b", 2, 4): "1/5 0 -3/25 0 1/20",
    ("b", 1, 5): "4/15 1/2 -3/25 0 1/20",
    ("c1", 0, 2): "1/5 1/6 0 0 1/18",
    ("c2", 0, 0): "2/3 0 -2/15 -40/9 1/18",
    ("c2", 1, 3): "4/15 1/2 -19/75 -4/9 1/45",
    ("+", 1, 5): "4/15 1/6 -19/75 -4/9 1/20",
    ("-", 1, 5): "4/15 1/6 -19/75 -4/9 1/45",
    ("+", 0, 6): "1/5 1/6 -2/15 -4/9 0",
    ("-", 0, 6): "1/5 1/6 -2/15 -4/9 1/18",
}
PRIMARY = {("S", 1, 3): Q(1, 19), ("S", 1, 5): Q(68, 57)}


def weights():
    out = {k: tops.top_values([Q(q) for q in line.split()])["h2"]
           for k, line in RAW.items()}
    out.update({k: (h, Q(0)) for k, h in PRIMARY.items()})
    return out


def orbit(seed):
    """Weyl orbit of a vector in Dynkin coordinates."""
    reached, stack = {seed}, [seed]
    while stack:
        a = stack.pop()
        for i, t in enumerate(a):
            if not t:
                continue
            b = list(a)
            b[i] = -t
            for j, k in tops.EDGES:
                if i == j or i == k:
                    b[k if i == j else j] += t
            b = tuple(b)
            if b not in reached:
                reached.add(b)
                stack.append(b)
    return reached


def lattice_weights():
    def highest(*nodes):
        return orbit(tuple(int(i in nodes) for i in range(8)))

    def roots(i):
        d = [0]*8
        d[i] = 2
        for a, b in tops.EDGES:
            if i in (a, b):
                d[b if i == a else a] = -1
        return orbit(tuple(d))

    return {"b": roots(0) | roots(6), "c1": highest(6), "c2": highest(0),
            "+": highest(0, 6), "-": highest(0, 7)}


def signed_weights(states, a, b):
    """Isolate a highest multiplicity by two Weyl differences."""
    for d in states:
        x, y = [sum(i*j for i, j in zip(row, d)) for row in CARTANS]
        if x in (a, a+2) and y in (b, b+2):
            yield d, 1 if (x == a) == (y == b) else -1


def check_release(path):
    def read(name, sha):
        data = archive.read(tops.ROOT+name)
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(f"Unexpected data in {name}")
        return json.loads(data)

    with ZipFile(path) as archive:
        raw = read("cas-II/commutant_griess.json", tops.TABLES["cas-II/commutant_griess.json"])
        lines = read("cas-II/isotropic_lines_II_9.json",
                     "293caaba7116fbcfc2d9bb491161e67b4fd295d6cd71aa0e9e693d841442cc74")
    forms = []
    for row in raw["II"]["basis"]:
        form = []
        for key, coefficient in row.items():
            momentum, modes = ast.literal_eval(key)
            if not any(momentum):
                if tuple(m for m, i in modes) != (1, 1):
                    raise ValueError("Unexpected term on the diagonal")
                form.append((modes[0][1], modes[1][1], Q(coefficient)))
        forms.append(form)
    states = lattice_weights()
    for (name, a, b), raw_values in RAW.items():
        terms = list(signed_weights(states[name], a, b))
        values = [sum(s*d[i]*d[j]*q for d, s in terms for i, j, q in form) for form in forms]
        if sum(s for _, s in terms) != 1 or values != list(map(Q, raw_values.split())):
            raise ValueError(f"Wrong trace for {(name, a, b)}")
    for (_, a, b), value in PRIMARY.items():
        entries = lines[str((a, b))]
        if len(entries) != 1 or Q(entries[0]["h2"]) != value:
            raise ValueError(f"Wrong weight for {(a, b)}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--release", type=Path)
    args = parser.parse_args()
    if args.release:
        check_release(args.release)
        print("Verified 50 signed traces and the two primary table entries")
    for key, (a, b) in weights().items():
        print(key, f"{a} + ({b}) sqrt(13)")
