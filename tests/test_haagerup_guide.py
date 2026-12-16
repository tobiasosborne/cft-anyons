"""Compare all 144 choices in the phase diagram with the exact fusion rules."""
import cmath
import json
from pathlib import Path
import shutil
import subprocess
import unittest

from scripts import haagerup_defects as hj


@unittest.skipUnless(shutil.which("node"), "JavaScript runtime not installed")
class PhaseGuide(unittest.TestCase):
    def test_every_column(self):
        source = (Path(__file__).parents[1]/"notes"/"haagerup.html").read_text(encoding="utf-8")
        code = source.split('<script id="evans-gannon">', 1)[1].split('</script>', 1)[0]
        probe = """
        const rows = N.map((m,z) => m.map((_,i) => {
          const d = model(z,i);
          return [d.all.size,d.channels,d.x,d.y,d.loop];
        }));
        console.log(JSON.stringify(rows));
        """
        result = subprocess.run(["node", "-e", code + probe], check=True,
                                capture_output=True, text=True, timeout=15)
        rows = json.loads(result.stdout)
        d = (3 + 13**0.5)/2
        dims = [1, d*d] + [1+d*d]*4 + [3*d]*6
        for z in hj.ALL:
            for i in hj.ALL:
                num, channels, x, y, loop = rows[z][i]
                self.assertEqual(num, len(hj.phases(z)))
                expected = [(j, m, int(39*((hj.WEIGHTS[j]-hj.WEIGHTS[i]) % 1)))
                            for j, k, m in hj.sector(z) if k == i]
                self.assertEqual([(t["j"], t["m"], t["spin"]) for t in channels], expected)
                mean = 0j
                for t in channels:
                    p = t["m"]*dims[t["j"]]/(dims[z]*dims[i])
                    self.assertAlmostEqual(t["p"], p)
                    mean += p*cmath.exp(2j*cmath.pi*t["spin"]/39)
                self.assertAlmostEqual(complex(x, y), mean)
                self.assertAlmostEqual(mean*dims[z]*cmath.exp(-2j*cmath.pi*hj.WEIGHTS[z]), loop)
