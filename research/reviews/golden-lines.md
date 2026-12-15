# Checks on Fibonacci lines and boundaries

*15 December 2026. Writer’s record for [L1 and L2](../golden-lines.md). L1 remains proposed pending a different-model review. L2 is open.*

## Conventions and limits

The [closed line of Feiguin et al., p. 4](https://arxiv.org/pdf/cond-mat/0612341#page=4) is recoupled in the gauge of F1. The path matrices use bit one for the tensor unit and zero for $\tau$. The only nontrivial $F$ block has external charges all $\tau$ and row and column order $1,\tau$. The closed loop sums fusion channels and has two eigenvalues. It is not a unitary symmetry. The seam move in the twisted space is unitary.

For the segment the two trivalent junctions require the incoming and outgoing heights to coincide at $\tau$. The changed heights between them are allowed to vary. Moving the defect one edge in the rotating cut frame uses the other pairing of the four adjacent heights. The ratio of the two tensors is the telescoping dimension factor in §3. Direct contraction with pinned ends checks that convention. A naive attempt to get the full loop by moving a pinned seam all the way around and projecting it back fails. The starting gap is still constrained. Closing the free indices of the local tensors gives the unpinned line.

## Diagnostics

Use NumPy and SciPy and run the [diagnostic](../../scripts/golden_strings.py) as follows.

~~~
OPENBLAS_NUM_THREADS=1 python3 -B -m scripts.golden_strings 6 8 10 12
~~~

Put $P_-=(\varphi1-D_L)/\sqrt5$. For the opposite-gap segment $O=O_{0,L/2}$ the final two columns give $\|P_-O\Omega\|^2$ and $\|\Pi_{\rm first}P_-O\Omega\|^2$ with the first excited energy projection on the full ring. Both are unnormalised. Neither is a scaling dimension or a probability conditional on emission.

| Strands | Disk rank | Other rank | Other weight | Other weight at first level |
|---:|---:|---:|---:|---:|
| 6 | 5 | 13 | 0.095146 | below $10^{-20}$ |
| 8 | 13 | 34 | 0.172858 | 0.051481 |
| 10 | 34 | 89 | 0.095905 | below $10^{-20}$ |
| 12 | 89 | 233 | 0.169088 | 0.041561 |

The visibility of one level depends on the geometry in these examples. I did not infer a general parity rule. The [tests](../../tests/test_golden_strings.py) check fusion, symmetry, disk rank, the ground vector, bond commutators including the seam, the unitary move, the two distinct closures and the charged component. They check every directed proper segment of the four- and six-strand rings through one doubling, with and without the 24-layer F2 circuit. The tests incur no claim of exactness at arbitrary size.

## What to check next

- Verify closure and the disk embedding with the marked cut on both sides of each bond. Check the endpoint transport as a morphism with boundary legs, including for a short segment and a wrapping segment.
- Complete the action of the twisted tube algebra with junctions and determine how the central-puncture description relates to it. The charge projectors on the untwisted ring are only one part of that question.
- Identify compatible boundary Hamiltonians and a physical scaling limit of defect sectors. Neither the finite calculations nor the module selection rule proves survival or charge recovery.
