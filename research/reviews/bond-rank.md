# Review of `research/bond-rank.md`

*Independent referee report, 14 December 2026. Reviewer Opus 5.5. The argument came from the Astra coordinator (GPT-6.3), so the model differs. The reviewer also wrote the note, and rederived every step by hand from [virasoro.md](../virasoro.md) §5, [vacuum-bond.md](../vacuum-bond.md) and [half-e8.md](../half-e8.md). Nothing in `archive/` was used.*

## Verdicts

| Item | Verdict |
|---|---|
| R7, a common zero vector under (Q), for all $N\ge4$ and inhomogeneous bonds | Accepted |
| R7, quantitative bound $d\ge2^{1-N}\dim\mathcal H_N$ | Accepted. Telescoping checked |
| R7′, the weighted condition for all endpoint pairs | Accepted as an **equivalent** reformulation, not a strengthening |
| R7″, annihilation of modes and $c^\pm=0$ | Accepted, conditional on R1's hypotheses exactly as in R6 §3 |
| Remark, $d\ge Z_{C_N}(-p)\,d(\varnothing)$ | Accepted as a remark. Not needed for R7 |

## What was checked

- **Support.** $T\mapsto T_j$ is a unital $*$-homomorphism, so it commutes with functional calculus. The support of $e_j$ is $P_j=(P^{(j)})_j$, and $\ker\sum e_j=\bigcap\ker P_j$ because each $e_j\ge0$.
- **Block action.** $1_a\otimes P$ on $\mathrm{Hom}(c,a\otimes X^{\otimes2})$ is $\bigoplus_b1\otimes P_b$ under $g\otimes u\mapsto(1_a\otimes u)g$, with multiplicity $N_{ab}^c$. A weighted mean of ratios each at most $\frac14$ is at most $\frac14$.
- **Cyclic boundary labels.** I tried to break Step 1 at the seam and at small $N$. All label positions are cyclic, so the seam is not special. For $N=4$ bond $j+2$ shares **both** outer labels $a_j,a_{j+2}$ with bond $j$. Both are parameters and neither is changed, so $R_{ac}\cong\mathrm{Hom}(a,c\otimes X^{\otimes2})$ and $P_{j+2}$ acts there as $1_c\otimes P^{(j+2)}$. The decomposition holds. For $N=3$ bond $j+2=j-1$ is a neighbour and the argument does not apply. The note assumes $N\ge4$.
- **Endpoints other than the unit.** The condition is needed for every pair $(a,c)$ with $a\ne1$, which is where a cyclic space differs from an open chain pinned at $a_0=1$. Under (Q) every such ratio is at most $\frac14$, so nothing breaks.
- **Inhomogeneous bonds.** Step 1 is per bond and Step 2 never compares two bonds. Different $h^{(j)}$ with possibly different supports change nothing. Different thresholds $p_j$ would give the inhomogeneous Shearer polynomial. That is not stated.
- **Recursion.** $g_l=\frac{l+2}{2(l+1)}$ solves $g_l=1-\frac1{4g_{l-1}}$ with $g_1=\frac34$. The map $g\mapsto1-\frac1{4g}$ is increasing, so the lower bounds propagate. $\prod_{k\le l}g_k=(l+2)2^{-l-1}$. At the closure $g_{N-1}g_{N-2}=\frac{N+1}{4(N-1)}$, so the factor is $\frac2{N+1}$ and the product is $2^{1-N}$. This equals $Z_{C_N}(-\frac14)$, as it should.
- **The segment claim** was checked for both ends and for $l=1,2$, where $T=\varnothing$. For $l\le N-1$ the outer neighbour of an end bond is not in the segment.
- **Half-$E_8$.** $(1+x)^2(1+t)^2=(2+3x+y)(2+3t)=4+9x+14y+6t$ by hand, and by script. The floors of $D/4$ are $(1,2,3,1)$. The cup projector has rank $1$ in the unit block and passes. $1-p$ has rank $3$ there and fails. $\dim\mathcal H_4=11519$ agrees with the R6 review.

## Objections and repairs

1. **The coordinator's "sharper version".** It asks for a weighted fraction of at most $\frac14$ for all $(a,c)$. With $a=1$ that is (Q) itself, so the two are equivalent. The note states R7′ as an equivalence. A genuinely weaker hypothesis would restrict to the pairs $(a,c)$ for which $K^{ac}_T\ne0$. That depends on the other bonds and was not pursued.
2. **Ring closure.** The brief closes by building $\{2,\dots,N-2\}$ and then adjoining $1$ and $N-1$. The note uses the equivalent and slightly shorter order $\{1,\dots,N-1\}$ and then $N$, with $T=\{2,\dots,N-2\}$. Both give the same bound.
3. **Wording of Step 2.** "$P_j$ maps $\ker S$ into $\ker T$" is true but not what is needed. What is needed is $\dim P_jK(S)\le\dim P_jK(T)$ from $K(S)\subseteq K(T)$, together with commutation for the bound on $K(T)$.
4. **Mode corollary.** R7″ is stated with the norm limit and unit $\Omega$ of B3, matching the committed text of R6 §3. The R6 review notes that weak convergence suffices. That applies here unchanged and is not restated.
5. **References.** [AKS] and [SMLM] were checked in the arXiv PDFs: Theorem 14 (p. 8), Lemma 15 (p. 9), Lemma 11 (p. 7) and Theorem 1 (p. 2). Both define independence through disjoint qudits of a tensor product. The path space is a direct sum over labels, so these theorems are **not** applied as black boxes. Step 1 supplies the one inequality the induction uses. This is weaker than AKS's R-independence, which is an equality of conditional relative dimensions. The note says so.

## Real limitations

- The criterion is sufficient only. Its threshold $\frac14$ is the uniform-in-$N$ Shearer point of the cycle. It is not shown to be sharp for categorical bonds. The classical bit example that saturates $2^{1-N}$ was not embedded in a path space.
- It excludes ground-state vacua for a **small** positive bond. Physically interesting seeds, such as the negative cup $-p$ or bonds with rank $\ge D_b/4$ in some block, are untouched.
- As with R6, $c=0$ follows only when the vacuum is a limit of exact ground vectors through the isometries of (V). Regulators, mode-dependent coefficients, approximate ground states, other representations, central lifts and other sites are not excluded.
- No numerical programme was run. The only computation is the ring and $\mathrm{Tr}\,M^N$ check in a scratch script that is not committed.
