"""Cross-check the reader's interactive examples against the finite matrices."""
from importlib.util import find_spec
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

if find_spec("numpy"):
    import numpy as np
    from scripts import variable_bank

PAGE = Path(__file__).resolve().parents[1] / "notes" / "fibonacci.html"


def script(page, name):
    return re.search(r'<script[^>]*\bid="' + name + r'"[^>]*>(.*?)</script>', page, re.S)[1]


class FibonacciReading(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = PAGE.read_text(encoding="utf-8")

    def test_internal_navigation(self):
        ids = re.findall(r'\sid="([\w-]+)"', self.page)
        self.assertEqual(len(ids), len(set(ids)))
        for anchor in re.findall(r'\shref="#([\w-]+)"', self.page):
            self.assertIn(anchor, ids)
        for tag in re.findall(r'<svg\b.*?</svg>', self.page, re.S):
            self.assertIn("<title", tag[:750])
            self.assertIn("<desc", tag[:1000])

    @unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "needs NumPy and SciPy")
    def test_small_ring_chart(self):
        from scripts.fibonacci_paired import low_levels
        data = json.loads(script(self.page, "fg-data"))
        for size in (8, 12):
            trials = data[str(size)]
            self.assertEqual(len(trials), 4)
            for mu, states in zip((.25, 1, 4, 16), trials):
                target = size/(2*np.pi)*np.tan(np.pi/(2*size))
                self.assertEqual(sum(p == size//2 and abs(e-target) < 1e-8 for p, e in states), 2)
                if size == 8:
                    levels = low_levels(size, mu, 7)
                    values = [(p, (e-levels[0][0])*size/(4*np.pi)) for e, p in levels[1:]]
                    np.testing.assert_allclose(states, values, atol=6e-10, rtol=0.)
        # Running all twelve-site sparse diagonalisations is a separate check.
        self.assertEqual(sum(e < .25 for _, e in data["12"][1]), 3)

    @unittest.skipUnless(find_spec("numpy") and shutil.which("node"), "needs NumPy and Node.js")
    def test_wavelet_lab(self):
        source = script(self.page, "fb-bank-engine") + """
        for (const n of [8,12,16,32,64,96]){
          for (const alpha of [0.5,1]){
            const bank=fibreBank(n,alpha);
            const columns=[0,1,2].flatMap(st=>
              Array.from({length:st===0?n:n/2},(_,x)=>bank.site(st,x)));
            console.log(JSON.stringify({n,alpha,columns}));
          }
        }
        """
        run = subprocess.run(["node", "-e", source], capture_output=True, check=True, timeout=60)
        self.assertEqual(len(run.stdout.splitlines()), 12)
        for record in run.stdout.splitlines():
            result = json.loads(record)
            n, alpha = result["n"], result["alpha"]
            parts = np.array(result["columns"])
            q = (parts[:, :, 0]+1j*parts[:, :, 1]).T
            reference = variable_bank.ring_operator(n, 2*n, alpha, balanced=True)
            slots = [x for stream in variable_bank.layout(n, 2*n) for x in stream]
            np.testing.assert_allclose(q, reference[:, slots], atol=2e-10, rtol=0.)
            occ = np.column_stack([q[:, :n]@variable_bank.fermi_sea(n, alpha), q[:, n:n+n//2]])
            np.testing.assert_allclose(np.sum(np.abs(occ)**2, axis=1), .5, atol=2e-10, rtol=0.)
            phase = np.linalg.det(variable_bank.fermi_sea(2*n, alpha).conj().T@occ)
            self.assertAlmostEqual(phase, variable_bank.reference_phase(n, 2*n), places=9)


if __name__ == "__main__":
    unittest.main()
