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
