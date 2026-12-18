"""Exact Grossman–Izumi data for the Q-system branch over Z/4.

Return 40 S in Z[sqrt(5)] and twist numerators in twentieths, in the
order of PR35. The twist excludes the central-charge multiplier.
"""

TWISTS = ((0,)*8 + (0, 10, 0, 5, 10, 15) + (5, 15, 5, 15)
          + (8, 8, 12, 12, 13, 3, 17, 7))
LABELS = ("1", "k", "pi", "k.pi", "phi+", "phi-", "k.phi+", "k.phi-",
          "sigma0", "sigma2", "sigma10", "sigma11", "sigma12", "sigma13",
          "nu+0", "nu+1", "nu-0", "nu-1", "mu+1+", "mu+1-", "mu+2+", "mu+2-",
          "mu-1+", "mu-1-", "mu-2+", "mu-2-")


def times(x, y):
    """Multiply pairs representing a + b sqrt(5)."""
    a, b = x
    c, d = y
    return a*c + 5*b*d, a*d + b*c


def dot(x, y):
    terms = [times(a, b) for a, b in zip(x, y, strict=True)]
    return tuple(map(sum, zip(*terms)))


def apply(matrix, counts):
    return [dot(row, [(n, 0) for n in counts]) for row in matrix]


def modular_data():
    """40 S, Grossman–Izumi 1501.07679, Theorem 3.8 and Example 4.3.

    Order: 1, k, pi, k pi, phi (+,-), k phi (+,-), six sigma,
    then the twelve labels in the order of the matrix on page 30.
    """
    s = [[(0, 0)] * 26 for _ in range(26)]

    def put(i, j, a, b=0):
        s[i][j] = s[j][i] = (a, b)

    sigma = [(0, 1), (2, 1)] + [(1, j) for j in range(4)]
    for i in range(8):
        shift = i % 2 if i < 4 else (i-4)//2
        for j in range(i, 8):
            if i < 4:
                put(i, j, 5, (-2 if i//2 == j//2 else 2) if j < 4 else 0)
            else:
                put(i, j, 5 + 10*(-1)**(i+j))
        for j, (g, t) in enumerate(sigma, 8):
            put(i, j, 10*(-1)**(shift*(g+t) + (i >= 4)*g))
        for j in range(14, 26):
            sign = (-1)**(shift*(j < 18 or j >= 22))
            if i < 4:
                put(i, j, 0, sign*(-1)**(i//2)*(2 if j < 18 else 4))
            elif j < 18:
                put(i, j, 10*sign*(-1)**(i + (j-14)//2))
    for i, (g, t) in enumerate(sigma, 8):
        for j, (h, u) in enumerate(sigma, 8):
            put(i, j, (20, 0, -20, 0)[(h*t + g*u) % 4])

    # Coefficients in units of 40 / sqrt(20), c_j = 2 cos(j pi / 5).
    coeff = {"+": (0, 4), "-": (0, -4), "1": (10, 2), "2": (10, -2),
             "3": (-10, 2), "4": (-10, -2)}
    corner = (
        "3214-+-++-+-", "2341-+-+-+-+", "1432-+-++-+-", "4123-+-+-+-+",
        "----33113311", "++++33112244", "----11331133", "++++11334422",
        "+-+-32142341", "-+-+32143214", "+-+-14324123", "-+-+14321432",
    )
    for i, row in enumerate(corner, 14):
        s[i][14:] = [coeff[entry] for entry in row]
    return s
