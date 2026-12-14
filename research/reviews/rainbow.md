# Review of `research/rainbow.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G2 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [disk.md](../disk.md), [field.md](../field.md) and [insertion.md](../insertion.md). [probe.md](../probe.md) was used only through the statements quoted in field.md. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G2 | **Accepted** as stated in the study, for $\delta\ge1$, positive semidefinite form, $D_1,\dots,D_{r-1}\ne0$, $D_r>0$ and $N\ge r+1$. The half-$E_8$ corollary for $N\ge7$ cells is accepted on the cited H16, H18 and H19 steps. |

## What was checked

- **Sphere convention and seam.** Gram, caps and $f_r$ are all evaluated by planar diagrams on the sphere, so no point of the circle is special. Each $U_i$ is symmetric for the form, the radical is invariant and everything descends to the quotient. Positivity arguments are made in the free coefficient space $F$, so injectivity is never needed.
- **Ground state.** The brief took $\Omega$ as given. In the abstract module one needs that the image of the Perron vector is the top eigenvector. The spectrum of the quotient lies in that of $M$ and a simple root stays at most simple, so this holds. Irreducibility of $M$ on all matchings uses H16 Step 4 and the combinatorial part of H19 Step 3.
- **Nonnegativity.** The closure outside the box is common to all words of $f_r$. A same-side chord of least span is a cap on adjacent ends, and a cap closing against it gives $\tau_D(U_ay)=\delta\tau_D(y)$, so $\tau_D(f_r)=0$. With no same-side chord, noncrossing forces the identity and the closure is the Markov trace $D_r$.
- **Explicit word.** The staircase $X=S_{r-1}\cdots S_1$ with $S_j=U_{j+1}U_{j+3}\cdots U_{2r-j-1}$ sends the adjacent matching to the rainbow by reconnections alone, by induction on $j$. Then $w=XEX^*$ has length $m=r^2$, is self-adjoint and equals $|R\rangle\langle R|$ with no scalar. The closure of $f_r\otimes1$ by the rainbow is the trace, so $wf_rw=D_rw$.
- **Loop count.** Inserting one cap is a saddle and changes the loop number by exactly one, so $m$ letters cost at most $\delta^{-m}$ when $\delta\ge1$.
- **Placement.** The $2r$ points must not cover the circle, so $2N\ge2r+2$. Then exactly $2r+1$ caps touch them and $2N-2r-1\ge1$ are disjoint. Interior and disjoint caps are at least two apart and commute on $F$.
- **Chain of inequalities.** Monotonicity of $x\mapsto\langle x,f_rx\rangle$ on the cone, $\langle u,Wu\rangle\ge\delta^{-m}\|v\|^2$ for $u\ge0$, Cauchy–Schwarz and Jensen were each checked. The factor $e^{2s\rho}$ cancels exactly.

## Corrections to the brief

1. The shuffle expansion is unnecessary. Dropping the two boundary caps and splitting the commuting interior and exterior sums gives the domination directly.
2. Perron uniqueness on the quotient was supplied as above.
3. The word length is $m=r^2$, which the brief left open. At $r=6$ this is $36$, and the optimum $s=36/(13\delta)$ gives a constant near $10^{-114}$.
4. Applying G2 to half-$E_8$ needs the Gram matrix of the disk vectors to be a positive multiple of $\delta^{\ell}$. H16 explicitly avoids the Gram matrix. H19 Step 4 with $T=1$ supplies it.
5. $N=r$ also works with $2r$ in place of $2r+1$. The study states $N\ge r+1$ as briefed.
6. The brief claimed the result for any graph. The study claims it only for realisations whose Gram matrix is proportional to $\delta^\ell$. General trees were not checked here.

## Not checked or not claimed

- Positivity of the form for general $\delta$, and the existence and trace of $f_r$ beyond the standard Wenzl recursion.
- That H18's $f_6$ is the Jones–Wenzl element was taken from field.md and H20's review.
- G2 does not recover H20's bound on a single height path. No low-energy statement follows.

## Diagnostics, not proofs

Exact enumeration on the free module at $\delta=2\cos(\pi/30)$ confirmed the staircase for $r\le8$, and for $r\le4$, $N\le6$ with boxes across the seam it confirmed $wf_rw=D_rw$, that all entries of $\langle P,f_rQ\rangle$ lie in $\{0\}\cup D_r\delta^{\mathbb Z}$, the loop-count inequality and the final bound. Exact weights were $0.28$, $0.022$ and $4.8\times10^{-4}$ at $r=2,3,4$, against bounds $7.5\times10^{-11}$, $3.6\times10^{-25}$ and $6.3\times10^{-47}$.

## Integration check

The coordinator independently checked the placement of the $2r$-point box, the length $r^2$ of the word and the normalisation of the Perron vector before passing to the quotient. The positive cone is used on formal matching coefficients, while Jensen is used in the Hilbert quotient. [H17](../height.md) gives the precise multiple of the Gram matrix. At $r=6$ and $\delta=2\cos(\pi/30)$ the optimised lower bound for the projection is about $9.82\times 10^{-115}$. This is an existence estimate. The recurrence and closure convention are now explicit.
