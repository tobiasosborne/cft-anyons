# Which charges stay light, and when do low charges force a simple joint ground?

*PR164 and PR165 · 23 December 2026 · Claude Opus 5.6. [Light charges, L0–T5](light.md) · [Half-gap theorem, G1–G9](gap.md) · [PR151](../vacuum-return/README.md) · [PR156](../casimir-floor/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take positive transfers on all punctures of an arbitrary nontrivial unitary fusion category, with closed traces exchanged exactly by the categorical quarter turn, and bounded heat. Let $\ell_p(n)$ be the scaled distance of the lowest level in puncture $p$ from the joint ground at size $n$.

1. If $\ell_p$ is large on a whole window of sizes, can it be bounded again much later?
2. Which upper bounds on the $\ell_p(n)$ exclude a second ground in a charged puncture?

**Answer.**

1. **No** (PR164). Let $q$ be even and $n\ge n_0(q)$. A charge that is expensive at all multiples of $q$ in one window $[n,2n]$ grows linearly at all larger multiples of $q$, up to half the heat horizon. In T2, suppose that at infinitely many horizons $H$ one member of a compact family has the same heat bound through $2H$ and a level $\le L$ for each requested charge at some $s_p\in[\omega H,\frac12H]\cap q\mathbb Z$. Then one member has bounded heat at all sizes, and each of those charges is light somewhere in $[n,2n]\cap q\mathbb Z$ for every $n\ge n_0(q)$. A light charge with nontrivial twist forces the floor of PR156 for a local rule.
2. **Half the neutral gap** (PR165). For one local rule let the heat be bounded up to size $8n$. At every even size in $[n,(1+\alpha_*)n]$ let the level $0$ of the unit puncture be simple and its other levels at least $\Delta$. Let every charge have $\ell_p(n)\le\frac12\Delta-\varepsilon$. For large $n$ the joint ground at size $n$ is simple, with a gap that depends only on the category, the heat bound, $\Delta$, $\varepsilon$ and $\alpha_*$.

**These are implications for supplied data.** No rule, heat bound, neutral gap or upper bound on a charge is constructed, for any category. It is not shown that the hypotheses of PR165 can hold together at arbitrarily large sizes. The existence target of [PR151](../vacuum-return/README.md#the-remaining-obstruction) stays open, and no part of it is claimed here.

**Review.** Acceptance and the hashes of the files are recorded only in the [review directory](../../reviews/reconstruction/charged-windows/). Until a signed verdict there by a different model accepts an output, it is proposed.

## Outputs of PR164

*All even sizes* means exact turn for all pairs of even sizes at least four.

| Output | Statement | Hypotheses | Kind |
|---|---|---|---|
| [L0](light.md#l0-bounds-from-the-heat) | $0\le\kappa_n\le K=\frac23\log(1+E)$ for even $n\le H$, and $Q_n(m)\le\mathcal D(1+E)e^{Kn/m}$ for even $m,n$ with $2m\le n\le H$ | closed data on all even sizes, heat up to a horizon $H$ | explicit |
| [L1](light.md#l1-turáns-first-inequality) | Turán's first inequality, with proof | none | explicit |
| [T1](light.md#2-t1-a-charge-is-light-in-every-window-or-confined) | let $n\ge n_0(q)$, $q$ even. $\ell_p\ge L_0$ on $[n,2n]\cap q\mathbb Z$ implies $\ell_p(s)\ge c_1s/n$ for all $s\in q\mathbb Z$ with $n\le s\le\frac12H$ | as L0 | explicit, very large constants |
| [L2, T1.1](light.md#l2-limits-of-sizes) | limits along all rational ratios of sizes, puncture by puncture. Each charge is light in every late window or confined at all large even sizes | as L0, no horizon | compactness |
| [T2](light.md#3-t2-one-member-from-witnesses-that-vary-with-the-size) | one member with bounded heat whose requested charges are all light in every window $[n,2n]\cap q\mathbb Z$, $n\ge n_0(q)$ | compact continuous family. At infinitely many horizons $H$ **one** member has the same heat bound through $2H$ and a level $\le L$ for each requested charge at some $s_p\in[\omega H,\frac12H]\cap q\mathbb Z$ | compactness |
| [L3, T3](light.md#4-t3-a-light-charge-with-nontrivial-twist-forces-the-floor) | a charge with $\theta_p\ne1$ that is not confined forces $\kappa_n>\theta_1$ at every even size | one local rule $F\ge0$, $S(F)=F$, heat at all even sizes | $\theta_1$ from PR156 |
| [T4, T4.1](light.md#5-t4-and-t5-what-the-twist-sees) | if all charges with $\theta_p\ne1$ are confined, all limits satisfy $\mathcal Z=C\mathcal Z$ and fail PR151. A variant of CF5(iv) that returns a light charge | closed data. T4.1 needs one heat bound on the family | compactness |
| [T5](light.md#5-t4-and-t5-what-the-twist-sees) | a connected family that joins two different vacuum vectors has a member with a light charge of nontrivial twist | one heat bound **and** one unit gap on the family. Not available for every category | compactness |

## Outputs of PR165

| Output | Statement | Hypotheses | Kind |
|---|---|---|---|
| [G1, G1.1, G2](gap.md#g1-the-reflection-form) | a charged matrix element is bounded by two others, of which $\langle\lvert X^*\rvert,T\lvert X^*\rvert\rangle$ is neutral | one local rule | G1 and G1.1 are diagram identities. G2 is exact when $n,2a,2b\in\mathcal N$ |
| [G3](gap.md#g3-localisation-of-a-low-state) | a contraction on an arc creates a charge of level at most $\eta$ from the vacuum up to the error $2\delta(\alpha,\eta)$ in (ii). Under (iii) a level below $\frac12\Delta-\varepsilon$ has a fixed overlap with such a state. The arc is balanced if $j=0$ and shorter than half if $j>0$ | heat, neutral gap at sizes $n$ and $n+2j$ | explicit |
| [G4](gap.md#g4-the-ground-space-is-a-connected-separable-algebra) | the nearly degenerate states form a connected separable $C^*$-Frobenius algebra $A$ in $Z(\mathcal C)$ in the limit | heat, neutral gap along a sequence | compactness |
| [G5, G5.1, G6](gap.md#g6-moving-the-half-ring) | half-ring operators on vectors that look like the vacuum, exact seam identities, and the half ring moved by any angle, after projection to one limit level | as G4 | compactness. G5.1 is exact |
| [G7](gap.md#g7-commutativity-and-accessible-charges) | $A$ is commutative with trivial twist. An accessible charge lies in a local $A$-module | as G4 | a **necessary** condition on accessible charges |
| [G8](gap.md#g8-the-half-gap-theorem) | the half-gap theorem | heat up to $8n$, neutral gap on $[n,(1+\alpha_*)n]$, all charges below $\frac12\Delta-\varepsilon$ at size $n$ | uniform over rules, no rate |
| [G9](gap.md#g9-one-rule-that-passes-the-joint-test) | one rule with these bounds at all large even sizes passes the joint test of PR151. A compact version | one rule. In a family one $u$, nonzero transfers at **every** member and even size, and one witness with the bounds at **all** even sizes from a common $n_0$ to $H$ | uses G8 |

## Three questions about G8

**Does moving the cuts give commutation?** Not by itself. Operators on disjoint arcs commute exactly. A half-ring operator $O_X$ and its translate $O_X^s$ are different operators, and they are shown to agree only on vectors $\Omega P$ with $P$ supported on an arc disjoint from both half rings, for $s$ up to a fixed fraction $\alpha$ of the circle. The step to a half turn and to a full turn is Turán's inequality for an exponential sum with a bounded number of terms. The heat bound supplies the bounded number. At the half turn an exact identity gives the braiding, and at the full turn the twist gives the double braiding. See [G6](gap.md#g6-moving-the-half-ring).

**On which spaces do the polar products live?** $\lvert X^*\rvert$ is an operator on the word of the first arc and is neutral. The product $u_\Omega^*v$ of two polar isometries is an operator on the word of the second arc with the charge at the seam. It acts on the right, and operators on the first arc act on the left. The table in [§1](gap.md#1-inputs) lists the types.

**Light or inaccessible?** A charge can have a bounded level without being reached from the vacuum by an operator on an arc. PR164 bounds levels only. G7 speaks only about accessible charges and gives a necessary condition. G8 proves accessibility of **every** charge from the bound $\frac12\Delta-\varepsilon$, by G3(iii). If a separate component contributes a second neutral ground at the joint top, the simplicity in (H2) excludes it. A component with a higher neutral ground need not violate (H2).

## What depends on what

The outputs can be judged separately. If a later step fails, the earlier ones stand.

| Output | Uses |
|---|---|
| L0, L1 | PR151 VR0, VR3(i), PR156 CF0(i) |
| T1 | L0, L1 |
| L2, T1.1 | L0, T1, PR156 Lemma R |
| T2 | T1 only |
| L3 | A1, A52.1, A78.1, Ng and Schauenburg Theorem 6.7 |
| T3 | T1.1, L2, L3, PR156 CF1 and CF3 |
| T4 | L2, L3 ⟨1⟩1–2, PR151 VR5 |
| T4.1, T5 | T1, T1.1, T2 (for T4.1), L2, T4, T3 for the floor |
| G1, G1.1, G2 | A1, A24.1, A52.1 ⟨1⟩2, PR151 VR0(ii) |
| G3 | G2, L0 |
| G4, G5 | G3(i), G1, G1.1, G2, L0(ii) |
| G5.1 | A1 only |
| G6 | G5, G5.1, L1 |
| G7 | G3(ii), G4–G6 |
| G8 | G3(iii), G7, Davydov, Müger, Nikshych and Ostrik Corollary 3.32 |
| G9 | G8, PR151 VR5 |

PR165 uses only L0 and L1 of PR164. It does not use T1–T5, and PR164 does not use PR165.

## What the results do not give

- **No existence.** No category is shown to have a rule with bounded heat, a neutral gap or light charges.
- **T1 does not supply the hypothesis of G8.** It bounds a minimum over a window by a large constant. G8 needs $\frac12\Delta-\varepsilon$ at the size in question.
- **No optimal threshold.** Whether $\frac12\Delta$ can be improved is not known.
- **No rates.** The compactness arguments give no rate of convergence, and $g,n_*$ in G8 are not effective.
- **No condensed phase.** $A$ is an algebra of limits of matrix elements. That it describes a condensation or that its local modules are the charges of a phase is an interpretation. It is not proved or used. Under the hypotheses of G8, $A=1$.
- **No marks** below the scale of the ring, no return of marks and no readout.
- **No single doubling orbit.** The exact turn is used at all even sizes.
- **Half-gap for Hamiltonian bonds** is not covered. $S(F)=F$ and $F\ge0$ are used in G1.

## Relation to earlier results

[PR156 CF5](../casimir-floor/proof.md#7-cf5-compact-families) needs one heat bound on the whole family and returns the floor. T2 needs heat only along the witnesses and returns light charges. The PR156 guide reports a failed attempt to follow one charge at a time along a doubling orbit. T1 follows one charge, with the exact turn on all even sizes in place of one orbit. [PR151 VR5](../vacuum-return/limits.md#2-the-joint-test) lists equivalent forms of the joint test. G9 gives a sufficient condition by upper bounds on charges and a lower bound in the unit puncture only.

## Diagnostics and withdrawn claims

- **Withdrawn.** An earlier conjecture of the author asked only that all charges be light, with constants unrelated to the neutral gap. It is withdrawn, because two summands at equal bulk are an obstruction. The bound below half the neutral gap replaces it.
- **Checks.** The constants of L0, L1, T1 and G3 were recomputed by hand. No numerics and no computer algebra were used.
- **Not claimed.** No literature search for novelty was made.

## Provenance

The proofs were written as two handoffs outside the repository on 23 December 2026, with SHA-256 `a061d897…` for L0–T5 and `b4de5639…` for G1–G9, before this edition. An independent reader of the **same** model read G1–G9 in the second handoff and found no substantive error (`half-gap-review.md`, `e7e9d2ab…`). This does not confer acceptance. From that reading this edition takes the wording of F1–F6, the seam identities G5.1 and the short proof of G4 ⟨1⟩7. Its remark on staggered rules is not included.

A referee of a different model (GPT-6.2 Sol) then read the first edition of the three files and supplied repairs R1–R8, recorded in the [review directory](../../reviews/reconstruction/charged-windows/). This second edition adopts them, in L2(iii), L3, G1, G1.1, G2, G3 ⟨1⟩1 and ⟨1⟩6, G4, G6(iv) and G7. The first edition overstated G6 for general vectors. Three other statements became more precise. L2(iii) speaks of each puncture separately, L3 names the marked basis, and G2 requires the sizes $n,2a,2b$ to be even and at least four. G1.1 states separately what was a remark after G1. The referee's recheck asked for two changes of wording, W1 in G6 ⟨1⟩4 and W2 in this guide, and both are made.

The proofs use no other draft. While preparing this edition the author read the guide of PR160 and listed the output statements of PR158, PR159 and PR163, then uncommitted in the working tree, contrary to the instruction to work independently of them. This was after the two handoffs were fixed. Nothing was taken from those drafts.
