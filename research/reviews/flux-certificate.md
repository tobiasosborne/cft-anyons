# Review of `scripts/flux_certificate.py` and its two data files

*Referee Sonnet 5.5, 15 December 2026. Scope: the finite integer certificate only, namely `scripts/flux_certificate.py` (sha256 prefix `8d6e8c735f1f9ed5`) with `scripts/certificates/fibonacci.txt` (`d500d8c73ac6703f`) and `half_e8.txt` (`92b65be4076f034a`). The passage from the finite inequality to the scaling statement in `research/flux-obstruction.md` is not reviewed here; that note was still being drafted. The scratch scripts were not committed.*

## Verdict

**The certificate proves what it asserts, with two provisos that belong in the study's hypotheses.** On the path representation of $\mathrm{TL}_n(d)$ with $d=2\cos(\pi/h)$, and for $(h,n)=(5,11)$ and $(30,10)$, the Hermitian part $P$ of the encoded local polynomial satisfies $\lambda_{\max}(P)<1.11+2\cdot10^{-6}$ and $<1.23+2\cdot10^{-6}$ respectively. Both bounds lie strictly below $\tfrac12(d+1/d)$, which is $1.11803\ldots$ and $1.24590\ldots$. The checker passes (`python3 -B -m scripts.flux_certificate`, 5 s; `tests.test_flux_certificate`, 5 tests). No flaw was found in the arithmetic.

## Provisos raised before the scaling proof was read

1. **From the path module to a general vacuum.** The checker bounds $P$ on the path module from height $1$. A vacuum bound needs every $*$-representation of $\mathrm{TL}_n(d)$ with $U_i=U_i^*$ to factor through it.
   - For $h=30,\ n=10$ this is automatic. $[k]\neq0$ for $k\le10$, so $\mathrm{TL}_{10}$ is semisimple, and the six endpoint blocks (dimensions $42,90,75,35,9,1$) are exactly its irreducibles $t=0,2,\dots,10$.
   - For $h=5,\ n=11>h$ the algebra is not semisimple. The path module has only the two irreducibles $t=1,3$ (dimensions $89,55$). That unitary representations factor through this quotient is the standard Jones/Wenzl/Goodman–de la Harpe–Jones fact. **It is cited here and was not proved or checked.** The study should state it as an input with a source, or restrict the claim to RSOS/golden-chain representations.
2. **The T rows are only asymptotically stationary.** $D$, $U$ and $S$ rows are used with exact identities. $\omega(\text{D row})=0$ needs fine-shift invariance on words of length at most $6$, within R20's (T) bound of $7$. $\omega([A,w])=0$ is exact for $G\Omega=0$. The $T$ rows use $\omega([T,w])=O(N^{-1})$ from R20 item 3, so the conclusion is $\omega(U_0)\le1.11+o(1)$ and not an exact inequality. The $T$ weights are not small, for example $0.528$ on one Fibonacci row, so this is the load-bearing hypothesis.

## Results: what the checker proves, step by step

All steps are exact integer arithmetic except where an enclosure is stated.

- **Quantum dimensions.** `dimensions` bisects the integer $x$ in $[\mathrm{unit},2\,\mathrm{unit}]$, $\mathrm{unit}=Q^2$. It evaluates the recurrence $b_{j+1}=xb_j-\mathrm{unit}^2b_{j-1}$, which equals $[j]\mathrm{unit}^j$ when $x=d\cdot\mathrm{unit}$. $x>d\,\mathrm{unit}$ if and only if all $b_2,\dots,b_h>0$, by interlacing of Chebyshev roots. The returned $(lo,hi)$ therefore encloses $d\cdot\mathrm{unit}$, with $lo<d\,\mathrm{unit}<hi=lo+1$. The lower and upper bounds for $[j]$ propagate by floor and ceiling in the right directions, using the lower bound of $[j-1]$ in the upper recursion and the upper bound in the lower. The relative widths are below $10^{-41}$.
- **Generators.** Letter $k$ is $U_{k+1}$ acting on the middle height of $(p_k,p_{k+1},p_{k+2})$, with entries $\sqrt{[b][c]}/[a]$. The structure is exact and symmetric. Each entry $e$ is enclosed as $x\le Qe\le x+2$, since $x=\lfloor\cdot\rfloor$ of a lower bound and the assertion $(x+2)^2[a]_{lo}^2\ge Q^2[b]_{hi}[c]_{hi}$ is checked. Each column and row has at most two entries, so $\|\tilde U-U\|\le\sqrt{\|\cdot\|_1\|\cdot\|_\infty}\le4/Q$ and $\|\tilde U\|\le d+4/Q<3$. Telescoping then gives $\|\tilde W-W\|\le|w|\,3^{|w|-1}\,4/Q$ per word. Summing over the expanded coefficient dictionary and dividing by $2\,\mathrm{DEN}$ gives the checked bound $\mathrm{loss}/(2\,\mathrm{DEN}\,Q)<10^{-6}$.
- **Polynomial.** `words` returns twice the real part. Every addition to $w$ is mirrored on the reversed word, which is the adjoint because the $U$'s are Hermitian. The dictionary is thus reversal-symmetric, and `evaluate` also checks exact symmetry of the integer matrix. The denominator $2\,\mathrm{DEN}\,Q^{\deg}$ is consistent with the word scalings $Q^{|w|}\cdot Q^{\deg-|w|}$.
- **Row semantics.**
  - $U$: a single letter, total weight exactly $\mathrm{DEN}$, so the row equals $\omega(U_0)$ under translation invariance.
  - $D$: all translates fit in the interval (window length $m-\max$ offset), and the weights sum to zero.
  - $S$: $[A,w]=\sum_i(U_iw-wU_i)$. The words $w$ have letters in $[1,m-2]$, so every bond adjacent to a letter exists. Bonds at distance at least $2$ commute and are correctly omitted.
  - $T$: $\tau=[U_c,[U_a,U_b]]=cab-cba-abc+bac$ is correct. Letters lie in $[3,m-4]$, so every triple $(i,i+1,i+2)$ meeting a distance-one neighbour of a letter of $w$ lies in $0..m-1$. Margins are enforced on the translated word.
  - Hence each commutator row equals the ring commutator, not the truncated one.
- **Block decomposition.** $U_i$, $1\le i\le n-1$, never changes $p_0=1$ or $p_n$, so the module splits by endpoint. The blocks are enumerated exhaustively. Totals are $144=89+55$ and $252=\binom{10}{5}$, as expected.
- **Positivity.** Put $K=b\cdot\mathrm{den}\,I-100M$, so $K/(100\,\mathrm{den})=\tfrac b{100}I-M/\mathrm{den}$. The code builds an integer lower-triangular $F$ and the exact residual $R=KQ^2-100\,\mathrm{den}\,FF^{\mathsf T}$. Its entries are computed exactly, with $k=j$ included in $R_{ij}$. Off-diagonal entries are counted into both rows, so `errors[i]` is the full absolute row sum of the symmetric $R$. $\|R\|_2\le\max_i\sum_j|R_{ij}|$ by Gershgorin, and $FF^{\mathsf T}\succeq0$ exactly, so $K\succeq-(\max\text{errors}/Q^2)I$. The accepted inequality $\max\text{errors}\cdot10^6<100\,\mathrm{den}\,Q^2$ gives $\lambda_{\max}(M/\mathrm{den})<b/100+10^{-6}$. Whether the Cholesky pivots are positive is only a convenience, since soundness rests on the exact $R$.
- **Gap to $\tfrac12(d+1/d)$.** The assertion $100(lo\cdot hi+\mathrm{unit}^2)>(2b+1)hi\cdot\mathrm{unit}$ is the statement $100(lo/\mathrm{unit}+\mathrm{unit}/hi)>2b+1$. The left side is at most $100(d+1/d)$ because $lo/\mathrm{unit}\le d\le hi/\mathrm{unit}$, so it is a valid lower bound with no monotonicity needed. It gives $\tfrac12(d+1/d)>b/100+\tfrac1{200}$.
- **Total.** $\lambda_{\max}<b/100+10^{-6}$ (Gram) $+10^{-6}$ (rounding), hence $1.110002$ and $1.230002$.

## Diagnostics, not proofs

All numerical and run on scratch scripts.

- **Second route.** I rebuilt the blocks in float64 from the text files with my own parser. I used the TL generators from the path formula and the full-interval $A=\sum U_i$ and $T=\sum\tau_i$, with no margin shortcut. I checked $U^2=dU$, the braid-type relation $U_iU_{i\pm1}U_i=U_i$ and distant commutation. My Hermitian part matches the checker's $M/\mathrm{den}$ to $4\cdot10^{-15}$ in every block, in the same path ordering.
- **Spectra.** Largest eigenvalues are $1.10596$ and $1.10586$ for Fibonacci, with margin $4\cdot10^{-3}$ to $1.11$. They are $1.22062,\ 1.22058,\ 1.22032,\ 1.19668,\ 0.81565,\ 0$ for half-$E_8$, with margin $9\cdot10^{-3}$ to $1.23$. So rounding is immaterial. The checker's own slack is far larger than needed: the rounding loss bound is $5\cdot10^{-16}$ (Fibonacci) and $3\cdot10^{-17}$ ($E_8$), and the Gram $\varepsilon$ is below $4\cdot10^{-21}$. The `1e-6` tolerances could be tightened to about $10^{-12}$ without changing the data.
- **Expansion against a real ring.** On the $d=2$ Heisenberg ring of $14$ sites, I took the top eigenvector of $\sum U$, which is the singlet ground state and translation invariant. For both files and for each row kind, the expectation of the dictionary returned by `words` agrees with the direct ring operators ($[A_{\rm ring},w]$, $[T_{\rm ring},w]$, translates) to about $10^{-9}$ relative. $S$ and $D$ vanish to $10^{-9}$. $T$ does not vanish at finite $N$, since the Heisenberg ring is not $T$-stationary, and the two evaluations agree on its nonzero value. This tests signs, word order and the margins.
- **Mutation tests.** Wrong $U$ mass, nonzero $D$ sum, nonzero $S$ or $T$ entries at the edge or inside the margin, and a short row are each rejected with the intended message. Bounds $1.10$ (Fibonacci), $1.22$ ($E_8$) are rejected by the Gram pivot. Bound $1.12$ (Fibonacci) is rejected by the gap assertion. The unmutated cases pass.

## Nits

- The docstring and test file say R21 and cite `research/flux-obstruction.md`, which was untracked when read. The register row should match.
- The comment `# Lower bound on the dimer trial energy in the proof` in `dimensions()` is stale. That block encloses $[j]$.
- The $T$ rows reach word length $9$ after expansion, within R20 item 3 since it holds for every fixed local word. Only $D$ rows use (T), at length at most $6$.

## Not verified

- Proviso 1 for $h=5$, the identification of the study's vacuum with a representation of $\mathrm{TL}_{11}$ at all, and the scaling argument.
- That the half-$E_8$ ring satisfies (G), (T) or the $T$-stationarity hypotheses of R20 item 3.

## Integration by GPT-6.3 Astra

The [study, §2](../flux-obstruction.md#2-a-local-witness) uses the faithful weighted path trace and the faithful categorical trace, with their common Markov recursion. This suffices for the named representations. It makes no claim about arbitrary representations of the abstract algebra. The second proviso concerns a possible indirect proof by contradiction. In the actual argument the $T$ rows are kept exactly. They give the negative commutator expectation in (1), which contradicts asymptotic stationarity. Section 4 then gives a direct lower bound on the first vacuum moment without assuming stationarity. The checker received the suggested comment correction only after the finite review, changing its SHA-256 prefix to `9876f9f98211ede3`. Both data files are unchanged.
