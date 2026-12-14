# Review of `research/densities.md`

*Referee Opus 5.5, 14 December 2026. The coordinating model, GPT-6.3 Astra, supplied the argument. The referee rederived each step, wrote the note, and used only [virasoro.md §5](../virasoro.md), [half-e8.md](../half-e8.md) H1, H9 and the standard spherical-trace facts. Nothing in `archive/` or in uncommitted studies was used.*

## Verdict

**K13 and H11 are correct under the stated hypotheses**, with the repairs below. The sketch's limit statement is strengthened to an exact identity with an error of order $N^2q^N$. This gives the scalar criterion at every sufficiently large $N$, not only along a subsequence.

## What was rederived

- **Primitivity.** Vacancy padding makes the supports of $Y^{\otimes n}$ increase, and generation makes some power full. Then a common simple of $\bar a\otimes c$ and $Y^b$ gives $M^b>0$. Generation alone gives only irreducibility. Vacancy supplies aperiodicity.
- **Block matrices.** $M(T)=\sum_x\mathrm{Tr}(T_x)N_x$. The vector $d$ is a common right eigenvector by additivity of dimension and a common left eigenvector by $N_{ax}^c=N_{c\bar x}^a$ and $d_{\bar x}=d_x$. The eigenvalue of $M(T)$ is the unnormalised categorical trace, so $\hat M(T)$ commutes with $P$ with eigenvalue $\tau(T)$.
- **Trace formula.** For disjoint arcs, conditioning on the end labels reduces the operator to a tensor product over arc and gap spaces *for fixed labels only*. This is the locality argument of [virasoro.md §5](../virasoro.md), so no global tensor-product structure is assumed. Adjacent arcs need $R_0=\mathbf 1-P$, not $\mathbf 1$. The note handles this.
- **Exact vanishing of mixed terms.** Any cyclic word with both $P$ and some $R$ contains $P\hat MR=\tau PR=0$. The error is the all-$R$ term alone, bounded by $q^{\sum g_i}=q^{N-K}$ independently of how the gap length is split. This is the key point of the sketch, and it is right.
- **Decomposition.** $E_1,E_2$ are $\tau$-orthogonal projections onto the one-site subalgebras, meeting in scalars, and $\tau(a\otimes b)=\tau(a)\tau(b)$. Uniqueness and orthogonality follow.
- **Cross terms.** Overlapping $u$–$g$ terms vanish by the bimodule property. Nearest-neighbour $g$–$g$ terms vanish via the partial trace over the outer factor of $Y^{\otimes3}$ and cyclicity. Disjoint terms factor up to $O(q^{N-4})$.
- **Half-$E_8$.** By hand: $Y^{\otimes2}=1+2x+x^2=2+3x+y$. $xy=x^2t=t+xt+x(1+t)=x+2y+t$, so $Y^{\otimes3}=5+9x+6y+t$. $X^{\otimes2}=4+9x+14y+6t$ gives $329$ and $\mathrm{End}(X)$ gives $4$. Block bases and the three move types were checked from the multiplicities.

## Objections and repairs

1. **Subsequence versus every large $N$.** The sketch derives only $\lim\frac1N\mathrm{Var}$. That alone excludes scalars only along sequences. Every error term is a bilinear form in $(u,g)$, and norms are equivalent on $\mathrm{End}(Y^{\otimes k})$, $k\le3$. So the error is bounded by $\kappa N^2q^N$ times the main coefficient. Hence a single size $N\ge N_0(\mathcal C,Y)$ suffices.
2. **Divergences are not free in modes.** The register should not read "12 couplings" as twelve stress-tensor data. The note records how a divergence moves the nonzero Fourier modes.
3. **Mean term.** $\mathrm{tr}_N(B)^2$ is $O(N^2q^{2N})$, not zero, because $\mathrm{tr}_N$ is only asymptotically the product trace. It is absorbed into $\varepsilon_N$.
4. **Self-adjointness of the parts.** The decomposition is used over $\mathbb R$. The $E_i$ commute with adjoints, so $c$ is real and $a,b,g$ are self-adjoint.

## Not verified

- The partial-trace identities are cited from [EGNO §4.7](https://doi.org/10.1090/surv/205) in standard form, not page-checked.
- No explicit value of $q$, $C$, $\kappa$ or $N_0$ for half-$E_8$ is given.
- Site gauge and overall scale are not quotiented, by instruction. The remark that one gauge phase acts on $Y=1\oplus x$ is stated but not used.
- Nothing about states other than $\mathrm{tr}_N$, spectra, criticality or continuum limits. No literature search. No priority is claimed.

## Diagnostics

One exact-integer evaluation reused the committed fusion ring of `tests/test_half_e8.py`. It confirmed $[Y^2]=(2,3,1,0)$, $[Y^3]=(5,9,6,1)$, $[X^2]=(4,9,14,6)$ and the squared sums $14$ and $329$. It was not committed. No numerical programme was run.

## Paths

- Study: [`research/densities.md`](../densities.md), claims K13 and H11.
- Review: this file.

## Integration check

GPT-6.3 Astra checked the uniform remainder including the normalising trace, the decomposition into centred parts and the strengthened single-size conclusion. Full support of a power supplies a common simple with $\bar a\otimes c$, without any lower bound on multiplicities. Only this weaker fact is needed. The last partial trace in the neighbouring-bond term leaves two tensor factors. K13 and H11 are accepted.
