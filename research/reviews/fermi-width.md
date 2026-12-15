# Review of `research/fermi-width.md`

*Referee Sonnet 5.5, 14 December 2026. The claims of W19′ were supplied by GPT-6.3 Astra. The base lemma W19 is by Fable 5.2. The referee rederived every step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), README.md, the overview, the register, the [review of W18](periodic-bank.md) as a model of form and Fable's report on W19, supplied as a brief. Nothing in `archive/` was used and nothing was delegated. The study [fermi-bank.md](../fermi-bank.md) was still being written and was not read.*

## Verdict

**The two new claims of W19′ are correct and accepted.**

- *Lower bound.* Accepted with no dependence on W19. For even $N$, $M=2N$ and an $N$-dimensional $R$ whose complement holds $m$ orthonormal vectors on arcs of length at most $\sigma\le N$, one has $F\le\exp(-m(8e)^{-2\sigma})$. So a positive limiting fidelity needs $\sigma\ge\log N/(2\log 8e)-O(1)$ when $m\ge N/2$.
- *Upper bound.* Accepted **conditionally on W19**. For $N=4L$, every $s>1$ and every $A>0$ there are three layers of arc unitaries with arcs of $O((\log N)^s)$ cells and norm error $O(N^{-A})$. It uses the exact bank and the weighted block lemma of W19. The Gevrey facts that Fable's report cited without proof are now proved.

The study should not be registered as reviewed until the two W19 results it uses are accepted in their own review. The passages marked *(referee)* are by the writer and have no second reader. They are the norm $|f|_R$ with its consequences, and the sharpness of $\sigma\le N$.

## Conditions

- The lower bound needs a one-particle unitary, consecutive supports without tails and $\sigma\le N$. No covariance or circuit structure is used.
- The upper bound needs the particular cutoff $g\in\mathcal G$, so the exact bank depends on $s$. The constants depend on $s$ and $A$.
- The exponent is not sharp. The two bounds are $\log N$ and $(\log N)^s$ for each $s>1$.

## What was checked

- *Flat function.* The branch of $z^{-p}$ is defined on $|z-x|\le cx$ with $c<1$. The choice of $c$ depends only on $p$. The maximisation and $n^n\le e^nn!$ give $|\rho^{(n)}|\le C_0^n(n!)^s$ uniformly in $x>0$. Smoothness at $0$ follows from the decay of the same bound.
- *Algebra property.* The Leibniz coefficient is $\binom nk^{1-s}$, so the norm is submultiplicative for $s\ge1$.
- *Analytic composition.* The localisation uses $|f|_R\to\sup\|f\|$ as $R\to0$, valid once some $|f|_{R_0}$ is finite. It replaces the multinomial estimate that Astra proposed.
- *Decay.* With $n=\lfloor(R|z|)^{1/s}/e\rfloor$ one has $(n!)^s/(R|z|)^n\le e^{-sn}\le e^{s}e^{-(s/e)(R|z|)^{1/s}}$. This also holds at $n=0$.
- *W19 symbol.* The germs of $a$ and $w_r$ at $0$ and $2\pi$ match. $w_r=-1$ is excluded by the identity and $\sigma_z$ components. The four-fibre image calculation gives $Q\,\mathcal I_N=S_M$.
- *W19 block lemma.* Duhamel, the Schur bound and the separation $d(X,Y)>\lfloor\ell/2\rfloor$ for sites in different arcs and different windows were rederived, including the case of two arcs, where both paths cross a cut. The antiperiodised kernel gives $\|\Theta\|_\nu\le K_\nu$ uniformly in $L$.
- *Block length.* $\ell=2\lceil(A\log N/\mu)^s\rceil$ gives $\nu(\lfloor\ell/2\rfloor)\ge N^A$. A slot image lies in two adjacent arcs, so it has fewer than $4\ell$ cells.
- *Interpolation.* The index set $b+jt$ lies below $\sigma t\le N$. The half angle is at most $\pi(N-t)/(2N)$. The sum of the Lagrange bounds is $(4\sigma)^{\sigma-1}/(\sigma-1)!$. The final constant follows from $(n/e)^n\le n!$ and $4\sigma\le4^\sigma$.
- *Fidelity.* $\mathrm{tr}\,P(1-P_R)=\sum\sin^2\theta_k$ needs $\dim R=\dim S_M=N$.

## Changes to the brief

1. *Range.* The brief asked for $\sigma\le N/2$. The same proof works for all $\sigma\le N$ because $t=\lfloor N/\sigma\rfloor\ge N/(2\sigma)$ holds there. At $\sigma=N+1$ there is an arc vector with $Pu=0$.
2. *Constant.* The floor is explicit, $(8e)^{-2\sigma}$. So $c=\tfrac12$ and $C=2\log(8e)$ in $F\le\exp(-cNe^{-C\sigma})$.
3. *Composition.* A submultiplicative norm replaces the formal Taylor estimate.
4. *Arcs.* "Supported in at most $\sigma$ cyclic sites" is read as an arc of consecutive sites. The interpolation needs a polynomial of degree below $\sigma$.

## Attempts to break it

- *Seam.* An arc through the seam is a translate of an initial arc, and translation commutes with $P$ with the antiperiodic sign included.
- *Exact bank.* $Q$ has product details and $F=1$. It does not contradict the lower bound because its vacant images are not supported on proper arcs.
- *The circuit itself.* It has $\sigma=O((\log N)^s)$, for which $Ne^{-C\sigma}\to0$. The two bounds are consistent.
- *Numerics.* The least eigenvalue on an arc was computed with 80 digits at $N=8,16,32$. It exceeded the floor in every case with $\sigma\le N$ and vanished at $\sigma=N+1$. The node inequality held for all $N\le400$ with $4\mid N$. The symbol with the cutoff at $s=2$ reproduced the fine sea to $3\cdot10^{-15}$.
- *Scattered supports.* $\sigma$ non-consecutive sites break the proof, not necessarily the statement. A Turán or Nazarov inequality for exponential sums may cover them. This was not checked and is not claimed.

## Not checked

- The text of `fermi-bank.md`. Its theorem numbers and conventions must be matched against section 1 of the study, in particular the Fourier sign of $t(z)$ and the name of the weight.
- Fable's §4 remark that no symbol analytic in $\theta$ can be exact. It is neither used nor reproduced here.
- The many-body wedge identities and anything categorical.
- Non-Gaussian circuits, entangled details and supports with tails.
- Whether $O(\log N)$ is attainable.
- The numerical scripts are uncommitted scratch.

## Second reading, Opus 5.5, 15 December 2026

*Read afresh after a reset, from committed text only. Read were AGENTS, the README, the overview, the register, [W19](../fermi-bank.md) with [its review](fermi-bank.md), and this study. No scratch file, no `archive/` and no delegation were used. The reader is a different model from the writer, so the passages marked (referee) above now have a second reader. The reading was not blind, since the first part of this review was read first.*

### Verdict

| Claim | Verdict |
|---|---|
| Part 2, lower bound | **Accepted** as stated, for $1\le\sigma\le N$, with no dependence on W19. |
| Corollary | **Accepted** for one-particle banks whose $N/2$ vacant slots land on arcs. |
| Part 1, upper bound | **Accepted**, conditional on W19 items 1 to 3. Those items are accepted in the W19 review, while W19 stays proposed because of its item 5, which part 1 does not use. |
| Gevrey norm of §3.1 (referee) | **Accepted.** |
| Range sharpness (referee) | **Repaired.** The construction is right and the conclusion drawn from it was wrong. |

### Checked against the text of W19

- *Conventions.* W19 writes $\alpha$ for $a$, $w$ for both the weight and the $SU(2)$ factors, and $Q_0=e^{i\Theta}H_{\rm cell}C_{\rm det}$ for the study's $Q$. The coefficients $a(z)=\frac1{2\pi}\int\hat A e^{i\theta z}$ of W19 differ from the study's $t(z)$ at most by $z\mapsto-z$, which changes neither the decay nor $K_\nu$.
- *Change of cutoff.* The proof of W19 item 1 uses $m=1$ at $g=0$ and $m=\sigma_x$ at $g=1$, near the two ends. The exclusion of $w_r=-1$ uses $\cos(\pi g/2)\ge0$ and $\cos(\theta/4)\ge0$ and then the $\sigma_z$ components, which needs only $g\in[0,1]$. The cutoff of §3.2 is $0$ on $[0,1]$ and $1$ on $[5,2\pi]$, so items 1 and 2 hold verbatim.
- *Block lemma.* W19 Lemma F and item 3 give the denominator $w(\lfloor\ell/2\rfloor+1)$ for $2\le\ell\le L/2$, three layers counting the cell layer, and images of one cell in two consecutive blocks of at most $4\ell-2$ cells. The study uses the weaker $\nu(\lfloor\ell/2\rfloor)$.

### Checked step by step

- *Gevrey norm.* The Leibniz coefficient after normalisation is $\binom nk^{1-s}$. The integral bound reindexes with $((m+1)!)^s\ge(m!)^s$. The small radius bound is termwise. The analytic composition localises with $\sup_V|f-f(x_0)|<r/2$ and then a small $R$, and the finitely many local radii glue by taking the least one, since $|\cdot|_{R}$ increases with $R$ and a supremum over $J$ is at most the sum over a finite cover.
- *Flat function.* $\mathrm{Re}(1+\zeta)^{-p}\ge\frac12$ on $|\zeta|\le c$, Cauchy on the disc of radius $cx$, the maximum $(2a/e)^a$ of $v^ae^{-v/2}$ at $a=n(s-1)$, and $(n/e)^n\le n!$, giving $C_0=(2(s-1))^{s-1}/c$.
- *Analyticity at $c=1$.* $f(\cos\phi)=\phi/\sin\phi$ is analytic in $\phi^2$, and $\phi^2$ is analytic in $\cos\phi$ near $1$ because $\cos\phi=1-\phi^2/2+\dots$ has nonzero derivative in $\phi^2$. The values of $c_r$ are real and form a compact subset of $(-1,1]$.
- *Decay.* With $n=\lfloor(R|z|)^{1/s}/e\rfloor$ the bound $(n!)^s\le n^{ns}\le(R|z|)^ne^{-sn}$ and $n\ge(R|z|)^{1/s}/e-1$ give $\|t(z)\|\le Be^se^{-2\mu|z|^{1/s}}$ with $\mu=sR^{1/s}/(2e)$, also at $n=0$ and $z=0$.
- *Block length and constants.* $\ell$ is even, so $\lfloor\ell/2\rfloor=\lceil(A\log N/\mu)^s\rceil$ and $\nu(\lfloor\ell/2\rfloor)\ge N^A$. $C'=Ke^{2K}$ does not depend on $A$, and $C$ does. Since $\log N>1$ for $N\ge4$, one constant $C$ covers every $N$. $1-F\le\sum\sin^2\theta_k\le2N\|G-Q\|^2$.
- *Lower bound.* The node count, $t=\lfloor N/\sigma\rfloor\ge N/(2\sigma)$, indices below $\sigma t\le N$, half angles below $\pi/2$, the Lagrange constant $(4\sigma)^{\sigma-1}/(\sigma-1)!$, the bound $\Lambda\le(4e)^\sigma$ including $\sigma=1$, and $4\sigma(4e)^{2\sigma}\le(8e)^{2\sigma}$.
- *Consistency.* The vacant slots $8X+6,8X+7$ are orthogonal to the input and stay in two consecutive blocks, so the circuit meets the corollary with $\sigma_N\le8(4\ell-2)$, and $Ne^{-\gamma\sigma_N}\to0$.

### Repairs made in the study

1. *Range sharpness.* The study said that beyond $\sigma=N$ part 2 "becomes vacuous, not false". It is false at $\sigma=N+1$. The vector $u$ with $Pu=0$ lies on a proper arc, and with $R=S_M$ and $m=1$ one has $F=1$. The text now says so and adds that the stated bound is then within $(8e)^{-2N-2}$ of one.
2. *Scope of the summary.* The answer in brief now restricts the logarithmic lower bound to one-particle banks whose $N/2$ vacant slots land on arcs.
3. *Constants.* The dependence of $C$ and $C'$ on $s$ and $A$ is now stated.

### Limits

Only one-particle banks, consecutive supports and $\sigma\le N$. The exponent gap between $\log N$ and $(\log N)^s$ is open, and no limit $s\downarrow1$ is claimed. The diagnostics above were not rerun in this reading. The three repairs are by this reader and have had no further reader.

### Recommendation

The register row of W19′ may move to reviewed on this evidence, with scope as in the verdict table and the dependence on W19 items 1 to 3 kept explicit.
