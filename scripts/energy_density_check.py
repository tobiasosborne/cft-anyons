"""Small free-Fock and Wick-sum checks for PR115. No estimate uses this script.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 scripts/energy_density_check.py
"""
import numpy as np


PI = np.pi
Q0, QA, Q1 = (0, 1, 2, 3), (0, 1, 2, 4), (1, 2, 3, 4)
H0 = [(x, x + 1, w) for x, w in enumerate((.5, 1, 1, 1, .5), 1)]
W1 = [(0, 1, 1.), (2, 3, 1.)]
W3 = W1 + [(x + 4, y + 4, -w) for x, y, w in W1]


def contraction(distance):
    return 2 / (PI * distance) if distance % 2 else 0.


def wick_bonds(sites):
    result = []
    for i, x in enumerate(sites):
        for j in range(i + 1, 4):
            a, b = [sites[k] for k in range(4) if k not in (i, j)]
            result.append((a, b, (-1) ** (j - i - 1) * contraction(sites[j] - x)))
    return result


def quadratic_jet(bonds):
    def folded(word):
        mass = np.zeros((4, 4))
        anti = np.zeros((4, 4))
        for x, y, w in word:
            a, b = x % 4, y % 4
            mass[a, b] += w
            mass[b, a] -= w
            anti[a, b] -= (x // 4 + y // 4) * w
            anti[b, a] += (x // 4 + y // 4) * w
        return mass, anti

    e = np.array([[1., 1], [1, -1], [1, 1], [1, -1]]) / 2
    a0, r0 = folded(H0)
    a, r = folded(bonds)
    de = a0 @ a @ e / 4
    b = (e.T @ r @ e + de.T @ r0 @ e + e.T @ r0 @ de)[0, 1]
    slopes = [sum(w * (y - x) * sign ** (y - x) for x, y, w in bonds) / 4
              for sign in (1, -1)]
    return -2 * (e.T @ a @ e)[0, 1], (slopes[0], -slopes[1]), b


def contact(n, quartic, probe, p, r):
    """State response of a scaled quadratic insertion to Wick quartics."""
    length = 4 * n
    step = 2 * PI / length
    target = np.array([p * step, PI + r * step])
    pair_energy = 4 * n * np.sin(target).sum()
    response = 0j
    for sign in (-1, 1):
        for alias in (PI / 2, PI, 3 * PI / 2):
            k = step * (np.arange(length // 2) + .5)
            total = alias + sign * (p + r) * step
            l = total - k
            keep = ((l > k + 1e-10) & (l < PI - 1e-10)
                    & ~((abs(k - target[0]) < 1e-10) & (abs(l - target[1]) < 1e-10)))
            k = k[keep]
            l = l[keep]
            energy = 4 * n * (np.sin(k) + np.sin(l))
            insertion = -1j * n / 2 * sum(
                w * (np.exp(-1j * (k * x + l * y)) - np.exp(-1j * (l * x + k * y)))
                for x, y, w in probe
            )
            first = np.full_like(k, -target[0])
            second = np.full_like(k, -target[1])
            tail = (l, k) if sign > 0 else (-k, -l)
            legs = np.stack((first, second, *tail), axis=-1)
            vertex = sum(w * np.linalg.det(np.exp(1j * legs[:, None, :] *
                         np.array(sites)[None, :, None])) / 4 for sites, w in quartic)
            if sign > 0:
                response += np.sum(vertex * insertion / (pair_energy - energy))
            else:
                response -= np.sum(vertex * insertion.conj() / (pair_energy + energy))
    return response


def check_sums():
    counterterm = [(x, y, -8 / (3 * PI)) for x, y, _ in W1]
    mass, slopes, b = quadratic_jet(wick_bonds(Q0) + counterterm)
    np.testing.assert_allclose([mass, *slopes, b], [0, 4 / (3 * PI), 4 / (3 * PI), 0],
                               atol=1e-13)
    mass, slopes, b = quadratic_jet(wick_bonds(QA))
    np.testing.assert_allclose([mass, slopes[0] - slopes[1], b], [0, 16 / (3 * PI), 0],
                               atol=1e-13)
    n = 2048
    for sites in (Q0, QA, Q1):
        answers = [contact(n, [(sites, 1)], H0, p, r)
                   for p, r in ((1.5, -.5), (2.5, -1.5))]
        np.testing.assert_allclose(*answers, atol=3e-3)
        if sites == Q1:
            assert all(x.real < -.16 for x in answers)
        else:
            assert all(abs(x) < .003 for x in answers)
        print(f"Wick state response {sites} at the two witnesses: {answers}")
    shifted = tuple(x + 4 for x in Q0)
    np.testing.assert_allclose(contact(n, [(Q0, 1), (shifted, -1)], H0, 1.5, -.5),
                               0, atol=1e-11)
    print("(a) Zero response to a cell divergence, (c) nonzero response to a strand shift")
    probes = ([(Q0, 1)], 1.5, -.5)
    eta = .17
    base = contact(n, probes[0], H0, *probes[1:])
    w1_response = contact(n, probes[0], W1, *probes[1:]) / n
    w3_response = contact(n, probes[0], W3, *probes[1:])
    factor = n * (1 - np.exp(-2j * PI / n))
    np.testing.assert_allclose(w3_response, factor * w1_response, atol=1e-11)
    with_divergence = H0 + [(x, y, eta * w) for x, y, w in W3]
    np.testing.assert_allclose(contact(n, probes[0], with_divergence, *probes[1:]),
                               base + eta * factor * w1_response, atol=1e-11)
    assert w3_response.real < -.2
    print(f"(d) Change of free representative adds nonzero state response {w3_response}")


def check_phase_free():
    n = 4
    size = 1 << (2 * n)
    modes = 2 * PI / (4 * n) * (np.arange(2 * n) + .5)
    states = np.arange(size)
    energies = np.array([sum(4 * n * np.sin(k) for j, k in enumerate(modes)
                             if state & (1 << j)) for state in states])
    creation = []
    for j in range(2 * n):
        low = states[(states & (1 << j)) == 0]
        signs = np.array([(-1) ** int(x).bit_count() for x in low & ((1 << j) - 1)])
        creation.append((low, low | (1 << j), signs))

    def gamma(x, vector):
        result = np.zeros(size, dtype=complex)
        for k, (low, high, signs) in zip(modes, creation):
            phase = np.exp(-1j * k * x) * np.sqrt(2 / (4 * n))
            result[high] += signs * phase * vector[low]
            result[low] += signs * phase.conjugate() * vector[high]
        return result

    def insert(word, harmonic, vector):
        result = np.zeros(size, dtype=complex)
        for j in range(n):
            for sites, weight in word:
                tmp = vector
                for x in reversed(sites):
                    tmp = gamma(x + 4 * j, tmp)
                result += weight * np.exp(2j * PI * harmonic * j / n) * tmp
        return result

    def quadratic(bonds):
        return [((x, y), -1j * b) for x, y, b in bonds]

    vacuum = np.eye(1, size, dtype=complex)[0]
    target = np.zeros(size, dtype=complex)
    target_index = (1 << 1) | (1 << (2 * n - 1))
    target[target_index] = 1
    direction = [(Q0, 1)] + quadratic([(x, y, -8 * b / (3 * PI)) for x, y, b in W1])

    def tangent(vector, index):
        denominator = energies[index] - energies
        good = abs(denominator) > 1e-9
        perturbation = n * insert(direction, 0, vector)
        perturbation[index] = 0.
        assert np.linalg.norm(perturbation[~good]) < 1e-10
        result = np.zeros_like(vector)
        result[good] = perturbation[good] / denominator[good]
        return result

    dvac, dtarget = tangent(vacuum, 0), tangent(target, target_index)

    def amplitude(word):
        output = insert(word, 1, vacuum)
        return (np.vdot(target, output),
                np.vdot(dtarget, output) + np.vdot(target, insert(word, 1, dvac)))

    mass, dmass = amplitude(quadratic(W1))
    phase = mass.conjugate() / abs(mass)
    dphase = dmass.conjugate() / abs(mass) - phase * (dmass / mass).real
    for word in (quadratic(W1), [(Q0, 1)]):
        divergence = word + [(tuple(x + 4 for x in sites), -weight) for sites, weight in word]
        probe, dprobe = amplitude(word)
        div, ddiv = amplitude(divergence)
        exact = 1 - np.exp(-2j * PI / n)
        np.testing.assert_allclose([div, ddiv], exact * np.array([probe, dprobe]), atol=1e-12)
        measured = 1j * n * (dphase * div + phase * ddiv) / (2 * PI)
        expected = 1j * n * exact * (dphase * probe + phase * dprobe) / (2 * PI)
        np.testing.assert_allclose(measured, expected, atol=1e-12)
    full_source = amplitude([(Q0, 1)])[1]
    wick_source = amplitude(quadratic(wick_bonds(Q0)))[1]
    assert abs(full_source - wick_source) > 1e-3
    print("(b) Exact cross-witness mixed derivative for quadratic and quartic divergences")
    print("    Bare Wick replacement of the quartic source changes that finite-size derivative")


if __name__ == "__main__":
    check_sums()
    check_phase_free()
