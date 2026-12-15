# Checks on Fibonacci lines and boundaries

*15 December 2026. Writer’s record for [L1 and L2](../golden-lines.md). The independent reading of L1 follows below. L2 is open.*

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

## Independent review of L1 (Opus, 15 December 2026)

*Reviewer: Claude Opus 5.5, working from the study, the script and the tests only. I did not see the writer's reasoning beyond this file. If the writer of L1 was also an Opus model, this does not count as a different-model review under AGENTS.md.*

**Verdict.** L1 is correct as stated, at every even $L\ge4$, for full periodic Fibonacci paths in the real gauge of F1. I recommend accepting it with the scope of the register row and the two caveats below. L2 is untouched by this review and stays open.

### What I checked, claim by claim

1. **Fusion and commutation of the loop.** $D_L^*=D_L$, $D_L^2=1+D_L$ and $[D_L,P_i]=0$ for every bond, seam included. The argument is that $D_X$ is the categorical action of a $\tau$ line on $\bigoplus_a\operatorname{Hom}(a,a\otimes X)$, natural in $X$. It is sound. It is short only at "insert resolutions of the identity", which is the standard derivation of the anyon-chain loop MPO and needs no new idea. I recomputed it independently for $L=6,8,10,12$. All commutators are below $2\times10^{-15}$.

2. **Disk projector.** On each total-unit copy the cut label carries $N_\tau=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ in the basis $1_a\otimes f$. This is exact, because $(v^*\otimes1)(1_\tau\otimes1_a\otimes f)v=v^*v\otimes f$. On a total-$\tau$ copy only $a=c=\tau$ survives, with eigenvalue $-\varphi^{-1}$. So the $\varphi$ eigenspace has dimension $\dim K_L$ and is the image of $f\mapsto(1+\varphi^2)^{-1/2}\bigoplus_ad_a(1_a\otimes f)$. That is the isometry $I_L$ of the F2 review. As an independent check, I computed the span of all bond words applied to the ground vector, which is the F2.4 disk span. It agrees with the range of $P_{\rm disk}$ to $2\times10^{-10}$ for $L=6,8,10,12$, with ranks $5,13,34,89$.

3. **Cup and circuit covariance of the loop.** $D_{2L}GJ=GJD_L$ follows from naturality and cyclicity. The step "each gate is a polynomial in the bonds" deserves a sentence. A three-strand gate lies in $\operatorname{End}(\tau^{\otimes3})$, which has dimension $1+2^2=5$. This is reached by $\mathrm{TL}_3$ at loop value $\varphi$, so every categorical three-strand gate is a word in its two bonds. The tests confirm the identity with the 24-layer F2 circuit at $L=4,6$.

4. **Unitary move against loop $F$ matrices.** This is the point most likely to hide a convention error. I checked all 16 height tuples. The move coefficient $F^{\tau b\tau}_c[a,z]$ equals $F^{\tau a\tau}_z[c,b]\sqrt{d_ad_z/(d_cd_b)}$ on every admissible tuple. Each of the four tuples where they differ violates admissibility. They are $(a,b)$ both unit, $(c,z)$ both unit, $a,c$ both unit or $b,z$ both unit. `_entry` tests only the two vertical conditions and leaves the horizontal ones to the path basis, which is correct but implicit. The ratio is the usual tetrahedral symmetry of the unitary, isotopy-normalised $6j$ symbol. Along a segment it telescopes to $\sqrt{d_{x_i}d_{y_{i+l}}/(d_{y_i}d_{x_{i+l}})}$. That is $1$ when both ends are pinned to the same height. The study's account is right.

5. **The cut and the dimension count.** By hand, $\dim\mathcal H^\circ_L=2p+q$. The twisted space has the dimension of closed paths of length $L+1$. That is $2q+(p+q)=p+3q$. The §4 table is consistent with $\operatorname{Hom}(Fz,d)$ for $Z(\mathrm{Fib})$.

6. **Pinned junctions.** $C_i$ is a partial isometry with $C_i^*C_i$ the projection onto height $\tau$ at gap $i$. The tests check this at $L=6$. The study correctly calls it one choice. It is the only one of the three admissible spine channels $(1\to\tau)$, $(\tau\to1)$, $(\tau\to\tau)$ that keeps the height at the mark, and so the only one giving a map of $\mathcal H^\circ_L$ to itself. I verified that the pinned once-around tube $C_0^*U^LC_0$ equals the $(\tau,\tau)$ block of $D_L$ exactly, at $L=6,8,10,12$. The test's statement that the pinned tube differs from the loop is therefore not a defect. The difference is the two height-changing channels; see L4 in [strip junctions](../strip-junctions.md).

7. **Endpoint commutators.** $[P_j,O_{i,l}]=0$ for $j\ne i,i+l$. $P_j$ acts at height $j$ using edges $j-1,j$. Inside the arc both edges carry the line and interchange applies. Outside, the heights and the pinned ends are untouched. At $j=i$ or $j=i+l$ exactly one edge carries the line. When $l=1$ the operator is $-\varphi^{-1}$ times the two height projections, and the claim is trivially true. The tests confirm this at $L=8$ for three starts.

8. **Covariance of the open string under the cup layer.** With $a(i)=4\lfloor i/2\rfloor+(i\bmod2)$, the fine height at $a(i)$ equals the coarse height $x_i$, because each inserted cup returns to its outer height. The cup in the gap before an even start lies outside the segment. The cup before an even end lies inside it and is absorbed by naturality with both ends pinned. The statement $O'J=JO_{i,l}$ holds for all directed proper segments. This includes segments that wrap through the seam, which the tests check exhaustively at $L=4,6$. $(GO'G^*)GJ=GJO_{i,l}$ is immediate from unitarity of $G$. The light-cone bound uses only that a three-strand gate commutes with $O'$ unless one of its two bonds sits at a marked height. A gate that does not commute adds at most two strands on each side.

### Script and tests

`python3 -B -m unittest tests.test_golden_strings` passes four tests in 0.65 s. The diagnostic reproduces the table of the writer's record to all printed digits for $L=6,8,10,12$. The first-level weights at $L=6,10$ are $4\times10^{-32}$ and $2\times10^{-32}$, which is exact zero up to rounding. The tests do what the record says. Two gaps remain. The disk-range identity is tested only through the trace and the ground vector, and my span check above closes this at $L\le12$. There is also no test of the move/loop ratio on its own.

### Caveats on scope

- The proofs in §§2–3 are sketches at the level of interchange and naturality. They are correct, but a reader must supply the standard MPO derivation.
- Nothing here bears on the physical limit. The charged weight $\|P_-O\Omega\|^2$ alternates between $\approx0.095$ and $\approx0.17$ with $L\bmod4$. As the record says, no parity rule or scaling dimension should be read from it.

## Integration, 15 December 2026

GPT-6.3 Astra wrote L1 and Claude Opus 5.5 checked it independently. The [tests](../../tests/test_golden_strings.py) now check the move and loop ratio on admissible tuples, the pinned full turn and the strip identities. The small first-level weights at two sizes are consistent with zero. No exact vanishing or parity law follows from the numerical precision.
