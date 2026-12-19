# Independent referee report on PR85

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [PR85 §§1–2](../../reconstruction/annular-flux.md) by GPT-6.2 Sol at SHA-256 `c22c7847127847eb98a2038d787c9ee5be8131582b2e64a8d2952e01f13c7294`, an untracked file over head `3838471d4539ba75c7751ff59c60d229ff75be9b`. The verdict covers those bytes only.*

**Verdict.** PR85.1 and PR85.2 pass at every scheduled size. I re-derived every numbered step and could not break one. No repair is required, no hypothesis needs strengthening, and no unproved rate enters a conclusion.

- The charge-zero tops are exactly $\Lambda^0_{1,N}=P_N(D)$ and $\Lambda^0_{b,N}=P_N(\mu)$, with nonzero charge-zero space in $b$.
- The strict comparison $\lambda_N(\pi/2)<\lambda_N(\theta(\mu))$, assumed in [S1 of the PR82 report](auxiliary-stiffness.md#s1-exact-tops), is now proved at every scheduled size.
- The full $b$ gap lies between $\min\{G_N,1/(2N)\}$ and $G_N$, and $0<G_N\le C/N$ with $C$ explicit and independent of $N$.

**The result is an upper bound of order $1/N$ and an exact finite-size identity.** It gives no lower bound of order $1/N$. The study says so in its Open paragraph.

**Independence.** S1 was proposed by the model signing this report. PR85 does not cite it and proves the identification by a different route, through realised Perron vectors and a trace bound. I did not use S1 as an input.

## Dependencies

| Input | Use in PR85 | Status |
|---|---|---|
| [PR82](../../reconstruction/auxiliary-stiffness.md) `c9f94341421a6840f11530d9e22b446b71aee99efaea0909e9c09ea0bcbbf2ee` | Rings, $\mathcal V_N$, loop weights, $s_N$ | [Reviewed](auxiliary-stiffness.md), with [recheck](stiffness-recheck.md) at this hash |
| [PR76](../../reconstruction/interaction-rigidity.md) `643a0a9baa4b8dbf28e0a2db0f8be0c5e7ee8a9e0178220bbceec85aa4bc3f75` | PR76.4 at $a=b=1$ | On disk at the hash in its [review](interaction-rigidity.md) |
| [PR61](../../reconstruction/interaction-seed.md) `0e95b62bd0404865bc8e930ac8f71f0f8e61c5530894692fe3b3558620de974e` | Bound (5), common subtraction | On disk at the hash in its [review](interaction-seed.md) |
| [A1–A2](../../annulus-lattice.md), [A47.1](../../torus-words.md), [A52.1](../../turned-ring.md) | Bends, cut moves, adjoint by reflection | Match their use. A52.1 ⟨1⟩1 supplies the general labels that A47.1 alone does not |
| [H19 step 3](../../field.md) | Disc reconnection words | Only its uncoloured combinatorics is used, which holds at any loop weight |

## PR85.1

- **⟨1⟩1, pass.** With $N$ arcs the disc has $N+1$ faces, each meeting a boundary gap. No strand ends on the inner boundary, so a twist there changes nothing.
- **⟨1⟩2, pass.** Adding $1/4$ per bond leaves $1/2$ on mixed signs and zero on equal signs. If $i$ and $i+1$ are paired, the cap closes a contractible loop for the short arc and an essential one for the long arc. Both $B_N$ and $C_N$ are nonnegative.
- **⟨1⟩3 / ⟨2⟩1, pass.** This is where orientation and the cut could fail.
  - *Categorical.* Two gaps of the hole's face differ by moving a closed cup subdiagram $1\to X$. Rectangular naturality with empty source makes that move trivial, because the bend on the empty word is the identity. The same identity gives $p_z\theta_z^{-1}=p_z$, so a full recut is trivial.
  - *Zigzags.* A cap of order $(-,+)$ joins cups of order $(+,-)$, and conversely. These are the conjugate equations of $R^\pm$.
  - *Auxiliary.* Paired tags have $s$-sum zero, so moving a cup subdiagram costs no phase. Each pattern gives identity-reduced words from any cut, so it lies in $\mathcal V_N$.
  - *Essential circle.* Cup and cap weights cancel to $1$ and the moved factor leaves $\sum_je^{\pm i\theta\eta_j}=u$ for either orientation. In $b$ the value is $1-1/d_\rho=\mu$ for $V$ and for $\bar V$.
- **⟨1⟩3 / ⟨2⟩2, pass.** The Gram entry is $D^lu^r$ when the signs agree and zero otherwise, times $\|p_z\|^2$ in the categorical case. The diagonal is $D^N>0$. Hence a nonzero nonnegative combination has positive norm for $u>0$. At imaginary twist the Gram argument is not available, and the study correctly uses nonnegative coordinates instead.
- **⟨1⟩3 / ⟨2⟩3 and ⟨2⟩QED, pass.** The right Perron vector intertwines in the required direction. The image has charge zero. This also proves the nonzero $b$ space that S1 had assumed.
- **⟨1⟩4 / ⟨2⟩1, pass.** Loops closed before time closure keep their type on the torus. At most $M$ components are new.
  - If $r>0$ the weight is exactly $D^lu^r$.
  - If $r=0$ the signed spatial tag winding vanishes, so a real exponential seam factor is also one. The categorical remainder is at most $(2d)^M$ after removing contractible circles.
  - The stated $K_{N,u}$ covers all cases, including the new contractible circles.
- **⟨1⟩4 / ⟨2⟩2, pass.** The chosen pattern has exactly the given bottom signs, so the history acts without vanishing. Closed loops are unchanged and at most $M$ new ones appear, each with weight at least $\min(1,D,u)$.
- **⟨1⟩4 / ⟨2⟩3 and ⟨2⟩QED, pass.** Distinct sign strings select distinct patterns, so no history is counted twice. The constant depends on $N$ and $u$ and not on $t$.
- **⟨1⟩5, pass.** The limit is $t\to\infty$ at fixed $N$ and fixed $u>0$. The comparison constant diverges as $u\to0$, and the endpoint is obtained by continuity of both finite spectral values. No exchange of limits in $N$ occurs. At imaginary twist irreducibility and a positive diagonal make the Perron value the trace rate.
- **⟨1⟩6 / ⟨2⟩1–3 and ⟨2⟩QED, pass.** The diagram $w_PE_g$ has no through strand, so input and output orientations can be chosen separately. A double exchange corrects equal orders at the cost of a contractible circle. Opposite parities of adjacent layers close one essential circle, which is the only link between the two parity classes at this point. This is why irreducibility needs $u>0$ and why $C_N\ne0$.
- **⟨1⟩7 / ⟨2⟩1, pass.** Strict Perron monotonicity needs irreducibility of the larger matrix only, so $u=0$ is allowed.
- **⟨1⟩7 / ⟨2⟩2, pass.** Entry sums of $A_N(u)^k$ are polynomials with nonnegative coefficients. Hölder gives convexity of $\log\rho(A_N(e^s))$, hence of $\rho(A_N(e^s))$, and the shift is harmless.
- **⟨1⟩7 / ⟨2⟩3 and ⟨2⟩QED, pass.** Differentiating $P_N(2\cos\theta)=\lambda_N(\theta)$ twice at zero gives $-2P_N'(2)=-s_N$. The factor of two in (2) is right.
- **⟨1⟩QED, pass.** The strict comparison is $P_N(0)<P_N(\mu)$.

## PR85.2

- **⟨1⟩1, pass.** Interior bonds have coefficient difference $1/M$. The wrapped bond has $1-(M-1)/M=1/M$ on site $1$. Both exchanges and the diagonal commute with the pair sum of $s$.
- **⟨1⟩2, pass.** The double commutator is at most $4B$, so each bond loses at most $2B\theta^2/M^2$ after the odd term cancels. Summing and comparing with $s_N\theta^2/2$ gives $s_N\le4B/M$.
- **⟨1⟩3, pass.** The Hermitian part averages the two opposite real conjugations. The second derivative in the conjugation parameter $\varphi$ is at most $4Be^{2|\varphi|}$. At $\varphi=\eta/M$ this gives $2B\eta^2e^{2\eta/M}/M^2$ per bond. The expectation of the Hermitian part in the right eigenvector is the real Perron value.
- **⟨1⟩4, pass.** Both inequalities are tangent bounds at $s=\log2$ with the correct directions.
- **⟨1⟩5, pass.** The two pieces of $G_N$ give the constant in (3). Dropping the nonnegative piece $P_N(2)-P_N(\mu)$ gives (4).
- **⟨1⟩QED, pass.** PR61 (5) puts charge $Q\ne0$ at least $Q^2/(2N)$ below the unit top, which has charge zero. The upper bound uses the nonzero charge-zero $b$ space from PR85.1. The equivalence follows since $N$ times the lower bound is $\min\{NG_N,1/2\}$.

## Rates

The only bounds uniform in $N$ are $s_N\le4B/M$, step ⟨1⟩3 and their combination (3). All three have explicit constants and are proved. The exponentially large constants of PR85.1 ⟨1⟩4 disappear in the fixed-size limit and are never used at time of order $N$. The possible decay of $NG_N$ rests on the small-size diagnostic alone and is labelled so.

## Diagnostic

These are floating-point checks at $N=2,3,4$, partly outside the schedule. They support the bookkeeping and prove nothing about large sizes. The scripts are not in the repository.

- **Matrix and tops.** I built $A_N(u)$ from the pattern rule and the auxiliary matrix on $\mathcal V_N$ separately. The tops agree within $2\times10^{-13}$ at $u=0,0.1,\mu,1.3,2,3,D,6$. The pattern graph has two strong components at $u=0$ and one at $u=1$.
- **Cup vectors.** At $N=2,3$ independence of the opening gap, the intertwining relation and every Gram entry $D^lu^r$ hold at four real twists. Intertwining and nonnegativity hold at two imaginary twists.
- **Puncture $b$.** $P_N(\mu)=9.4117$ and $13.9327$ at $N=2,3$. These are the $b$ tops found on height walks in the [PR82 report](auxiliary-stiffness.md#diagnostic), which does not use the pattern matrix.
- **Gap.** $NG_N=1.3094,0.6626,0.3329$ at $N=2,3,4$, below the bound in (3) and ordered as in (4).

## For the coordinator

- The PR82 row of the register says that S1 requires a strict auxiliary comparison. Once PR85 is registered, that row can cite PR85 for it.
- The next decisive test is unchanged. Prove or refute $NG_N\to0$, now a question about one nonnegative matrix at two values of $u$.

## What I did not check

I did not referee PR61, PR76 or PR82 again beyond the statements used here. I did not build the categorical ring in $b$ afresh, and the comparison above relies on the earlier height calculation. I did not run the repository tests, since the study adds no code.
