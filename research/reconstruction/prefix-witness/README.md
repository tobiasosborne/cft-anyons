# What can a witness prove if its heat is known only up to its own size?

*PR177 · 23 December 2026 · Claude Opus 5.6. [Certificate, PW1–PW3](certificate.md) · [Coexistence, PW4–PW6](coexistence.md) · [PR162](../heat-windows/README.md) · [PR164](../charged-windows/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** By [PR162 HF9](../heat-windows/proof.md#9-hf9-past-heat-of-the-witnesses-and-first-passage) a compact family of positive transfers with exact turn has a member with bounded heat and a floor for the scaled finite-size number $\kappa$, if infinitely many sizes $n$ have a witness with heat bounded up to $n$ and $\kappa_n\ge n^{-r}$. Which condition at the witness's own size also controls the charges? Can the witnesses be forced by an argument on a connected family?

**Answer.**

1. **One inequality at one size controls all charges.** $Q_n(Kn)\le2-\delta$ at the single size $n$ bounds the lowest level of **every** charge at size $Kn$ explicitly (PW1). With heat bounded up to $n$, such witnesses at infinitely many $n$ give one member with bounded heat, a floor, and every charge light somewhere in every late window of sizes (PW3).
2. **A connected family that leaves the contracting set need not contain a member with a floor.** For every nontrivial unitary fusion category there is a path of positive definite local faces on the given category that starts in the contracting set, passes through a coexistence of two vacua and returns. All its members have one heat bound, $\kappa$ decays uniformly, and every charge of nontrivial twist is confined uniformly (PW6). On a chosen orbit, every compact family of summable faces can be coned off through faces that are summable there, after one vacancy is added to the strand (PW5).

**No witness is exhibited.** PW1, PW3 and PW4(iii) are implications. No category is shown to have a face that satisfies the inequality at late sizes with bounded past heat. PW6 is unconditional and PW5 holds for every supplied family of summable faces. All faces they produce are summable, so none has a floor. The [existence question](../../../PLAN.md#fixed-point-first) and [PR0](../principle.md#6-the-direct-reconstruction-conjecture) remain open.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/prefix-witness/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

$\ell_p(n)$ is the scaled distance of the top level in puncture $p$ from the joint top. $\varepsilon_n$ measures the heat. A *face* is $F\ge0$ with $S(F)=F$. An orbit $\{\nu2^k\}$ is *summable* if $\sum_k\gamma_{\nu2^k}<\infty$, as in PR162. It then has bounded heat, $\kappa_n\to0$ and a constant limit vector $v$.

| Output | Statement | Hypotheses | Kind |
|---|---|---|---|
| [PW1](certificate.md#2-pw1-one-size-bounds-every-charge) | $\ell_p(Kn)\le2K\big[\log\frac{\mathcal D^2}\delta+(2K+1)\log(1+\varepsilon_n)\big]$ for every $p$. A test by one neutral trace and one vector | $Q_n(Kn)\le2-\delta$ at **one** size $n$ | Conditional, one transfer, explicit |
| [PW2](certificate.md#3-pw2-the-heat-just-after-a-size-up-to-which-it-is-bounded) | $1+\varepsilon_m\le(1+E)^{3+12K}$ for $m\in4\mathbb N$, $8\le m\le4Kn$ | $\varepsilon_m\le E$ for $m\in4\mathbb N$, $8\le m\le n$. Turn on all even sizes | Conditional, one transfer, explicit |
| [PW3](certificate.md#4-pw3-one-member-from-witnesses-that-vary-with-the-size) | Every cluster point has heat at most $E$ at all sizes, the floor of CF3, and $\min_{[r,2r]\cap q\mathbb Z}\ell_p<L_0(\mathcal C,E)$ for every $p$, every even $q$ and $r\ge n_0(q)$ | Compact family. At infinitely many $n$ **one** witness has both the heat bound up to $n$ and the inequality of PW1 at $n$ | Conditional, compactness |
| [PW4](coexistence.md#2-pw4-failure-to-contract-as-a-signal) | (i) A summable orbit contracts if and only if $v_1=1$. (ii) Three cases for an orbit that never contracts. (iii) One member with bounded heat and a floor | (i) A summable orbit. (ii) $\varepsilon_n>\varepsilon_0$ at every $n\in2\mathcal N$. (iii) Compact family. At infinitely many $n$ **one** witness has $\varepsilon_n\ge\varepsilon_0$ at $n$, and at all sizes up to $n$ the heat bound $E$ and $q_m(Km)\le2-\delta$ | (i), (ii) one transfer. (iii) conditional, compactness |
| [PW5](coexistence.md#3-pw5-coning-off-a-family-of-summable-faces) | The cone (1) over a compact family of faces that are summable on one orbit consists of faces. For $0\le s\le s_0$ they are summable on the same orbit, with uniform bounds, and positive definite if $s>0$. The strand is enlarged from $u_0$ to $u_0\oplus u_1$ | A supplied compact family of summable faces. By VR2(ii) one exists for every $\mathcal C$ | Proved for every such family, local. $s_0$ is not explicit |
| [PW6](coexistence.md#4-pw6-a-path-of-positive-definite-faces-through-coexistence) | The path $v^0\to2v^0\to v^0$ of positive definite faces on the given $\mathcal C$, with uniform decay of $\kappa$ and uniform confinement of all $p$ with $v^0_p=0$ | None. Every nontrivial $\mathcal C$ | Unconditional, local. $s_0$ is not explicit |

## Statements to be kept apart

| Statement | What it says | Where it stands here |
|---|---|---|
| Inequality at one size | $Q_n(Kn)\le2-\delta$. For $0<\delta<1$ the joint top at size $n$ is simple with a gap at least $K^{-1}\log\frac1{1-\delta}$, at this $n$ only. For $\delta=1$ it cannot hold | **Hypothesis** of PW1 and PW3 |
| All charges bounded at one size | Upper bounds on $\ell_p(Kn)$, for all $p$ at the same size. $\ell_p(Kn)=0$ with $p\ne1$ is allowed | Conclusion of PW1 |
| Every charge light in every late window | For each $p$ and each $r$ an upper bound $L_0$ at **some** size in $[r,2r]$, which may depend on $p$ and $r$. $L_0$ is very large. Charged or multiple grounds are allowed at every size | Conclusion of PW3 |
| Uniform joint gap | One member with $\limsup_nQ_n(Kn)<2$, equivalently a **lower** bound on all other levels at all late sizes of an orbit. This is the test of [PR151](../vacuum-return/limits.md#2-the-joint-test) | **Not proved** for the member in PW3. By [PR159](../moving-witness/README.md) moving witnesses do not give it by compactness alone. $L_0$ is a large constant unrelated to a neutral gap, and it holds only somewhere in a window. So PW3 does not supply the hypotheses of the half-gap theorem [PR165](../charged-windows/gap.md#g8-the-half-gap-theorem) |
| Conformal fixed point | A step that returns to the same retained variables, with marks, and a readout | Not addressed. All inputs and conclusions of PW1–PW4 are closed traces and levels |
| Nonlocal obstruction | A reason why local faces cannot have a floor or a joint gap | **Not claimed.** PW5 and PW6 limit a method of proof. They say nothing about the set of all faces on a given strand |

## Quantifiers

- **PW1, PW2** concern one transfer and one size $n$. No family and no limit occur. The constants do not depend on $n$.
- **PW3, PW4(iii).** First the family, the orbit and the single numbers $E,K,\delta$ are fixed. Then for infinitely many $n$ there is one member $x_n$ that satisfies **all** stated conditions together. $x_n$ may vary with $n$. No heat bound is assumed on the family or beyond the sizes stated. The conclusion holds at every cluster point, a point whose neighbourhoods all contain $x_n$ for infinitely many $n$. In PW3 the inequality at size $n$ is not claimed at the cluster point.
- **Finite and compact families.** At a fixed size the continuity of finitely many functions on the compact space is used. No finite family is assumed. If $\mathcal X$ is finite, some member is a witness at infinitely many of the sizes, and PW3 applies to it. This gives no information on its joint test at the sizes in between.
- **PW5, PW6.** $s_0$ is chosen after the family and the orbit and serves all $(x,t)$ at once. PW6(v) uses in addition the orbit of $4$ and then holds at all late even sizes. The remaining parts concern one orbit. $A_r$ depends on $r$.

## Relation to earlier results

| Earlier result | Overlap | What is added |
|---|---|---|
| [PR162 HF6(i)](../heat-windows/proof.md#8-hf6-what-a-joint-sum-below-its-constant-value-gives-without-heat) | $\kappa_n\ge K^{-1}\log\frac{\mathcal D}{2-\delta}$ from the same inequality | Nothing for $\kappa$. PW1 bounds the charges |
| [PR162 HF9(i)](../heat-windows/proof.md#9-hf9-past-heat-of-the-witnesses-and-first-passage), [HF5(iv)(C)](../heat-windows/proof.md#7-hf5-compact-families-without-a-common-heat-bound) | The heat bound and the floor at the cluster point | PW3(ii). The remark on longer times after PW3 is a corollary of HF6(i) and HF9(i) |
| [PR162 HF8](../heat-windows/local-rules.md#2-hf8-two-different-ends-on-the-enveloping-category) | A connected family with a non-contracting member, on the enveloping category. It is not decided whether that member is summable | PW6 is on the given category, positive definite, and all members are summable |
| [PR162 HF7.1](../heat-windows/local-rules.md#1-hf7-a-rule-on-the-given-category) | The set $\mathcal X_u(\eta,R_0)$ and one contracting member | For $u=1\oplus1\oplus w$ and suitable bounds the set contains the path of PW6. HF7.1's question whether it has a non-summable member stays open |
| [PR151 VR5(f)](../vacuum-return/limits.md#2-the-joint-test), [PR160 P.3](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) | Bounded charges, if the joint inequality and the heat bound hold along a whole orbit | PW1 uses one size |
| [PR160 P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) | Heat on a whole orbit bounds the heat at all sizes | PW2 uses the heat up to $n$ and reaches $4Kn$ |
| [PR164 T2](../charged-windows/light.md#3-t2-one-member-from-witnesses-that-vary-with-the-size) | One member with light charges, from witnesses with heat up to $2H$ and supplied light levels | PW3 derives both inputs from the inequality at the size $n$ and the heat up to $n$. T1 and T1.1 do the rest |
| [PR164 T5](../charged-windows/light.md#5-t4-and-t5-what-the-twist-sees) | Two different vacuum vectors in one family force a light charge of nontrivial twist, under a common unit gap | PW6 shows that a change of the limit vector and a heat bound alone do not force such a charge. Its vectors $v^0$, $2v^0$ have different first entries, and the unit gap fails at the midpoint. T5 with a weaker gap hypothesis and two vectors of first entry $1$ is not decided |
| [PR159.1, 159.2](../moving-witness/witnesses.md#2-seeds-and-a-sum-with-two-area-factors), [PR160 J2](../intermediate-sizes/light-charges.md) | Direct sums with area factors, from a supplied seed or a supplied passing face | PW5 needs no passing input. It treats compact families of any dimension and gives uniform decay |
| [PR159.5](../moving-witness/simplicity.md#2-positive-definite-rules-that-fail) | Positive definite faces that fail the joint test, with limit vector $v_1=1$ | PW6 has positive definite faces with $v_1=2$, which never contract |

## Dependencies

| Output | Uses |
|---|---|
| PW1 | PR151 VR0, VR3(i), PR162 HF0 |
| PW2 | PR162 HF0, HF1, PR160 B |
| PW3 | PW1, PW2, PR162 HF5(i), HF6(i), HF9(i), PR156 CF3, **PR164 T1 and T1.1** |
| PW4 | PR151 VR3, PR162 HF4, HF5(i), PR156 CF3 |
| PW5 | A1, PR151 VR0, PR162 HF4, HF5, HF6 ⟨1⟩1 |
| PW6(i)–(iv), (vi) | PW4(i), PW5, A1, PR151 VR0, VR2(ii), VR3, VR3.1(iii), PR162 HF1, HF5, HF7.1 |
| PW6(v) | PW6(i), A1, PR160 P.1, **PR164 T1** |

PR164 is used only in PW3 and PW6(v). If it failed, the other outputs would stand. PR165 is not used.

## Limits of the results

- **Supplied and derived.** In PW1–PW4(iii) the family, the past heat and the inequalities are supplied. The bound on the charges, the heat after the witness's own size and the common member are derived.
- **One size is easy, late sizes are not.** Let $F$ be a positive definite face on a strand $u$ with $uu$ **generating** $\mathcal C$. Then the joint top is simple at each even size by [PR159.4](../moving-witness/simplicity.md#1-the-top-at-one-size), so for $0<\delta<1$ the inequality holds at each fixed $n$ for some $K$ that depends on $n$. Without generation this is false, for example on $u=1$ (Argument A of the [review](../../reviews/reconstruction/prefix-witness/review-sol.md)). PW3 needs one $K$. The explicit loss of [PR157 D](../charged-fold/fold.md#4-finite-simplicity-and-a-lower-bound-with-its-size-dependence) deteriorates like $\exp(-O(n^2))$ in general and does not supply it.
- **Constants.** PW1 and PW2 are explicit. $L_0$, $n_0$ and $c_1$ are explicit in PR164 and very large or small. $\theta_1$, $s_0$ and $A_r$ come from compactness.
- **Two units.** The strand in PW6 has two copies of the unit, and that in PW5 one more vacancy. They serve a counterexample to a method and are not offered as a construction. The category $\mathcal C\boxtimes\mathrm{Vec}_{\mathbb Z/2}$ in the proof of PW6(iii) only records an exchange symmetry. The faces act on $\mathcal C$.
- **Not claimed.** A passing face, a limit theory, a marked return, propagation, a readout or novelty. The literature was not searched. No numerics were used.

## Provenance

The study consolidates a private handoff by the same author, `finite-prefix.md`, SHA-256 `aca8450340365a0fba051b56b90ff2c7c4d25fab3c0ad7424ef1034fd11efe95`, written on 23 December 2026. Its outputs FP2, FP1, FP4 and FP3 are now PW1–PW3, PW4, PW5 and PW6. The following changed. The heat estimate PW2 is a separate output. PW3(ii) uses T1.1 at the cluster point, so its constants depend on $\mathcal C$ and $E$ only and it holds for every even $q$. PW6 is derived from PW5. The min–max reformulation of PW4(iii), a remark on general marks and a conjecture are left out. A referee of a different model, GPT-6.2 Sol, read the first edition. This edition adopts its findings 1–6. Its Arguments A–C are cited where they are used and were checked by the author.

## Open questions

These are not results and are used nowhere above.

1. For an arbitrary nontrivial $\mathcal C$, is there a strand $u$, a set $\mathcal X_u(\eta,R_0)$ and numbers $E,K,\delta$ such that infinitely many sizes $n$ of one orbit have a witness as in PW3? By PW1(ii) a lower bound on one expectation of $T_{1,n}$ and an upper bound on one neutral trace would show the inequality. No such estimate is known to us.
2. Can one refute this for some $\mathcal C$, by showing that $\liminf_n\min Q_n(Kn;F)\ge2$ over the faces with past heat at most $E$, for all $u,\eta,R_0,E,K$?
3. Does a set $\mathcal X_u(\eta,R_0)$ on a strand without a repeated summand contain a summable member with $v_1\ge2$?
