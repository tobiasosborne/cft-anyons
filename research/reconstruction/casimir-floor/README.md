# Can the finite-size Casimir number of a turned transfer be small without vanishing?

*PR156 · 22 December 2026 · Claude Opus 5.6. [Proofs CF0–CF6](proof.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take positive transfers on all punctures of an arbitrary nontrivial unitary fusion category, with closed traces exchanged exactly by the categorical quarter turn. Follow one doubling orbit with bounded heat. How small can $\kappa_n=n(\Lambda_n-fn)$ be at one size if it does not tend to zero?

**Answer.** Not arbitrarily small. There is $\theta_1>0$, depending only on the category and the heat bound, such that either $\kappa_n>\theta_1$ at every size of the orbit, or $\kappa_n\to0$ faster than every power of $n$. In the second case every closed spectral limit is a finite sum $\sum_\alpha v^\alpha e^{-\varphi_\alpha\cdot\text{area}}$ with $v^\alpha=Cv^\alpha$. In a compact continuous family with one heat bound, a member with the floor exists if and only if $\sup\gamma_n$ over the family does not tend to zero.

**This is a statement about closed spectra of a supplied family.** It constructs no transfer, proves the heat bound for none, and verifies the floor for none. It does not exclude a physical phase and does not show that a critical or conformal theory exists.

**Review.** Acceptance and the hashes of both files are recorded only in the [review directory](../../reviews/reconstruction/casimir-floor/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

Here $\Lambda_n=\log\lVert T_n\rVert$, $f=\lim\Lambda_n/n$, $\gamma_n=2n\Lambda_n-n\Lambda_{2n}$, and $\Omega$ is the set of closed spectral limits of [VR4](../vacuum-return/limits.md#1-the-set-of-limits).

| Output | Statement |
|---|---|
| [CF0](proof.md#2-cf0-the-trace-identity-normalised-by-the-area) | $0\le\kappa_n\le\frac23\log(1+E)$, $\kappa_n/n$ is nonincreasing along the orbit, and the turn takes a form normalised by the area. |
| [CF1](proof.md#3-cf1-rigidity-of-two-sided-exponential-sums) | Let $\Phi(\sigma,\rho)$ be a function on $2^{\mathbb Z}\times2^{\mathbb Z}$. For each $\sigma$ let it be $\mathcal D$ times a finite sum of exponentials in $\rho$, with **one common coefficient** $\mathcal D>0$ and a number of terms that may vary with $\sigma$. For each $\rho$ let it be a sum of decaying exponentials in $\sigma$ with weights from one finite subset of $[1,\infty)$. Then it is $\mathcal D\sum_je^{-\varphi_j\sigma\rho}$ with $\varphi_j\ge0$. |
| [CF2](proof.md#4-cf2-the-return-estimate) | For every sequence $c_a\ge1$ there are $\theta,M$ depending on $\mathcal C,E,c$ only. If $2^{-M}n\in\mathcal N$ and $\kappa_n\le\theta$, then $\kappa_n\le\max_{1\le a\le M}\kappa_{2^{-a}n}/c_a$. |
| [CF3](proof.md#5-cf3-the-floor) | (Floor) or (Decay), with explicit control of the overshoot after a crossing. |
| [CF4](proof.md#6-cf4-the-closed-limits-in-the-two-cases) | For one fixed family, (Decay) holds if and only if one limit has a finite-dimensional unit sector at one scale. Then all limits are finite sums as above. Under (Floor) the unit heat of every limit is at least $\mathcal D^{-1}e^{\theta_1/b-O(b)}$ at dyadic $b$. A ratio of unit traces that does not tend to one implies (Floor). |
| [CF5](proof.md#7-cf5-compact-families) | The criterion in a compact family. A different member may be used at each size. |
| [CF6](proof.md#8-what-the-floor-cannot-give) | From a supplied family with (Floor), duplication gives another with (Floor), the same $\kappa_n$ and the heat bound $2(1+E)$ in place of $1+E$. It fails the joint vacuum test of PR151. |

## Hypotheses

| Hypothesis | Where it is needed | Status |
|---|---|---|
| Positive finite-dimensional transfers, not all zero at any size, with the exact turn at all pairs of sizes of the orbit | Everywhere except CF1, which is a statement about exponential sums. Sizes before and after $n$ both enter CF2. | [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) supplies such data on the even sizes at least four, for every category, from a local rule $F\ge0$, $S(F)=F$ on a site as described there, if the transfers are nonzero. |
| $\varepsilon_n\le E$ at **every** size $n\in2\mathcal N$ | CF0 bounds $\kappa_n$ through all later sizes. CF2 compares with up to $M$ earlier ones, and its proof uses unboundedly many. | Supplied. If it holds only from some size on, the results hold for the orbit that starts there. |
| One $E$ for the whole family | The threshold and the rate in CF5 depend on $E$. | Supplied. |
| Compact parameter space, transfers continuous on fixed spaces | CF5 | Supplied. |

**Constants.** In CF3 the constants $\theta,\theta_1,M,A_r$ depend on $\mathcal C$ and $E$. In CF2 they depend also on the sequence $c$. They do not depend on the rule, the dimensions of the spaces, the first size or the depth. They come from a compactness argument and are not computed.

**Where the category enters.** Through $J(t,m)=\mathcal DZ_1(m,t)$, integer multiplicities in the unit puncture, weights $d_p\ge1$ and the relation $v=Cv$. No fibre functor, integrality of dimensions, braiding of $\mathcal C$ or multiplicity-free site is used.

## What a family with a floor does not have

CF5 returns one member $x$ with $\kappa_n(x)>\theta_1$ at all sizes. This is a lower bound on one number, and each stronger property is a separate task.

- **The uniform slack of PR151.** By CF6 the numbers $\kappa_n$ do not change when $T$ is replaced by $T\oplus T$, while the joint test fails for $T\oplus T$. So if a family with (Floor) exists, a lower bound on $\kappa_n$ alone does not give a simple joint ground. The heat bound changes under the duplication, so CF6 supplies no counterexample at the original $E$, and it supplies no family with (Floor). In the other direction, under (Heat) the joint test implies (Floor), by VR5(e) and CF3.
- **The charges.** The unit puncture alone is controlled from below. Suppose neutral transfers $T^0_n\ge0$ have $\operatorname{Tr}(T^0_n)^m=\operatorname{Tr}(T^0_m)^n$, bounded heat and $\kappa_n\not\to0$. Then $T^0_n\otimes1$ on $\mathbb C^{v_p^0}$, $v_p^0=\dim\operatorname{Hom}(Fp,1)$, satisfies (F), (Heat) and (Floor), since $v^0=Cv^0$ by [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do). Its punctures with $v^0_p=0$ are empty at every size. We do not claim here that such $T^0$ exist.
- **The trace ratio at the selected member.** In CF5(iv) the points $x_n$ may all differ. CF5(iv) guarantees (Floor) at the selected member and says nothing about $\alpha_n$ there.
- **Locality.** The data are lists of eigenvalues. No local algebra, mark, product, density or speed appears.
- **A fixed member.** $\Omega$ is invariant under doubling as a set. (Floor) does not give a member fixed by doubling and does not exclude a scale cycle.

**What would have to be supplied.** For each $\mathcal C$, a compact family of local rules with one heat bound and with $\sup\gamma_n\not\to0$, that is, some $c>0$ and infinitely many sizes with a member satisfying $\lambda_n^2\ge e^{c/n}\lambda_{2n}$. No such family is exhibited here for any $\mathcal C$. The five points above would remain even then, and so would [PR0](../principle.md#6-the-direct-reconstruction-conjecture).

## Comparison with PR151

- [VR3](../vacuum-return/doubling.md#1-the-inequality) needs $\varepsilon_n\le\varepsilon_0$, which forces one unit ground, and gives an explicit doubly exponential rate for $\varepsilon_n$. PR151 reports no analogue near constant records with $v_1\ge2$. At such a record $\varepsilon_n=v_1-1$ at every size while $\kappa_n=0$, so $\kappa_n$ is the quantity that can be small there. CF3 controls it for any number of unit grounds. The rate is only faster than every power, and the threshold is not explicit. CF3 does not make $\varepsilon_n$ converge.
- [VR2(i)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) gives a gap in $\kappa$ for exact returns (E), including those that are not limits of data (F). CF3 assumes no return and applies along the orbit, but only to data (F). Neither contains the other.
- The sums in CF4 are balanced in the sense of [VR4(iv)](../vacuum-return/limits.md#1-the-set-of-limits). CF4 shows that they are the only limits when $\kappa_n\to0$.
- [VR3.1(iii)](../vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) finds a parameter with $\varepsilon_n\ge\varepsilon_0$ at all sizes in a connected continuous family that contains two contracting parameters with **different** limit vectors. Its conclusion does not decide whether (Floor) or (Decay) holds at that parameter.

## Diagnostics and a failed attempt

These are checks by hand, not results.

- *Small positive values with larger predecessors, conditional on the stated spectra.* Suppose $T=T_A\oplus T_B$ with $\Lambda^A_n=f_An$, $\Lambda^B_n=f_Bn+\kappa_B/n$ and $f_A>f_B$. Then $\kappa_n=\max(0,\kappa_B-(f_A-f_B)n^2)$. If this equals $\theta\in(0,\kappa_B)$ at one size, it is $\frac34\kappa_B+\frac14\theta$ at half that size. This agrees with CF2 and tests nothing further.
- *Weights that accumulate at zero.* The remark after CF1 gives a function with such weights for which the conclusion fails. A finite set of positive weights is harmless.
- *One charge at a time.* An attempt to show that a single charge, once nearly absent, stays absent at all larger sizes failed. Nothing of the kind is claimed.
