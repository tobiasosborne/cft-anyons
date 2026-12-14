# cft-anyons

We seek one analytic prescription that turns admissible categorical input into families of local lattice models whose operator-algebraic scaling limit is a rigorous conformal field theory in 1+1 dimensions. We have kinematical constructions and conditional convergence theorems. Deriving the needed estimates for a critical family remains open. Read the [overview](notes/overview.html) offline ([editable source](notes/overview.md)) and the [research register](research/README.md) of claims, scopes and dependencies.

The running example is [half-$E_8$](research/half-e8.md). Its [quantum double](research/half-e8-lifts.md) supplies crossings without enlarging the four-label site. Explore [Two anyons, four taps](notes/wavelets.html) to see how interference changes the amplitudes when two wavelet packets overlap. The page works offline.

Read [Why the central term is cubic](notes/cubic.html) for the locality argument and the four-site test of a proposed Hamiltonian.

The previous project is **retired**. Its [archive](archive/2026-12-14/README.md)
preserves the work through commit `c599fb755edef9fe379d4cb55e6d183a09f97107`.

The archive is for background only. Its assumptions, conventions and instructions
do not carry over to new work.

## Regenerate and check

```
python3 notes/render.py                    # needs fmd installed, rewrites notes/overview.html
python3 notes/render.py notes/cubic.md notes/cubic.html
python3 -B -m unittest discover -s tests
```
