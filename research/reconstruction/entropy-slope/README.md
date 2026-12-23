# What does the finite-size excess of a turned transfer count in space?

*PR176 · 23 December 2026 · Claude Opus 5.6. [Proofs ES0–ES5](proof.md) · [PR156](../casimir-floor/README.md) · [PR160](../intermediate-sizes/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** [PR156](../casimir-floor/README.md) gives conditions under which $\kappa_n=n(\Lambda_n-fn)$, the scaled finite-size excess of a turned transfer, stays above a positive floor. That is a statement about eigenvalues. For a **local** rule on an arbitrary nontrivial unitary fusion category, which property of a state on actual arcs does it express? Does it force a logarithm of mutual information across a gap?

**Answer.** The number $\kappa_n/n$ measures an entropy per cell, in one of two states that must be kept apart. For every face with (F) it is a lower bound. For a strictly positive face there is also an upper bound, at the sizes stated here.

- **Infinite cylinder, segments along the axis (line state).** Each added cell raises the entropy by at least $\gamma_n/n\ge\kappa_n/n$, at every length and with no boundary loss, where $\gamma_n=n(2\Lambda_n-\Lambda_{2n})$. Let $s_n$ be the limiting entropy per cell. For a strictly positive face $\kappa_n\le ns_n$, and $ns_n\le4\kappa_{n/2}$ if $n/2$ is also a size (an even integer $\ge4$). So along a doubling orbit a floor for $\kappa_n$ and a floor for $ns_n$ are the same condition, up to the factor four and one doubling. The entropy of a segment of $n$ cells itself exceeds $ns_n$ by at most $2kn$, which is a weaker statement.
- **Ring, arcs round the circle (ring state).** The slope estimate is established for the line only. On the ring the entropies of complementary arcs differ by at most $\log N_n$, with $N_n$ the number of unit grounds. For a strictly positive face and $\kappa$ bounded on an orbit, the entropy is at most of order $\sqrt\ell$. The increments of the ring entropy are otherwise not determined here.

**The slope at one circumference does not give a logarithm.** For a strictly positive face the mutual information of any two disjoint segments in the line state of circumference $n$ is at most $4kn$, whatever their lengths, where $k$ bounds $\lvert\log F\rvert$. The slope and concavity alone are met by product states, which have no mutual information at all, for sizes with $\gamma_n\le n\log2$.

**Not shown.** The conjecture that a floor forces $I(A{:}B)\ge c\log(n/g)-C$ in the ring state is neither proved nor refuted. [ES5](proof.md#7-es5-a-conditional-reduction) derives a weaker logarithm, for two macroscopic arcs only, from a floor, an upper bound for $\kappa$ and a hypothesis (R) that compares the two states. (R) is not verified for any rule. No rule with bounded heat and a floor is constructed.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/entropy-slope/). Until a signed verdict there accepts an output, it is proposed.

## The two states

| | Line state $\bar\omega_n$ | Ring state $\omega_n$ |
|---|---|---|
| Surface | Infinite cylinder of circumference $n$ | The same cylinder |
| Arcs | On the axis, any length $\ell\ge1$ | On the circle, $1\le\ell\le n-1$ |
| Time | Round the circle. On a ring of $L$ cells the weight is $T_{p,L}^n$, the Gibbs weight at inverse temperature $n$ for $-\log T_{p,L}$, taken on the support if the transfer has a kernel. The restrictions to a fixed word converge as $L\to\infty$ | Along the axis. This is the ground state of $n$ cells |
| Centre sectors | All punctures $p$ of the long ring, with the weights $d_p$. After the turn only the **unit** puncture of circumference $n$ remains | The unit puncture |
| Definition | Limit $L\to\infty$ of rings of $L$ cells, at fixed $n$ and $\ell$ | Normalised projection on the **full** top eigenspace of $T_{1,n}$, no limit |
| Several grounds | Allowed. The state averages over an orthonormal basis | Allowed. They enter through $\log N_n$ |

The unit puncture of the long ring alone, without the other punctures and their weights, is another prescription at finite $L$. The two can agree on words, by [addition C of the review](../../reviews/reconstruction/entropy-slope/review-sol.md#c-coincidence-of-the-two-finite-ring-prescriptions-on-words). They are not compared further here. The weighted trace is used because it is the one that [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) turns when a mark is inserted.

## Outputs

| Output | Statement | Hypotheses on the face |
|---|---|---|
| [ES0](proof.md#2-es0-three-finite-dimensional-facts) | $\sum_pd_p\operatorname{Tr}_{K_{p,m}}=\mathcal D\operatorname{Tr}_{u^{2m}}$ on words. Entropies are concave in the number of cells | (F) |
| [ES1](proof.md#3-es1-the-slope-of-the-line-entropy) | All Rényi entropies of integer order $\alpha\ge2$ of the line state are at least $\frac\ell n\gamma_n^{(\alpha)}\ge\frac\ell n\kappa_n$, and so is the min-entropy with $\kappa_n$. The von Neumann increments are at least $\gamma_n/n$ per cell | (F) |
| [ES2](proof.md#4-es2-the-slope-is-the-excess-up-to-a-factor) | With $s_n=\lim\bar S_n(\ell)/\ell$: $\ell s_n\le\bar S_n(\ell)\le\ell s_n+2kn$, and $\kappa_n\le\gamma_n\le ns_n$. If $n/2$ is a size, also $ns_n\le2\gamma_{n/2}\le4\kappa_{n/2}$. Mutual information of two disjoint segments at most $4kn$ | (F), (S) |
| [ES3](proof.md#5-es3-the-ring-state) | $\lvert S_n(\ell)-S_n(n-\ell)\rvert\le\log N_n$. Also $S_n(\ell)\le\frac\ell\beta\kappa_\beta+4k\beta$ for every size $\beta$, hence $S_n(\ell)\le(\bar\kappa+8k)\sqrt\ell$ for $\ell\ge\nu^2$ if $\kappa\le\bar\kappa$ on the orbit of $\nu$ | (F). The second part also (S) |
| [ES4](proof.md#6-es4-what-the-slope-cannot-give) | (i) For a size with $\gamma_n\le n\log2$, product states meet the conclusions of ES1 at this $n$, with zero mutual information. (ii), (iii) For $0<\Theta\le4\log2$ another pair of families, on the line and on rings of $N$ cells, has increments over $[\ell,2\ell]$ that differ by $\Theta\ell/n$ for $1\le2\ell<N$, and zero mutual information. It is compatible with the numbers $\kappa_m=\frac23\Theta$, $\gamma_m=\Theta$ | (i) numbers of a rule with (F). (ii), (iii) none. These are states, not rules |
| [ES5](proof.md#7-es5-a-conditional-reduction) | (i) Increments of the ring entropy over $[\ell,2\ell]$ are at least $c_0=\theta/4K$ for $\nu/K\le\ell\le N/2K$. (ii) For two disjoint arcs of at least $\lfloor N/4\rfloor-1$ cells each, separated on one side by $g\ge1$ cells, $I\ge c_0(\frac12\log_2N-\log_2g)-C$. For (iii), the obstruction at first order, see the [limits](#limits-of-the-results) | (F), (S), a floor and an upper bound $0<\theta\le\kappa\le\bar\kappa$ on an orbit, and **(R)** with an exponent $1+\varepsilon>1$ |

**(F)** is the local face of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), $F\ge0$ with $S(F)=F$ and transfers that do not vanish at any even size $\ge4$. **(S)** is $F\ge c>0$, and $k=\max(\lvert\log c\rvert,\lvert\log\lVert F\rVert\rvert)$. Every nontrivial $\mathcal C$ has faces with (F) and (S), for example $1+RR^*$ by VR0(iv).

**Heat.** No heat bound enters ES0, ES1, ES2, ES3(i) or ES4. The square-root bound of ES3(ii) and ES5 use an upper bound on $\kappa$ along one orbit. (Heat) gives this upper bound by [CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area). It does not give the floor that ES5 also needs, which is a separate hypothesis.

**Constants.** The bounds of ES1 contain no constant of the rule or the category. In ES2 and ES3 the additive terms $2kn$, $4kn$, $4k\beta$ depend on the face through $k$ and do not vanish for large $n$. They are upper bounds, and no lower bound of that order is claimed. In ES5 $c_0$ depends only on $\theta,A,\varepsilon$, and $C$ also on $k$, $\bar\kappa$, $\nu$ and the category.

## Entropy convention

Densities and entropies on $\operatorname{End}(X)$ refer to the categorical trace, which weights the block of the simple object $x$ by $d_x$. This entropy exceeds the one for ordinary traces by $\sum_xp_x\log d_x\le\log d_*$. The difference is bounded, so the slope $s_n$ is the same in both conventions. The inequalities of ES1 at a fixed length use the categorical trace. Relative entropy and mutual information do not depend on the trace. Mutual information is taken on the product of the two arc algebras, also for neighbouring arcs, where that product is smaller than the algebra of the union.

## Where locality is used

- **ES1** glues copies of the cylinder along a slit. The $\alpha$ circles over the slit become one circle of $\alpha n$ cells, and the densities compose because the slit runs through the middle of faces that the turned cuts do not touch. A list of eigenvalues does not contain this step.
- **ES2 and ES3(ii)** use that cutting the chain at one place costs one face, that is a factor between $c$ and $\lVert F\rVert$.

## Limits of the results

- **One circumference.** ES2(iii) is an upper bound at fixed $n$. It allows growth with $n$ and does not show any.
- **From the axis to the circle.** If $\kappa_n$ stays bounded, the slope bound $\ell\kappa_n/n$ of ES1 tends to zero when $\ell/n\to0$. To transfer the line slope to the ring, the argument of ES5 needs a comparison of the two states at lengths much shorter than $n$, with an error smaller than first order in $\ell/n$, or of first order with a constant below the floor. Other arguments for a lower bound in the ring state are open. By ES5(iii) a first-order error with an arbitrary constant is not enough for an argument by concavity, slope and comparison alone.
- **Joint use of all inequalities.** The states of ES4(i) and (ii) are different. It is not decided here whether the inequalities of ES0–ES3 at all sizes together force growth, or whether they imply (R).
- **What (R) asks for.** (R) is a one-sided bound on the amount by which ring increments fall below line increments. It compares two states at two sizes. Verifying it for a rule is a different task from estimating the mutual information inside one ring state.
- **The vacuum test.** No implication from or to the slack of [PR151](../vacuum-return/README.md) is claimed. A simple joint ground gives $N_n=1$.
- **What is not addressed.** Marks, charged sectors of the ring state, a cone, a density, a scaling limit and conformal invariance. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.

## References

The entropy inequalities used are Klein's inequality, monotonicity of relative entropy and the triangle inequality, from M. B. Ruskai, *Inequalities for quantum entropy: a review with conditions for equality*, [arXiv:quant-ph/0205064v2](https://arxiv.org/pdf/quant-ph/0205064v2), pp. 4, 8 and 9, opened. Two facts are familiar for lattice systems at inverse temperature $\beta$. The entropy density is $\beta(e-f_{\rm th})$, with the energy density $e$ and the usual free energy density $f_{\rm th}$, and mutual information across a cut is bounded by a multiple of $\beta$. In the notation of [ES2](proof.md#4-es2-the-slope-is-the-excess-up-to-a-factor) the exact identity is $s_n=\Lambda_n-n\eta$. No novelty is claimed for these, and the literature was not searched.
