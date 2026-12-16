"""List the proposed T22 targets and the T24 rotation correction exactly.

The affine label is twice the spin. Angles in the final column are in turns
modulo one. The direct-edge column weight has seven entries in the order of
the paired triplets. All fractions are exact.
"""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Sector:
    columns: tuple
    fundamental: int

    @property
    def spin(self):
        return sum(abs(x) for x in self.columns)

    @property
    def label(self):
        name = str(2 * self.spin)
        if self.spin == 7:
            name += "+" if self.columns[-1] > 0 else "-"
        return name, "tau" if self.fundamental else "1"

    @property
    def spectator(self):
        return (self.spin + self.fundamental) % 2

    @property
    def discarded(self):
        """S_0 on the direct and reflected edge, respectively."""
        s = self.spin
        return (Fraction(s * (14 - s), 30),
                Fraction(self.fundamental, 10) + Fraction(self.spectator, 2))

    @property
    def weights(self):
        return (Fraction(self.spin * (self.spin + 1), 30),
                Fraction(2 * self.fundamental, 5))

    @property
    def spin_correction(self):
        direct, reflected = self.discarded
        return reflected - direct


def sectors():
    weights = [(1,) * s + (0,) * (7 - s) for s in range(8)]
    weights.append((1,) * 6 + (-1,))
    return tuple(Sector(w, e) for w in weights for e in (0, 1))


if __name__ == "__main__":
    print("label     columns  N   S(-)   S(+)    h(-)   h(+)    turn")
    for a in sectors():
        columns = "".join({-1: "-", 0: ".", 1: "+"}[i] for i in a.columns)
        values = (*a.discarded, *a.weights, a.spin_correction % 1)
        print(f"{','.join(a.label):9s} {columns}  {a.spectator} " +
              " ".join(f"{str(q):>6s}" for q in values))
