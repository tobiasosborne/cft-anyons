# Can one size of a turned transfer decide its future without a heat bound?

*PR162 · 23 December 2026 · Claude Opus 5.6. [Proofs HF0–HF6, HF9, HF10](proof.md) · [Local rules HF7–HF8](local-rules.md) · [PR156](../casimir-floor/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** [PR156](../casimir-floor/README.md) shows that the scaled finite-size number $\kappa_n=n(\Lambda_n-fn)$ of an exactly turned orbit has a floor or decays faster than every power, **if** the heat is bounded at every size. Its family criterion assumes one heat bound for all members and all sizes. How much of this survives when no heat bound is assumed?

**Answer.** The decay half survives from one size. For every nontrivial unitary fusion category $\mathcal C$ and every $\bar w$ there is $\theta_1(\mathcal C,\bar w)>0$ such that heat at most $\bar w$ and $\kappa\le\theta_1$ at **one** size $m$ imply bounded heat at all later sizes of the orbit and decay of $\kappa$ faster than every power. In a compact continuous family with no common heat bound, witnesses $x_n$ with $\kappa_n(x_n)\ge n^{-r}$ at infinitely many sizes $n$, which may vary with $n$, still force a member with $\sum_k\gamma_{\nu2^k}=\infty$. The floor half is **not** proved in this generality. For such a member we prove only $\kappa_n>\theta_1(\mathcal C,w_n)$, with a threshold that depends on its heat at the size $n$. If its heat is bounded, this is a constant floor. It is enough for this that one number bounds the heat of each witness at all sizes **up to its own size**. Nothing is assumed at larger sizes.

**This is a statement about closed spectra of supplied transfers.** It selects no rule, proves a heat bound only under stated hypotheses, exhibits no non-summable orbit and shows nothing about criticality, spatial marks or a conformal theory. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) and the [existence question](../../../PLAN.md#fixed-point-first) remain open.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/heat-windows/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

Notation as in PR156, with $w_n=\log\big(e^{-fn^2}Z_1(n,n)\big)$ as the measure of the heat at size $n$. An orbit $\{\nu2^k\}$ is *summable* if $\sum_k\gamma_{\nu2^k}<\infty$. This word is used in no other sense.

| Output | Statement | Heat assumed |
|---|---|---|
| [HF0](proof.md#2-hf0-convexity-and-the-bulk-limit) | $\Lambda$ is convex along the orbit and $f$ is **finite**. $\frac12\gamma_n\le\kappa_n\le\gamma_n$ and $\kappa_{2n}\le2\gamma_n$. | None |
| [HF1](proof.md#3-hf1-the-growth-of-the-heat) | $w_{2^in}\le w_n+2\sum_{j<i}\kappa_{2^jn}$. The heat is bounded along the orbit if and only if $\sup w_n<\infty$. | None |
| [HF2](proof.md#4-hf2-the-return-estimate-with-a-finite-window-of-heat) | The return estimate $\kappa_n\le\max_{1\le a\le M}\kappa_{2^{-a}n}/c_a$ if $\kappa_n\le\theta$. | $w\le\bar w$ at $n$ and its $M$ predecessors on the orbit |
| [HF3](proof.md#5-hf3-one-size-decides) | $w_m\le\bar w$ and $\kappa_m\le\theta_1(\mathcal C,\bar w)$ give $w\le\bar w+1$ and decay of $\kappa$ faster than every power at all later sizes. | $w\le\bar w$ at the one size $m$ |
| [HF4](proof.md#6-hf4-summable-and-non-summable-orbits) | Summable $\Leftrightarrow$ the criterion of HF3 holds at some size $\Leftrightarrow$ bounded heat and $\kappa_n\to0$. On a summable orbit the normalised traces $\lambda_n^{-bn}Z_p(n,bn)$ converge at each fixed dyadic aspect $b$ to one vector $v=Cv$, the same for all $b$. A non-summable orbit has $\kappa_n>\theta_1(\mathcal C,w_n)$ at every size. | None |
| [HF5](proof.md#7-hf5-compact-families-without-a-common-heat-bound) | Summability is open in a continuous family. In a compact family of summable members a common heat bound **follows**. Some member is non-summable if and only if $\sum_n\sup_{\mathcal X}\kappa_n=\infty$, and if and only if witnesses with $\kappa_n\ge n^{-r}$ exist at infinitely many sizes. | None |
| [HF6](proof.md#8-hf6-what-a-joint-sum-below-its-constant-value-gives-without-heat) | $Q_n(Kn)\le\mathcal D-\delta$ at one size gives $\kappa_n\ge K^{-1}\log\frac{\mathcal D}{\mathcal D-\delta}$ and $w_{Kn}\le2K\kappa_n$. | None |
| [HF9](proof.md#9-hf9-past-heat-of-the-witnesses-and-first-passage) | **Witness principle.** Let $\kappa_n(x_n)\ge n^{-r}$ for infinitely many $n$, with the past heat bound on the right. Then every cluster point $x$ of the witnesses has $\varepsilon_m(x)\le E$ for every $m\in2\mathcal N$ and the **constant** floor $\kappa_m(x)>\theta_1^{\rm CF3}(\mathcal C,E)$ for every $m\in\mathcal N$. **First passage.** Exit through a level $E$ with $1+E\notin\mathbb N$ at infinitely many sizes also gives such a member. | $\varepsilon_m(x_n)\le E$ for every $m\in2\mathcal N$ with $m\le n$, one $E$ for all witnesses |
| [HF10](proof.md#10-hf10-three-criteria-for-bounded-heat) | On one orbit the heat is bounded if and only if $\sup_lZ_1(l,l)^4/Z_1(2l,2l)<\infty$. For one fixed $\eta>0$ it is bounded if and only if $\kappa_l$ and the weighted number of levels with $e\le\kappa_l+\eta$ are bounded in $l$. Bounds on $\kappa_l$ and on $q_l(Kl)$ at one size $l$ bound $\varepsilon_{K^2l}$. | None |
| [HF10.1](proof.md#10-hf10-three-criteria-for-bounded-heat) | Fix $K,\bar\kappa,R,r$. If for infinitely many $n\in\mathcal N$ there is a witness $x_n$ with $\kappa_n(x_n)\ge n^{-r}$ and with $\kappa_l(x_n)\le\bar\kappa$, $q_l(Kl;x_n)\le R$ for every $l\in\mathcal N$, $l\le n$, then some member is as in HF9 with a finite $E$. | None directly. The two past bounds replace it |
| [HF7](local-rules.md#1-hf7-a-rule-on-the-given-category) | **On the given $\mathcal C$.** Every four-leg coupon with one diagonal reflection symmetry gives a positive, exactly turned transfer at all sizes, with no positivity condition on the coupon. | None |
| [HF7.1](local-rules.md#1-hf7-a-rule-on-the-given-category) | **On the given $\mathcal C$.** The strictly positive self-turned coupons with bounds $\eta\le F\le R_0$ form a compact convex set, and HF5 applies to it whenever it is nonempty. It is nonempty for small $\eta$ and large $R_0$, and empty if $R_0-\eta$ is too small. | None |
| [HF8](local-rules.md#2-hf8-two-different-ends-on-the-enveloping-category) | **On the enveloping category $\mathcal C\boxtimes\mathcal C^{\rm mp}$, not on $\mathcal C$.** A connected family of such rules with two different constant ends, for every $\mathcal C$. Some member has $\varepsilon_n\ge\varepsilon_0(\mathcal C\boxtimes\mathcal C^{\rm mp})$ for every $n\in2\mathcal N$. | None |

HF7, HF7.1 and HF8 are a separate module. The other outputs do not use them.

## Hypotheses

Data (F) are the only input of HF0–HF6 and HF10. They are positive finite-dimensional transfers $T_{p,n}$, not all zero at each size, with the exact turn $Z(n,m)=C\,Z(m,n)$ at all pairs of sizes of one doubling orbit. HF5 and HF9 add a compact parameter space and transfers that are continuous on fixed spaces, and HF9 adds the past heat of the witnesses. The category enters through $J(n,m)=\mathcal DZ_1(m,n)$, integer multiplicities, weights $d_p\ge1$ and $v=Cv$. No fibre functor, braiding, integrality or multiplicity-freeness is used.

**Constants.** $\theta_1$ and $M$ depend on $\mathcal C$ and $\bar w$ only, and $A_r$ also on $r$. They come from a compactness argument and are not computed. No positive lower bound for $\theta_1(\mathcal C,\bar w)$ as $\bar w\to\infty$ is known to us.

**Heat in families.** At each fixed size a compact continuous family has bounded heat, by continuity. What HF5 does not assume is a bound uniform in the size, for one member or for all. [HF5](proof.md#7-hf5-compact-families-without-a-common-heat-bound) states the three quantifiers separately. *Past heat at most $E$ at $n$* is a fourth condition, used only in HF9 and HF10.1. It bounds $\varepsilon_m$ for every $m\in2\mathcal N$ with $m\le n$. The first of these sizes is $2\nu$, not $\nu$. The floor obtained holds at $\nu$ too.

## What is new relative to PR156

| Point | PR156 | PR162 |
|---|---|---|
| Bounds on $\kappa_n$ | CF0 uses the heat at all later sizes | HF0 uses two norms, $\lambda_n$ and $\lambda_{2n}$, and proves $f$ finite without heat |
| Return estimate | CF2 assumes (Heat) at every size | HF2 assumes it at $n$ and $M$ predecessors |
| Dichotomy | CF3 has one threshold $\theta_1(\mathcal C,E)$, with $E$ a bound at every size. Both alternatives are uniform | HF3 decides decay from one size. The alternative $\kappa_n>\theta_1(\mathcal C,w_n)$ gives a floor if $w$ is bounded. Without this no floor is proved |
| Limits under decay | CF4 gives finite sums $\sum_\alpha v^\alpha e^{-\varphi_\alpha4^ab}$ for each limit | HF4 gives, on a summable orbit, one constant vector $v$ and convergence of the normalised traces at each fixed dyadic aspect along the whole orbit |
| Families | CF5 assumes one $E$ for all members and sizes and returns a member with a floor | HF5 assumes none and returns a non-summable member, which is a **weaker** conclusion. HF9 assumes $E$ for the witnesses up to their own sizes and returns a member with the floor and with heat at most $E$ |

HF2 and HF9(ii) use the method of CF2 and cite CF1. HF4, HF5 and HF9 use CF4(ii), CF5(iv) and CF3 after the heat bound has been proved. PR162 does not replace PR156, whose conclusion is stronger under its stronger hypothesis.

## Limits of the results

- **Non-summable is not critical.** We do not know whether a non-summable orbit with unbounded heat exists, and we do not exclude that $\kappa_n\to0$ slowly on one. A floor would not imply criticality either, by the [discussion in PR156](../casimir-floor/README.md#what-a-family-with-a-floor-does-not-have).
- **The selected member.** HF5 gives existence only. The member is not claimed to be a limit of the witnesses, and no witness property is claimed for it. In HF9 it is a cluster point of the witnesses.
- **Past heat is not proved.** HF9 and HF10 say what would suffice. No family is shown to have witnesses, past heat, a bound on $\kappa$ or unbounded exit sizes.
- **Several vacua.** A summable orbit may have $v_1\ge2$. HF8 cannot tell a member of this kind from a non-summable one, so it does not exclude coexistence.
- **No spatial marks.** The inputs and outputs of HF0–HF6, HF9 and HF10 are lists of eigenvalues with puncture labels. HF7 and HF8 use local diagrams to define the transfer but prove only statements about its closed traces. No condition for a marked return, a local density or a product is claimed.
- **Given and enveloping category.** Only HF7 and HF7.1 construct transfers on the given $\mathcal C$, and they prove none of them non-summable. HF8 concerns $\mathcal C\boxtimes\mathcal C^{\rm mp}$.

## Provenance

PR162 consolidates two modules written independently on 23 December 2026 by two Claude Opus 5.6 agents.

- **First module.** HF0–HF6, HF7 and HF8.
- **Second module**, *Heat reductions for exactly self-turned families* (SHA-256 `a9ccd7905c56e25ccc7137c2623418c2fde435081a2b7b65ed39c22fb094142f`). It is the source of HF9, HF10, HF10.1, HF7.1 (i) and (ii), the equivalences in HF5(iii) and the threshold $\mathcal D-\delta$ in HF5(iv)(C) and HF6. It also contains independent proofs, under the extra hypothesis $f>-\infty$, of overlapping statements. These are the two-norm control of $\kappa$, the propagation of heat, the return estimate, the dichotomy of HF4(i)–(ii) and the selection of a member in HF5. It does not contain the convexity and finiteness of $f$ in HF0 or the limit vector of HF4(iii).

The proofs of the imported statements were checked and rewritten in the notation of this study by the author of the first module. That is not a review. HF7.1(iii), the tree reduction in HF8 and details of the reflections in HF7 and of the extraction in HF2 and HF9 come from the referee's additions and were checked by the author.

## Open questions

These are not results and are used nowhere above.

1. Does every nontrivial $\mathcal C$ have a compact family of rules **on $\mathcal C$** with witnesses as in HF5(iii)(c) at infinitely many sizes? Can they have past heat bounded by one $E$?
2. Can an orbit with data (F) be non-summable with unbounded heat? Can it also have $\kappa_n\to0$?
3. Is the member found in HF8 non-summable, for some or every connected family of that kind?
