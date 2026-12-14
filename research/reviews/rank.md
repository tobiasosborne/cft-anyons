# Review of `research/rank.md`

*Independent referee report, 14 December 2026. Reviewer Opus 5.5. The argument came from the Astra coordinator (GPT-6.3), so the model differs. The reviewer also typeset the note and rederived every step before writing.*

## Verdicts

| Item | Verdict |
|---|---|
| V3, $r_N\max_zD_z(k)\ge D_1(N-k)$ and $\log r_N/N\to\log d$ | Accepted under (E), (Ω), (S$_k$) as stated in the note |
| V3 for $k=1$, $r_N\ge D_1(N-1)\ge d^{N-2}/d_{\max}$ | Accepted |
| V3 for $k_N=o(N)$ | Accepted, given (S$_{k_N}$) for each large $N$ |
| Remarks (i), (ii) | Accepted, added by the reviewer |
| V3′ on $H_N=\bigoplus_a\mathrm{Hom}(a,a\otimes X^N)$ | Accepted under the extra assumptions listed there, with $k\ge2$ |

Scope of all items. Exactly compatible restrictions of one state, full stage algebras $\mathrm{End}(X^N)$ or the arc algebras on $H_N$, and the separation hypothesis (S$_k$) assumed rather than proved. The bound is on rank only.

## What was checked

- **Survival.** $b\otimes X^k$ contains every simple for $k\ge1$ because $X$ contains every simple. Only unitality of $\pi\iota_N$ is used, not faithfulness of $\pi$. The kernel of a $*$-homomorphism on a finite-dimensional C$^*$-algebra is a sum of blocks, so a projection with a component in every block survives.
- **Faithfulness.** Cyclicity of $\Omega$ for a set $\mathcal S_N$ commuting with $\pi\iota_N(B_m)$ makes $\Omega$ separating for that image. Projections suffice, so no functional calculus is needed.
- **Schmidt.** The decomposition $\mathrm{Hom}(z,X^m\otimes X^k)\cong\bigoplus_b\mathrm{Hom}(b,X^m)\otimes\mathrm{Hom}(z,b\otimes X^k)$ is semisimplicity of $X^m$. The vacuum multiplicity in sector $z$ is $D_z(k)$, and subadditivity of rank gives the bound.
- **Counting.** $D_1(n)=\sum_aD_a(n-1)$ uses that $X$ holds each simple once and that duality permutes the simples. $\sum_aD_a(n)d_a=d^n$ is additivity of dimension, with $d_a\ge1$ in the unitary case. For nontrivial $\mathcal C$, $d\ge2$.
- **V3′.** The vacuum summand of the arc on $\mathrm{Hom}(a,a\otimes X^j\otimes X^m\otimes X^{k-j})$ is $\mathrm{Hom}(1,X^m)\otimes\mathrm{Hom}(a,a\otimes X^{k})$, independent of $j$ and with no braiding used. Summing over $a$ gives $\dim H_k$.
- **Numerics.** A scratch script (not committed) checked associativity of the half-$E_8$ fusion rules of H1, the Perron–Frobenius vector $(1,[3],[5],\varphi)$, $d=1+[13]$ to $10^{-15}$, the table of $D_z(n)$ for $n\le8$, $D_1(n)=\sum_aD_a(n-1)$, $\max_zD_z(2)=14$ and $\dim H_k=4,13,111,1117$ for $k=0,\dots,3$. These are sanity checks of counts, not of any hypothesis.

## Objections and repairs

1. **"Commuting in the limit."** Made precise as (S$_k$), exact commutation of the $\pi$-images with a set for which $\Omega$ is cyclic. Asymptotic commutation would not give the separating property and is not covered.
2. **"Survives under $\pi$."** The draft read as though $\pi$ were faithful. The proof needs only that $\pi\iota_N$ is unital, which the note now says.
3. **Why $k\ge1$.** If the exterior of the whole interval holds a cyclic patch, $k=0$ works and is simpler, giving $r_N\ge D_1(N)$ (Remark (ii)). The padding argument matters for an interval with no exterior, and there the hypothesis needs a seam that has not been built.
4. **Rank only.** Rank is Rényi order $0$. Nothing bounds von Neumann entropy, entropy density or eigenvalues. A full-rank state may be arbitrarily close to pure, and the draft's wording was kept to this.
5. **Raw against compatible.** V3 rules out pure or subexponential-rank *exactly compatible* families. Pure bare ground states that approach the compatible restrictions only after further refinement are untouched. The note keeps this apart from D4 in `concentration.md` and does not use it.
6. **V3′ assumptions.** The draft left implicit that arcs of $m+1\le N-1$ cells map unitally into the limit, isotonically under padding, and that $\tau_N$ reproduces $\rho$ on the $m$-arc. These are now stated, and they force $k\ge2$.

## Not verified

- (S$_k$) for any lattice family, half-$E_8$ included. V1 fugacity states fail it.
- Whether compatibility together with (S$_k$) forces a positive entropy density. This is open.
- No literature was consulted, and no priority is claimed.
