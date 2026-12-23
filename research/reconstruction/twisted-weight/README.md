# When must a turned transfer carry a charge with nontrivial twist, and when can it not?

*PR171 · 23 December 2026 · Claude Opus 5.6. [The twist inequality TW1](twist-inequality.md) · [Weak coupling TW2–TW3](weak-coupling.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take positive transfers on all punctures of an arbitrary nontrivial unitary fusion category, with closed traces exchanged exactly by the categorical quarter turn. Which finite-size inequality on unit traces detects charges $p$ with $\theta_p\ne1$? Can a small charged coupling to a neutral background satisfy it?

**Answer.** The change of the unit trace under exchange of the two lengths is at most three times the sum of the Euclidean norms of the twisted traces at the two orientations. So a definite relative change forces a twisted charge. If the normalised unit traces $q_n(m_0)$ and $q_m(n_0)$, with $q_n(m)=\lambda_n^{-m}Z_1(n,m)$, are also bounded at one earlier time in each direction, its energy has an explicit bound. In the other direction, let a self-turned rule be $F_0+\eta G$, with a neutral self-turned $F_0\ge c_0>0$ on all of its neutral block and a **positive self-turned** charged coupling $\eta G$, where $\lVert G\rVert\le1$ and $\eta/c_0\le10^{-3}$. Then every charge with $\operatorname{Hom}(Fp,1)=0$, in particular every twisted one, has $\lVert T_{p,n}\rVert\le0.268\,\lambda_n$ at **every** even $n\ge4$, however long the correlations of the background are. The joint test of PR151 fails for every rule in this interval.

**What is not claimed.** No rule is shown to carry a light twisted charge at arbitrarily large sizes, for any category. The obstruction holds only in the stated interval. It is no statement about larger charged couplings and gives no value of a transition. These are statements about closed spectra of supplied rules. No marks, local dynamics or limit theory are constructed. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) and the [existence question](../../../PLAN.md#fixed-point-first) remain open.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/twisted-weight/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

$Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ is an **ordinary** trace on the multiplicity space. $J=\sum_pd_pZ_p$ has the **categorical** weights. $\lambda_n$ is the actual joint top, $\ell_p(n)=n\log(\lambda_n/\lVert T_{p,n}\rVert)$, $Q_n(m)=\lambda_n^{-m}J(n,m)$, and $\mathcal D=\sum_id_i^2\ge2$ over $\operatorname{Irr}\mathcal C$. $\mathfrak S=\{p:\operatorname{Hom}(Fp,1)=0\}$ contains every twisted $p$. All rows TW2 and TW3 assume the strand, duality and checkerboard of [weak coupling §1](weak-coupling.md#1-setting), with even $n,m\ge4$.

| Output | Statement | Hypotheses |
|---|---|---|
| [TW1.1](twist-inequality.md#2-the-inequality) | $\lVert Z(n,m)-Z(m,n)\rVert\le3(\lVert Z^{\rm tw}(n,m)\rVert+\lVert Z^{\rm tw}(m,n)\rVert)$ | The exact turn of the closed traces at the one pair $n,m$. $Z^{\rm tw}$ is the part with $\theta_p\ne1$ |
| [TW1.2](twist-inequality.md#3-an-energy-bound-at-two-finite-sizes) | A relative change $\delta$ of the unit trace gives a twisted $p$ with $\ell_p(n)\le\frac n{m-m_0}\log\frac{6\mathcal D^2q_n(m_0)}\delta$, or the same with $n,m$ exchanged | Data (F) of PR151, with allowed sizes $m_0<m$ and $n_0<n$ |
| [TW1.3](twist-inequality.md#3-an-energy-bound-at-two-finite-sizes) | $Q_n(m)\le\frac32$ gives $\delta=\frac14$ | Data (F), $n,m$ allowed. No earlier time |
| [TW1.4](twist-inequality.md#3-an-energy-bound-at-two-finite-sizes) | A twisted $p$ with $\ell_p(n)\le\frac{\log(24\mathcal D^2(1+E))}{K-2}$ or $\ell_p(Kn)\le2K\log(24\mathcal D^3)+2K(1+\frac{4K}3)\log(1+E)$ | Data (F), $n/2$ allowed, $K\ge4$ dyadic, $Q_n(Kn)\le\frac32$, and $\varepsilon_{2^jn}\le E$ for $n\le2^jn\le Kn$ |
| [TW2.1](weak-coupling.md#2-the-contour-bound) | $\sum_{p\in\mathfrak S}d_pZ_p\le J\,(e^\Sigma-1)$, with $\Sigma$ explicit in the traces of the two coloured compressions | $F\ge0$, $S(F)=F$, nonzero transfers, $u=\mathcal V\oplus w$ with $\mathcal V\ne0$ a multiple of the unit and a cup without mixed part, even $n,m\ge4$, $\varrho(m)<1$ |
| [TW2.2](weak-coupling.md#2-the-contour-bound) | A criterion $\varrho_n<1$ at one $n$ gives $\lVert T_{p,n}\rVert\le\varrho_n^2\lambda_n$ for $p\in\mathfrak S$ | The same rule at one circumference $n$ and all even times, $\varrho_n<1$ |
| [TW2.3](weak-coupling.md#3-weak-charged-coupling) | $\lVert T_{p,n}\rVert\le268(\eta/c_0)\lambda_n$ for $p\in\mathfrak S$ and all even $n\ge4$. Also $\sum_{p\in\mathfrak S}d_pZ_p(n,m)\le10n\beta x^mJ(n,m)$ for even $n,m\ge4$ with $m\ge4\log\beta$ and $5n\beta x^m\le1$ | (W): $F=F_0+\eta G$, both $\ge0$ and self-turned, $F_0\ge c_0P_0\otimes P_0$ neutral, $\lVert G\rVert\le1$, $\eta\le c_0/1000$ |
| [TW2.4](weak-coupling.md#3-weak-charged-coupling) | Where the dimensions enter | (W) |
| [TW3.1](weak-coupling.md#4-the-closed-traces-in-the-same-interval) | $\lvert Z_1(n,m)-Z_1(m,n)\rvert\le30\mathcal D\beta(nx^m+mx^n)\max$, with $x\le0.268$, $\beta=\max(1,d_w/v)$ | (W), $n,m$ even, at least $4$ and at least $4\log\beta$ |
| [TW3.2](weak-coupling.md#4-the-closed-traces-in-the-same-interval) | $\limsup_n\pi_n(K)\le1/\mathcal D\le\frac12$ and $\liminf_nQ_n(Kn)\ge\mathcal D$ for every fixed $K=2^J\ge2$ | (W). No heat bound |

**Arbitrary data.** Multiplicities in $\mathcal C$, in $\mathcal V$ and in $w$ are arbitrary, and $w$ may contain units. $G$ may have every block that the morphism spaces allow, including those with one or three legs in $w$, and uses the full associator. No braiding on $\mathcal C$, fibre functor, integrality or prescribed Hamiltonian is used.

**The turn.** The hypothesis is that the ordinary traces satisfy $Z(n,m)=C\,Z(m,n)$ exactly. For a rule this follows from $S(F)=F$ exactly, with $S(1)=RR^*$. A rule with $S(F)$ only close to $F$ is not covered.

## Where dimensions enter

- The bound on $\lVert T_{p,n}\rVert$ contains no dimension and no multiplicity. In the traces at finite $m$ the factor $\beta=\max(1,d_w/v)$ shifts the exponent by $\log\beta/\log(1/x)$ for $0<x<1$. The bound also needs $m\ge4\log\beta$ and $5n\beta x^m\le1$, and the first of these can be the larger demand. $\mathcal D$ enters linearly in TW3.1.
- The hypothesis itself carries dimensions. The turn forces $\operatorname{Tr}G_{11}\le d_w$, so the normalised trace of the charged block is at most $1/d_w$. It also forces $c_0\le\lVert F_0\rVert/v$, so the allowed $\eta$ is at most $\lVert F_0\rVert/1000v$.
- The categorical Hilbert–Schmidt norm of the block $\eta G_{11}$ with four legs in $w$ is at most $\eta\sqrt{d_w}$. This is attained for $w=a\bar a$, over every $\mathcal C$.

## Relation to reviewed results

- **[PR141](../../reviews/reconstruction/clock/positive-turn-confinement.md)**, C1(d), proves confinement for Hermitian bonds $T_i=T_i^\vee$ with $S(T_i)\ge0$ on $Y=0\oplus U$, with one vacancy, no block with exactly one occupied leg, $f>0$, $\alpha\le f/200$ and $c\le10^{-4}f$, at $n\in4\mathbb N$, $n\ge8$. Here $\alpha$ is the operator norm of the pair creation coefficient and $c$ the Hilbert–Schmidt norm of the $UU\to UU$ block. C2 is a different statement, a disjunction for a chain that passes PR1.
- **[PR142 S3](../../reviews/reconstruction/clock/r7-confinement-opus.md#s3-the-parameter-free-criterion)**, with its [dependency repair](../../reviews/reconstruction/clock/r7-supplements-sol.md#dependency-repair-for-s3), keeps Hermitian transpose-symmetric bonds with positive turns. It allows any positive number of vacancies and an **arbitrary** neutral block $OO\to OO$, under the listed block budgets and (S3.1)–(S3.2). So confinement over an arbitrary neutral background is not new for bonds. The budgets use the Hilbert–Schmidt norm for the blocks with three and four occupied legs and for one use of the pair block.
- **What is added here.** The rule is a one-step face with $S(F)=F$ and not an exponential of bonds. One operator-norm bound covers all blocks, including those with one charged leg, with one numerical constant and at every even $n\ge4$. The Hilbert–Schmidt size of the charged block may grow like $\sqrt{d_w}$. The bounds at finite time and TW3 are not among the outputs cited above. The hypotheses differ. PR141 and PR142 treat bonds, do not need $S(T)=T$ and measure the gain by the bulk energy, while (W) needs a positive self-turned $\eta G$ and the lower bound $F_0\ge c_0P_0\otimes P_0$ on all of $\mathcal V\mathcal V$. Their proofs are not repeated.
- **[PR89 §2](../vacancy-order.md#2-a-typical-row-of-the-tilted-ring)** already uses a Hölder estimate in the turned direction and a count of connected sets, for pinned occupation histories in its strongly diagonal regime. The method of TW2 is of the same kind and is not new as a method.
- **[PR151](../vacuum-return/README.md).** VR3.1(iii) gives open sets of rules that fail the joint test, through the explicit threshold $\varepsilon_n<\varepsilon_0$ and without a radius in operator norm. VR3.1(ii) already bounds the change of the unit trace on such contracting orbits. TW3.2 gives a quantitative exclusion for the perturbations allowed by (W), with no assumption of contraction. No rule in (W) is shown here not to contract. VR5 gives every charge in the limits of a passing orbit with bounded heat. TW1.4 is a statement at finitely many sizes, with constants, and singles out $\theta_p\ne1$.
- **The unit channel.** $\operatorname{Hom}(Fp,1)\ne0$ implies $\theta_p=1$ by A1 item 4, as recorded in PR141 C2. This is why all twisted charges are covered in TW2.

## What the two parts say together

Take an orbit that passes the joint test with bounded heat. By [VR5](../vacuum-return/limits.md#2-the-joint-test) there is a dyadic $K\ge4$ with $Q_n(Kn)\le\frac32$ for all large $n$, and TW1.4 gives twisted charges with bounded $\ell_p$ at arbitrarily large sizes. A rule in (W) has $\ell_p(n)\ge1.3\,n$ for all twisted $p$. So a rule that is to pass must be outside (W) for every splitting $u=\mathcal V\oplus w$ that it admits. This is a necessary condition only, and by TW3.2 it holds without the heat bound.

## What failed or was left out

- A sharper use of TW1.2 with $m_0=m/2$ is not available in general, since $m/2$ need not be an allowed size. The free sizes $m_0,n_0$ replace it.
- The criterion $\varrho_n<1$ is sufficient for confinement. No converse is known, and the factor $6e$ comes from counting connected sets and is not optimised.
- No statement about paths of rules, a first light charge along a path, or trials for twisted charges is included.

## Open

- A rule built from arbitrary data with a relative change of the unit trace bounded below at arbitrarily large sizes, and with both $q_n(m_0)$ and $q_m(n_0)$ of TW1.2 bounded. Every orbit that passes the joint test with bounded heat has this at every late size, by TW1.3 and the bounds in TW1.4. No construction of such a rule from arbitrary categorical data is known.
- Whether the inequality of TW1 has a version for marked traces.
