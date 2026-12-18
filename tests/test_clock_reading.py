"""Finite matrices in the Fibonacci clock walkthrough. No network or browser."""
from itertools import product
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

import numpy as np

from scripts.fibonacci_paired import F, PHI
from tests.test_annular_selector import clock_rows

PAGE = Path(__file__).resolve().parents[1] / "notes" / "clock.html"
OBJECTS = {"one": (0,), "tau": (1,), "taub": (1,), "both": (0, 1)}
DIMS = [1., PHI]
R = np.exp(1j * np.pi * np.array([-4/5, 3/5]))


def fusion_basis(charge, total):
    """Pairs (simple in the charge, simple in the probe) fusing to total."""
    return [(x, c) for x, c in product(OBJECTS[charge], (0, 1))
            if total in ((0, 1) if x == c == 1 else (x+c,))]


def crossing(charge, total, basis):
    """Half-braiding on a whole fusion channel, including the empty probe."""
    e = np.eye(len(basis), dtype=complex)
    tau = [i for i, (_, c) in enumerate(basis) if c]
    if charge in ("tau", "taub"):
        e[np.ix_(tau, tau)] = R[total] if charge == "tau" else R[total].conj()
    if charge == "both" and total == 1:
        # Rowell, Stong and Wang §5.3.2. Pass the probe through the reverse
        # and then the forward factor, changing the fusion tree in between.
        e[np.ix_(tau, tau)] = F @ np.diag(R) @ F @ np.diag(R.conj()) @ F
    return e


def insertions(z, q):
    """Build both maps of L7 (2) in the full bent head space.

    The page only diagonalises the directions hit by the cups. Here include
    every matrix entry in Hom(Fz c, Fq c), with the categorical trace weights.
    """
    shared = sorted(set(OBJECTS[z]) & set(OBJECTS[q]))
    first, last = [], []
    for total in (0, 1):
        a, b = fusion_basis(z, total), fusion_basis(q, total)
        ez, eq = crossing(z, total, a), crossing(q, total, b)
        direct = np.zeros((len(b), len(a), len(shared)), complex)
        for column, x in enumerate(shared):
            for i, (y, c) in enumerate(b):
                if y == x:
                    direct[i, a.index((x, c)), column] = np.sqrt(DIMS[total]/(DIMS[x]*(1+PHI)))
        wrapped = np.einsum("ab,bcf,cd->adf", eq.conj().T, direct, ez)
        first.append(direct.reshape(len(a)*len(b), len(shared)))
        last.append(wrapped.reshape(len(a)*len(b), len(shared)))
    return np.vstack(first), np.vstack(last)


def run_widget(script):
    html = PAGE.read_text(encoding="utf-8")
    engine = html.split('<script id="clock-engine">', 1)[1].split('</script>', 1)[0]
    run = subprocess.run(["node", "-"], input=engine + script, text=True,
                         check=True, capture_output=True, timeout=30)
    return [json.loads(line) for line in run.stdout.splitlines()]


class ClockReading(unittest.TestCase):
    def test_links_and_choices(self):
        html = PAGE.read_text(encoding="utf-8")
        ids = re.findall(r'\sid="([\w-]+)"', html)
        self.assertEqual(len(ids), len(set(ids)))
        for anchor in re.findall(r'\shref="#([\w-]+)"', html):
            self.assertIn(anchor, ids)
        for group in ("cc-z", "cc-q", "mv-z"):
            choices = html.split('id="' + group + '"', 1)[1].split("</div>", 1)[0]
            self.assertCountEqual(re.findall(r'data-c="(\w+)"', choices), OBJECTS)
            self.assertEqual(choices.count('aria-pressed="true"'), 1)

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_matrix_and_slot_counts(self):
        [matrix, counts, slots] = run_widget("""
            console.log(JSON.stringify(Array.from(selectorPath(3,.5))));
            console.log(JSON.stringify([1,2,3,4,5].map(fibMult)));
            console.log(JSON.stringify([9,14,18,36].map(slotsFor)));
        """)
        self.assertEqual(counts, [[1, 1], [2, 3], [5, 8], [13, 21], [34, 55]])
        self.assertEqual(slots, [4, 5, 5, 6])
        h = np.array(matrix).reshape(5, 5)
        rows = clock_rows(3, np.eye(1), np.eye(1), .5)
        np.testing.assert_array_equal(h, rows.T @ rows)
        np.testing.assert_array_equal(h @ [1, .5, .5, .5, .5], np.zeros(5))

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_all_charge_pairs(self):
        cases = run_widget("""
            for(const z in CHARGES) for(const q in CHARGES)
              for(const [n,d] of [[2,.05],[4,.3],[6,1]])
                console.log(JSON.stringify([z,q,n,d,chargeBlock(z,q,n,d)]));
        """)
        self.assertEqual(len(cases), 48)
        for z, q, n, delta, result in cases:
            with self.subTest(z=z, q=q, n=n):
                first, last = insertions(z, q)
                if first.shape[1]:
                    rows = clock_rows(n, first, last, delta)
                    levels, vectors = np.linalg.eigh(rows.conj().T @ rows)
                    width, k = first.shape
                    p = abs(vectors[:, 0])**2
                    weights = [p[:k].sum(), *p[k:-k].reshape(n, width).sum(axis=1), p[-k:].sum()]
                    np.testing.assert_allclose(result["probs"], weights, atol=1e-10)
                    self.assertAlmostEqual(result["e1"], levels[1], places=9)
                    if "overlaps" in result:
                        ref = np.linalg.eigvalsh(first.conj().T @ last)[::-1]
                        np.testing.assert_allclose(result["overlaps"], ref, atol=1e-12)
                    if z == "tau" and q == "taub":
                        self.assertAlmostEqual(result["dist2"], np.linalg.norm(first-last)**2)
                else:
                    # No idle or closed amplitude. Each head direction is pinned.
                    levels = np.linalg.eigvalsh(2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))
                self.assertAlmostEqual(result["e0"], levels[0], places=9)
                self.assertEqual(result["zeros"], int(z == q))
                self.assertEqual(result["zeros"], int(np.sum(levels < 1e-9)))

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_ising_program(self):
        cases = run_widget("""
            for(const n of [3,4]) for(const lam of [10,10000])
              console.log(JSON.stringify([n,lam,programDemo(n,.5,lam)]));
        """)
        self.assertEqual(len(cases), 4)
        for n, lam, result in cases:
            def at(op, site):
                return np.kron(np.kron(np.eye(2**site), op), np.eye(2**(n-1-site)))
            x = [at(np.array([[0, 1], [1, 0]]), i) for i in range(n)]
            z = [at(np.diag([1, -1]), i) for i in range(n)]
            terms = [-x[i]-z[i] @ z[(i+1) % n] for i in range(n)]
            path = clock_rows(n, np.eye(1), np.eye(1), .5)
            full = lam * np.kron(path.T @ path, np.eye(2**n))
            for y, term in enumerate(terms, 1):
                head = np.eye(n+2)[y]
                full += (n+5) * np.kron(np.outer(head, head), term)
            target = np.linalg.eigvalsh(sum(terms))
            low = np.linalg.eigvalsh(full)[:2**n]
            np.testing.assert_allclose(result["eK"], target, atol=1e-10)
            np.testing.assert_allclose(result["eH"], low, atol=1e-8)
            self.assertAlmostEqual(result["err"], np.max(abs(low-target)), places=8)


if __name__ == "__main__":
    unittest.main()
