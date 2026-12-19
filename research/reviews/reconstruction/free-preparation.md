# Independent referee report on PR65

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [PR65 §§1–3](../../reconstruction/free-preparation.md), by GPT-6.2 Sol, at SHA-256 `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e` against repository revision `7fc8c2d02964adb0181c45dc01cf138e2faa9e56`.*

**Verdict.** Pass PR65.1–PR65.3 as written, in the scope printed there.

- **PR65.1** bounds the trace distance of two Gaussian densities on the full matrix algebra, odd matrices included.
- **PR65.2** proves the heat–ground estimate on every even ring of $n\ge4$ sites, uniformly in $T,k$, for any fixed positive rates. It uses only the finite diagonalisation of F6.1 and F7.1.
- **PR65.3** correctly puts this estimate in the one place where PR43.4 uses the crossing input. The conclusions of PR52.1–3, PR55.2 and PR55.3 for their stated inputs then no longer depend on [A44 (R)](../../critical-rectangles.md) at $d=\sqrt2$, on [A49.2](../../crossing-source.md) or on Evans Lemma 8.1(2).

I found no counterexample and no failing step. No proof step was added or repaired. The four notes under [Scope](#scope-and-wording) should travel with the result when the register is updated. None of them is a gap.

## Pins

| study | SHA-256 | use here |
|---|---|---|
| [PR65](../../reconstruction/free-preparation.md) | `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e` | every numbered step |
| [F6](../../ising-selection.md) | `862b29d01161bacc040b7ee8fcf44d3f630c5820cbec8a8878bf18b03f57aa59` | F6.1 steps 2–4 rechecked |
| [F7](../../ising-punctures.md) | `412226699f524a36c5cc0a677377142752b96d063002abae895834b176807594` | F7.1 steps 1–2 rechecked |
| [PR43](../../reconstruction/annular-preparation.md) | `7b9d1820b59e5f59bcc58b9ddcc4c8bd7c2c801a89da2fc65cc5234631c06414` | §§3–4, every use of (6) and of the crossing input |
| [PR11](../../reconstruction/windows.md) | `5c96d3f27bae0f52bda007e271e8408a5a4fe8b7fa78f28ac894fa06a14de9fa` | W2, W3 as invoked by PR43.4 |
| [PR52](../../reconstruction/group-transport.md) | `bc6e560e8cd662f94052f56c65ca74dc652e577b079aa137d4b53eb95b5a7675` | §§1–3, joined implication |
| [PR54](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` | §§2–3, joined implication |
| [PR55](../../reconstruction/twisted-descent.md) | `ff345877f1ef8df53890c2cb55e9b3e6c668865e97705cfe663957b90ed0c3ff` | §§2–3, joined implication |
| [PR44](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` | §3, interface |
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` | §§2–3, interface |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` | V2, V5 |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` | M2 |
| [F11](../../cube-rings.md) | `df7d281fa8f07c6ea81598c679f9e15ee8c0b05eec53777a02b5f48c209fb658` | signed cycles |
| [F23](../../faithful-spins.md) | `0d04215a57f9a1df6a5545c35f6f5e73558c1efb5b2e6104ca2a4347d4e1da74` | F23.1 against F23.2 |
| [L83](../../local-time-limit.md) | `eed15b319b60225917cfe12bb85410d4e43a7725e1b0ff78841200fea9cc0a51` | §§2–3, inputs |
| [A58](../../spatial-lift.md) | `2890e961cee7c026631eebf230ea13694607fe03d6da59d5ccc9d0f9234eedc9` | §2, inputs |

The other studies keep the verdicts of their own reviews. I did not referee them again beyond the column on the right.

## PR65.1

- **⟨1⟩1.** With $G_{jk}=\tfrac i2\operatorname{Tr}\rho[c_j,c_k]$ the second moments are $\delta_{jk}-iG_{jk}$. They are the Gram matrix of the $c_j$, so $1-iG\ge0$. Realness of $G$ makes the spectrum of $iG$ symmetric, hence $\|G\|\le1$. Ordered monomials span the algebra, odd ones included, and the odd moments vanish by definition. The density is therefore fixed on all matrices. The restriction is used only on an even sublist that generates a matrix factor.
- **⟨1⟩2.** $\sqrt{1+G^2}$ is real symmetric and commutes with $G$, so $\widehat G$ is real skew with square $-1$. On $4a$ Majoranas the $2a$ pair involutions have one-dimensional joint eigenspaces. Conjugation by a pair involution kills every monomial containing exactly one member of that pair, which gives Wick's rule. The auxiliary Majoranas $P\otimes d_j$ anticommute with $c_j\otimes1$. The original list therefore generates exactly the first tensor factor and the marginal on that factor is $\rho$. The purification is valid for odd matrices because of this parity factor.
- **⟨1⟩3.** Here $\|G'-H'\|_2^2=4\sum_j(1-G'_{2j-1,2j})$, so the union bound gives a failure probability of at most $\|G'-H'\|_2^2/8$. The all-plus projection has rank one, also when the real change of basis has determinant $-1$. The failure probability is thus $1-|\langle\psi,\phi\rangle|^2$, and $2\sqrt{\,\cdot\,}$ gives $\|G'-H'\|_2/\sqrt2$.
- **⟨1⟩4.** The identity $A-B=X\sqrt A+\sqrt B\,X$ and cyclicity give $\operatorname{Tr}|X|(\sqrt A+\sqrt B)$. On an eigenvector of $X$ with eigenvalue $x$ the two nonnegative expectations differ by $x$, so their sum is at least $|x|$.
- **⟨1⟩QED.** The two pieces are each at most $4\|G-H\|_1$, using $\|G-H\|\le2$ and $\|G^2-H^2\|_1\le2\|G-H\|_1$. The total of $8\|G-H\|_1$ under step 3 gives exactly the constant in (1).

## PR65.2

- **⟨1⟩1. Chart.** Translation invariance of the periodic spin sum puts the first site of $J$ at the start of the Jordan–Wigner order. The first $2k$ Majoranas are then local and generate all of $M_{2^k}$. They are the **same** operators in both parity branches. Only the sign in the wrapping bond changes. This is what permits (1) to compare an antiperiodic with a periodic vector on one interval algebra.
- **⟨1⟩1. Sectors.** At periodic spin seam $\varepsilon=-s$ in F6.1 step 2. The even branch is antiperiodic with simple even vacuum, and its top $2\csc(\pi/2n)$ exceeds the odd top $2\cot(\pi/2n)$. The branch is fixed by total spin parity, so $e^{TL_n}$ is diagonal in the union of the two restricted occupation bases. Each such vector has definite total parity, and its odd interval moments vanish.
- **⟨1⟩1. Zero mode.** The $n-1$ positive periodic modes and the plane of the constant and alternating waves exhaust $2n$ real dimensions. A single zero Majorana commutes with the other pair involutions and anticommutes with its own involution and with parity. Hence each choice of positive occupations has exactly one zero sign in the odd sector. The vector is a pure Gaussian vector and no mixture over the zero bit is needed.
- **⟨1⟩2.** From $[H,\gamma(f)]=-2i\,\gamma(f(\cdot+1)-f(\cdot-1))$ a positive $p$ creates energy. The vacuum relation gives $\langle i\gamma(u_p)\gamma(v_p)\rangle=1$, so the entries are $-(2/M)\sin(2\pi ph/M)$. The half-integer sum over $n$ terms gives the cosecant and the integer sum over $n-1$ terms gives the cotangent, both with the factor $1-(-1)^h$ in (3). The sign agrees with the ground energy $-2\csc(\pi/2n)$. A flip costs $2\cdot2\cdot2K/M=8K/M$, and the zero plane costs $2K/M$ for either sign.
- **⟨1⟩3.** $\csc z-\cot z=\tan(z/2)$ with $z=\pi h/M$. The centred points obey $|t_x|\le(K-1)/(2M)$, so the binomial bound $K((K-1)/M)^j$ is right. The factor $1-(-1)^{x-y}$ costs two by the diagonal sign unitary. All Taylor coefficients are nonnegative and $\sum_j a_j2^{1-j}=2$, so $C_1=4$ is admissible. One factor $K/M$ comes from the prefactor $1/M$ and the trace norm, the other from the absent constant term. This cancellation makes the two vacua agree on short intervals. Entrywise bounds alone would lose it.
- **⟨1⟩4.** With $K/M=k/n\le1/2$ the covariance difference is at most $8N_+k/n$ in the antiperiodic branch. In the periodic branch it is at most $4(k/n)^2+2k/n+8N_+k/n$. Both are below $8(1+N_+)k/n$. Apply (1).
- **⟨1⟩5.** The factors $1-2q_p=\tanh(T\epsilon_p/2)$ are nonnegative, so the even event has probability at least $1/2$ and conditioning at most doubles the mean. In the periodic branch the positive occupations are unconditioned by step 1. The sine bound gives $\epsilon_p\ge8\min(p,n-p)/n$. The half-integer grid has two points at each offset $j+\tfrac12$, which sums to $1/\sinh(4T/n)\le n/(4T)$. The integer grid is smaller term by term, and its midpoint occurs once. The bound $n/(2T)$ holds at every $T>0$.
- **⟨1⟩QED.** Convexity and Jensen give $C_2\sqrt{k/n+k/(2T)}$. For $k/n>1/2$ the trivial bound two suffices. Heat and ground factor over layers before restriction, and a tensor telescope in trace norm covers measurements that entangle the layers. The comparison $\min(n,r_cT)\ge\min(1,r_c)\min(n,T)$ gives the stated prefactor for PR43.3 (6). Reading off the constants gives $C=4\sqrt3$, which nothing below uses.

## PR65.3

- **⟨1⟩1.** PR43.4 step 4 needs the comparison on the periodic **full** spin heat, both parities, for effects on windows of $\epsilon n$ sites, with size first and $\epsilon$ second. This is exactly what (2) gives at $T=yn$. The size and aspect bookkeeping is right. PR43.4 writes $T=n$ on a ring of $n$ sites, and the same statement on the source ring of $20n$ sites reads $T=20n$.
- **⟨1⟩2.** I searched §§3–4 of PR43 and followed every use of (6).
  - PR43.4 step 1 uses F11 and F7.1. Step 2 uses the finite transfer, positivity of the two-by-two weights and the interpolation of W1 step 3. Step 3 uses (8), L78 and L83. None of them uses (6) or a crossing.
  - Step 4 is the only use of (6). It excludes a nontrivial stationary projection by its representatives in arbitrarily short arcs. Those representatives are arbitrary spin matrices, so the odd matrices in (2) are needed, and they are covered.
  - The seam lies outside the chart. The signs and repeated cycles enter only through step 1 and through $U_d$ commuting with the transfer. The seams need no separate version of (2).
  - The passage from (7) to (4) is valid. The left side of (4) is monotone in $\delta$. A positive limit gives effects on an increasing sequence of even sizes, and zero at the other sizes completes the sequence for (7).
- **⟨1⟩3.** In PR52.3 the crossing input enters at step 4 alone. Steps 1–3 and 5 use the finite modes and the penalty. Step 6 uses PR1, PR5 and PR12, with no crossing. The graded effect is compressed by $J$ on at most one extra site and keeps its vacuum probability. A fixed band eventually has no penalty site, since one such site costs at least $n$. V2 and M2 use the heat bound at half the time, from PR43.4 step 1.
- **⟨1⟩4.** PR54 has no crossing input. PR54.3 step 2 uses the length-independent order bound PR54 (3) on every target effect. The associator enters only through the tensorator, so (2) is not needed again on the twisted chain. PR55.2 step 3 reaches every nontrivial unitary pointed category. The Morita clause uses PR44.3 for a **supplied** context.
- **⟨1⟩QED.** PR1 §2 applies to the actual target word and height algebras. The charges follow from PR52.1 and PR1 (7), neither of which used a crossing.

## Dependencies after the replacement

| input | status |
|---|---|
| A44 (R) at $d=\sqrt2$, A49.2, Evans Lemma 8.1(2), A83 and A84 estimates | **removed** for PR43.3 (6) on even rings, PR43.4, PR52.3 and PR55.2–3 |
| F6.1, F7.1, F11.1–2 | kept. These are finite identities and sine bounds. F7.1 does not use the refinement of F7.2–3. |
| F23.1 | kept, steps 1–2 only. They are finite representation theory with W61.1, W66 §1 and L3 §2. |
| F23.2 | **not used.** F15–F18 and F20, hence the chiral and duality inputs, enter only there. The blanket “Uses F15–16 inputs” in the F23 register row belongs to F23.2. |
| L60, L78, L83, A58 §2, W2–W3, A54.2 | kept. Several headers quote the uniform-cup hypotheses. The cited steps use only the ordered extraction, finite duality, locality and positive energy. PR43.4 step 4 replaces the finite word commutant by the tensor commutant. |
| PR1 §2 and its inputs | kept, including its index, complete-rationality and modular-reflection theorems. PR65 removes one analytic input. It does not make the reconstruction free of external theorems. |

## Scope and wording

1. **Even rings.** PR43.3 prints (6) for a ring of $n$ sites with no parity condition. PR65.2 covers even $n\ge4$, the range of F6.1 and F7.1. All uses in PR43.4, PR52 and PR55 are even, including the rings of $20n$ and $2k$ sites. The register should say “even $n\ge4$” and leave the crossing input attached to PR43.3 at odd sizes.
2. **No rate on fixed arcs.** The square-root rate in (2) is for windows on the periodic ring. Statement (4) comes from compactness and gives no rate for fixed arcs or twisted seams. Unequal rates are covered by (2) but not by §3.
3. **What is not freed.** The general shell criterion PR43.1–2 is unaffected. Crossing inputs at other loop values remain, in particular for the Fibonacci layers of PR57. The separate spin layer PR57.3 applies PR43.3 on $2n$ spins, so (2) also covers that use. PR65 does not claim this and it needs its own register note. I did not audit other uses of the binary crossing input, such as A39.
4. **Earlier verdicts.** The reviews of PR43, PR52 and PR55, and item F1 of the [descent cross-check](descent-cross-check.md), name the crossing input. Their numbered arguments stand. With PR65 that hypothesis can be dropped from PR52.3 and PR55.2–3, and from PR43.4 on its printed even schedule. The input lists of those three studies still name it.

## Diagnostics

These are small exact checks and no part of the argument.

- Single-layer periodic spin rings with $n=4,6,8$ were diagonalised directly. The even ground covariance and the lowest odd covariance, with its zero plane, agree with (3) to $10^{-14}$. The ratio of the left side of (2) to $\sqrt{k/\min(n,T)}$ stayed below $0.40$ for all $k$ at nine choices of $T$, some coinciding at $n=4$ and $8$.
- Two layers at unequal rates with $n=4,6$ gave ratios below $0.25$ on the joint interval algebra.
- On 1500 random pairs of Gaussian densities with six Majoranas, the left side of (1) was at most $0.42$ of the right. Random pure pairs stayed within the bound of step 3.
- The exact mean occupation, conditioned on parity, was at most $0.25\cdot n/(2T)$ for $n$ up to $1000$. The trace norm in step 3 was at most $2(K/M)^2$ at $n=16,64,200$.

I did not run the repository test suite. PR65 adds no test.
