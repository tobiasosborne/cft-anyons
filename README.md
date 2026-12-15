# cft-anyons

We seek a uniform way to turn categorical data into local lattice models with a rigorous conformal scaling limit in 1+1 dimensions. One construction works for a unitary fusion category with a chosen simple self-dual particle of quantum dimension greater than one. Hopping plus a local test for neutral pairs gives a conformal net on the finite-energy space of the neutral ring, with central charge one in each chirality. The continuum theory is the same across this class. Recovering the input category as the sector theory remains open.

Read the [overview](notes/overview.html) offline ([editable source](notes/overview.md)) and the [research register](research/README.md) of claims, scopes and dependencies.

The running example is [half-$E_8$](research/half-e8.md). [One species and a vacancy](research/generator.md) generate all four charges in three cells. Its [quantum double](research/half-e8-lifts.md) supplies crossings. The [two-edge Hamiltonian](research/two-edges.md) gives a concrete test of the programme.

- [Fine-graining an anyon chain](notes/fine-graining.html) builds the general wavelet from a two-to-three example, then follows the occupied orbitals from 13 to 27 sites. It explains the inverse, crossings, neutral pairs and the one-site update.
- [A hopping chain that reads its fusion state](notes/paired-chain.html) follows the paired vacuum through the wavelet and extracts conformal weights from a two-site measurement.
- [From a fork to a local observable](notes/construction.html) gives the general finite-ring construction, its hypotheses and the ground-state bound.
- [What the energy bonds miss](notes/disk.html) shows why the ground state on $E_8$ agrees with that on $A_{29}$ on all bond words, and constructs a three-cell observable outside their reach.
- [Why three taps fail](notes/folding.html) explains why an exactly conserved current can still give the wrong vacuum brackets, and how the five-tap candidate emerges.
- [Two anyons, four taps](notes/wavelets.html) is an interactive plate showing interference and the double braiding of two half-$E_8$ particles. Its wavelet acts on positions.
- [Why the central term is cubic](notes/cubic.html) gives the finite-difference proof and a four-site test.
- [What an annulus can test](notes/annulus.html) says what rotation and heat on a punctured ring certify, and what they cannot.
- [Can a larger wavelet carry the vacuum?](notes/banks.html) reads the banks of any ratio, pair creation and the faithful vacuum that defeats banks of bounded spread with empty details.

All nine companion notes work offline. The reference routines in [scripts/anyon_bank.py](scripts/anyon_bank.py) check the ordered-position part of W9 to W12 and W16 in floating point. They carry no categorical data and do not implement W15. The [hopping calculations](scripts/fermi_bank.py) compare two ways to refine the occupied orbitals. These are finite checks.

## Try the orbital examples

The [variable-ratio transform](scripts/variable_bank.py) matches the occupied modes of two rings. The [nested schedule](scripts/consecutive_bank.py) uses a common reference grid across many sizes. The [one-site update](scripts/every_site_bank.py) transports both reference seas through every integer size. It uses a small [onsite energy](research/every-site-spectrum.md) between multiples of four. The [proof](research/every-site-bank.md) treats the full neutral Hilbert spaces, including the fusion states. These examples use NumPy and work with the dense orbital matrices alone.

```
python3 -B -m scripts.variable_bank       # 12 to 20
python3 -B -m scripts.consecutive_bank    # 12 to 32
python3 -B -m scripts.every_site_bank     # 13 to 27
```

## Earlier work

The previous project is **retired**. Its [archive](archive/2026-12-14/README.md)
preserves the work through commit `c599fb755edef9fe379d4cb55e6d183a09f97107`.

The archive is for background only. Its assumptions, conventions and instructions
do not carry over to new work.

## Regenerate and check

```
python3 notes/render.py                    # needs fmd installed, rewrites notes/overview.html
python3 notes/render.py notes/cubic.md notes/cubic.html
python3 notes/render.py notes/folding.md notes/folding.html
python3 notes/render.py notes/disk.md notes/disk.html
python3 notes/render.py notes/construction.md notes/construction.html
python3 notes/render.py notes/annulus.md notes/annulus.html
python3 notes/render.py notes/banks.md notes/banks.html
python3 notes/render.py notes/fine-graining.md notes/fine-graining.html
python3 notes/render.py notes/paired-chain.md notes/paired-chain.html
python3 -B -m unittest discover -s tests
```
