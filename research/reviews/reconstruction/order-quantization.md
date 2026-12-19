# Independent referee report on PR59

19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [order-quantization.md](../../reconstruction/order-quantization.md), by Sol, at SHA-256 `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7`, base `7d0c6d0`. The verdict covers those bytes only. Analytic check, no numerics.

**Verdict.** Pass. PR59.1 and PR59.2 hold as stated. PR59.3 holds as stated, with its energy bounds read eventually in the size. I re-derived every numbered step and found no mathematical error and no circular use of generator survival. No blocking finding. The repairs at the end make implicit choices explicit and change no hypothesis.

**What this establishes.** Let $\mathcal C$ be nontrivial, with a generating site containing the unit and one fixed finite-range translation-invariant interaction. On any unbounded schedule, the joint gap, the joint heat growth and (I) on every proper arc force the lowest scaled energy of **every** simple puncture to stay bounded at late sizes. The generator-energy clause of [PR1 §2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input), test 1, is then redundant. Conditions (II) and (III) are not used. The gap, (I) and heat growth suffice only together with the finite setup, namely locality, the common subtraction, shift invariance and the site.

## Status of the imports

| Import | Used in | Status when signed |
|---|---|---|
| PR51.1–5, SHA-256 `b86e2e83…43cec` | §§1–3 | Opus study. The [Sol recheck](charged-order-recheck.md) passes these exact bytes. My own check below is not independent, since PR51 is by the same model. |
| PR2 V3–V5, PR3 M2, PR5 P1–P2, PR6 G1–G2 | §§2–3 | Reviewed. File hashes equal those in the [edition record](edition.md). |
| A78.1, SHA-256 `6c979b0e…325b` | §1 | Reviewed at this hash. Only the finite §1 is used. The analytic A78.2 is not. |
| PR47, PR48, PR58 | Application only | PR47–48 reviewed. I read only the verdict of the [PR58 report](order-gap.md), a pass at `fb706bc4…73fff`. |

PR51, PR58 and PR59 have no register rows yet. Add PR51 before recording PR59.3 as reviewed. I have not read the body of the separate [cross-check](order-cross-check.md).

## Section 1, finite expectations

- **⟨1⟩1 ⟨2⟩1.** Passes. $y\mapsto y_{Fz\,B}$ is a star homomorphism on natural families. Conjugation by $e_X^z$ and cup compression are completely positive, with $L_z(1)=d_z1$. Under (F) every block $\operatorname{End}(XaY)$ is represented, so (2) is a map of $M$ and not just of a lift.
- **⟨1⟩1 ⟨2⟩2.** Passes. Cyclicity gives $\operatorname{Tr}_{XFz\,aY}(y_{Fz\,a})$, and $\sum_ad_a[Fz\,a:b]=d_zd_b$ by reciprocity. The weight $d_a$ in $\tau_M$ is needed here. The unweighted block trace is not preserved in general.
- **⟨1⟩2 ⟨2⟩1–2.** Passes. With $a=Fz$, $b=Fp$, naturality at $l:X\to Xb$ gives $(l\otimes1_a)e_X^z=(1_X\otimes c_{z,p})(e_X^z\otimes1_b)(1_a\otimes l)$, and $e^p_{aB}$ supplies $c_{p,z}$ next to it. So $M_{z,p}=c_{p,z}c_{z,p}$ acts on $ab$ in the stated order. Because $R_a$ is a central arrow, $(1_{\bar a}\otimes e_X^z)(R_a\otimes1_X)=((e_X^{\bar z})^*\otimes1_a)(1_X\otimes R_a)$. The crossings of $\bar a$ with $X$ act on legs disjoint from $M_{z,p}$ and cancel. This needs the central standard cups of A54.2, also for reducible $Fz$.
- **⟨1⟩2 ⟨2⟩QED.** Passes. A78.1 has $\chi_p(z)1=\operatorname{ptr}^L_z(c_{z,p}^*c_{p,z}^*)=\operatorname{ptr}^L_z(M_{z,p}^*)$, so the eigenvalue is $\overline{\chi_p(z)}$. The twist phase of G1 is a common scalar.
- **⟨1⟩3 ⟨2⟩1.** Passes. The weights $d_z^2/\dim\mathcal E'$ sum to one. A78.1 ⟨1⟩4 applied to $\mathcal E'$ gives the indicator of $(\mathcal E')'$, a real number, so the conjugation is harmless. Applying (1) of A78.1 twice gives $\dim(\mathcal E')'=\dim\mathcal E$. See repair 1.
- **⟨1⟩3 ⟨2⟩2 and QED.** Passes. The weights $d_z/\sqrt{\dim\mathcal E'}$ on the normalised cup isometries give $V^*V=1$ and $V^*\rho(y)V=P_{\mathcal E}(y)$. Equality in Schwarz follows from trace preservation and faithfulness, for $b$ and $b^*$, and gives bimodularity without assuming that the range is an algebra. Uniqueness of the trace-preserving expectation onto $N$ identifies the trivial case with $E$.
- **⟨1⟩QED, inequalities (1).** Passes. The unit term gives $P_{\mathcal E}(x)\ge x/\dim\mathcal E'$. On the range, $L_z=d_z$ for $z\in\mathcal E'$, and the other loop terms are positive, so $E(y)\ge(\dim\mathcal E'/\mathcal D^2)y$. For $\mathcal E=\mathcal Z$ this recovers the constant $\mathcal D^2$ of PR51.2.

## Section 2, disappearing charges

- **⟨1⟩1 ⟨2⟩1.** Passes. This is the uniformity step and it survives attack.
  - P1 ⟨1⟩1 reads each heat coefficient as an entry of $X_p^+$. Only the tensor norm enters, so exponentially many coupons of uncontrolled individual size are allowed.
  - The presentation cost $e^{cn}$ enters only the real-axis error. P2 fixes the real interval from $c$, the fixed clearances and the fixed interaction, hence the same interval for every contraction.
  - P1 (1) is a statement about finite sizes with an upper limit. It needs no limiting space, gap or preparation. (H) is needed for $p$ and $\bar p$ only, and joint heat gives both.
  - At fixed $s$ the bound $C_{\mathcal C}e^{-se_{p,n}/2}\operatorname{Tr}e^{-(s/2)D_n}$ tends to zero. The order is size first, then $s\downarrow0$. The constant $K$ may depend on the pair of windows, which stays fixed.
  - A sequence of near-maximising contractions gives the supremum.
- **⟨1⟩1 ⟨2⟩QED.** Passes. The difference of states on $x$ is $\sum_{p\notin\mathcal E}\omega_n(x_{(p)})$, a finite sum with a fixed label set.
- **⟨1⟩2.** Passes. With densities against $\tau_M$, $w'=P_{\mathcal E}(w)$ and $s=E(w)=E(w')$. Supports are nested by (1). The logarithms lie in the algebras $M_{\mathcal E}\supseteq N$, so both are paired equally with $w$ and $w'$. The central block weights cancel in each relative entropy.
- **⟨1⟩QED.** Passes. The hockey-stick formula has $e_r(w,w')=0$ for $r\ge\dim\mathcal E'$, which gives
$$S(w_n\|w'_n)\le\tfrac12(1+\log\dim\mathcal E')\,\|\omega_n-\omega_n\circ P_{\mathcal E,n}\|\to0 .$$
The second term is at most $\log\dim\mathcal E$. The $\epsilon$ regularisation is sound because $w'\le w'+\epsilon s$ gives $\tau(w'\log w')\le\tau(w'\log(w'+\epsilon s))$.

## Section 3, survival

- **⟨1⟩1, use of V5.** Passes. I traced V5 steps 1–7 for hidden survival input.
  - Faithfulness of $\pi_p$ uses only $H_p\ne0$. Steps 2–4 use the joint gap, separation and cyclicity.
  - Step 5 uses the gap over **nonunit** punctures, so that the zero-energy line of $H_{p\bar p}$ is simple. It also proves presence of the dual.
  - In step 6 an absent input gives $T_{q,v}=0$, so its positive defect forces the output space to vanish too. Step 7 is then closure under fusion.
  - Generator energies enter only the final conditional sentence of V5, which PR59 does not use.
  - If the unit alone is present the subcategory is trivial, and step 2 below still applies.
- **⟨1⟩1, meaning of presence.** Passes. In the ordered extraction $H_p=0$ exactly when the bottom tends to infinity, which is the input of PR59.2. Presence refers to one extraction. The proof fixes $\mathcal E$ after extracting.
- **⟨1⟩2.** Passes. The quantifiers are consistent. First extract and fix $\mathcal E$, then $\eta$, then two small gaps of fixed positive length from PR51.5, and only then take the size limit at those windows. PR51.5 is uniform over late sizes on the whole schedule, so it applies to the extraction. The lower bound uses (1) of PR51.1 for a vector state. The mixed inequality would not suffice, and $\Omega_n$ is pure.
- **⟨1⟩QED, full schedule.** Passes. An unbounded bottom on the schedule gives a subsequence on which it diverges. A further extraction there has $H_p=0$, against step 2. The label set is finite. The resulting bound is not effective.
- **PR51.5 as imported.** Its hypotheses are the joint gap, heat growth and (I), and no more. G2 as used there needs V3–V4, the spatial lift A58.2, the exchange A57.1 and the gap. It does not need V5, a unitary endpoint or $H_p\ne0$.
- **Application.** Correct as a conditional remark. PR58 gives the joint gap from the pre-gap estimates and one fixed pair, and PR59.3 then gives survival. In the reflection setting PR48.2 ⟨1⟩1–2 supplies heat growth, (I), (II) and the stress actions before any joint gap. See repairs 6–7.

**Circularity.** None found. PR59.3 rests on V3–V5, M2, PR51.1, PR51.5 and PR59.2. PR51.5 rests on PR51.1–4, V3–V4, M2, G1–G2, P1–P2, A54.2, A57.1 and A58.2. None of these invokes the theorem of PR1, PR47, PR58 or a generator bound.

## Attempted attacks

1. **Product vacuum, $\mathrm{Vec}_G$** ([PR51.6](../../reconstruction/charged-order.md#5-what-this-number-sees-and-what-it-misses)). Labels with $\operatorname{Hom}(Fp,1)=0$ have bottom at least $n$. The rest form $\operatorname{Rep}G$, of dimension $|G|=\mathcal D$. PR59.2 gives the bound $\log|G|$, and $f_n=\log\mathcal D$ exactly, so the bound is attained. PR59.3 does not apply because the joint gap fails.
2. **Product vacuum, Fibonacci.** The present labels are $1$ and $\tau\boxtimes\bar\tau$, which are **not** closed under fusion, although heat growth and (I) hold. So closure in ⟨1⟩1 really needs the joint gap. PR59.2 still applies with the generated subcategory, which is all of $\mathcal Z$.
3. **A single state in every sector.** Let all excitations and all nonunit punctures diverge. PR59.2 gives $f\to0$ for the windows and for the gaps, against $f+f'=2\log\mathcal D$. Heat growth and nonnegativity exclude this for nontrivial $\mathcal C$, without (I) or PR51.5.
4. **Only $\{1,f\}$ present for $\mathrm{Vec}_{\mathbb Z_2}$,** with $f$ the fermion. This subcategory is its own centraliser, of dimension $\mathcal D$. PR59.2 and the sum rule alone allow it, with $f_n\to\log2$ on every fixed pair. Only PR51.5 excludes it, so that import is doing real work.
5. **Hidden phase** ([PR15](../../reconstruction/coexistence.md)). Condition (I) fails, so PR59.3 is silent. PR59.2 applies and is harmless. I did not find out whether (I) can be weakened.
6. **Arbitrary contractions with exponential cost, and windows shrinking with size.** The first is covered by P1–P2 as above. The second is not claimed, and the proof never needs it.
7. **Check of (1) on $\mathrm{Vec}_{\mathbb Z_2}$.** For $\mathcal E=\{1,e\}$ the average is the pinching by the parity of $X$. Both constants in (1) equal two, as claimed.

A search of the studies and register found no reviewed control with the joint gap, heat growth and (I) but a missing label.

## Proposed supplement S1, a fixed threshold

*Proposed by the referee. It needs its own independent review and is not part of the verdict.*

**Inputs.** The setup of PR59.2, meaning rings with a generating site containing the unit, $D_n\ge0$, a unit zero vector $\Omega_n$ in the unit copy and joint heat growth. A size sequence and a full fusion subcategory $\mathcal E\subseteq\mathcal Z$ such that the bottom of $D_{p,n}$ tends to infinity for each simple $p\notin\mathcal E$. Four consecutive arcs $I_1,J_1,I_2,J_2$ of fixed positive angular length, rounded to cells. Write $f_n(I)$ and $f_n(J)$ for the number of PR51.1 in the state $\Omega_n$ with windows $I$ and with windows $J$.

**Output S1.** (a) $\liminf_nf_n(J)\ge\log\dim\mathcal E'$. (b) $\dim\mathcal E\ge\mathcal D$. (c) If $\mathcal E\ne\mathcal Z$ then $\liminf_nf_n(J)\ge\log2$. (d) Assume also the joint gap and (I) on every proper arc for a fixed finite-range interaction. If one fixed pair has $\limsup_nf_n(J)<\log2$ on the full schedule, every puncture has bounded lowest energy at late sizes. PR51.5 is not used.

**⟨1⟩1.** For all late $n$, $f_n(I)+f_n(J)=2\log\mathcal D$.

**Proof.** The four words satisfy (F) at late sizes. After recutting, $N'$ and $M'$ with the trace $\tau_{N'}$ are the algebras $M$ and $N$ with the trace $\tau_M$ of the partition with windows $J$. Hence $f'_n(J)=f_n(J)$. Use PR51.1 (1) for the vector state.

**⟨1⟩2.** $\limsup_nf_n(I)\le\log\dim\mathcal E$ and $\limsup_nf_n(J)\le\log\dim\mathcal E$.

**Proof.** Apply PR59.2 to each pair. The complementary gaps of either pair have positive length.

**⟨1⟩3.** Assertions (a) and (b) hold.

**Proof.** By ⟨1⟩1 and the first bound of ⟨1⟩2, $\liminf_nf_n(J)\ge\log(\mathcal D^2/\dim\mathcal E)$. This is $\log\dim\mathcal E'$ by A78.1 (1). Adding both bounds of ⟨1⟩2 gives $2\log\mathcal D\le2\log\dim\mathcal E$.

**⟨1⟩4.** Assertion (c) holds.

**Proof.** A simple outside $\mathcal E$ has positive squared dimension, so $\dim\mathcal E<\mathcal D^2$ and $\dim\mathcal E'>1$. Thus $\mathcal E'$ contains a nonunit simple, of dimension at least one, and $\dim\mathcal E'\ge2$. Use (a).

**⟨1⟩5.** Assertion (d) holds.

**Proof.** Suppose the bottom of some fixed $p$ is unbounded on the schedule. Pass to sizes on which it diverges, then to an extraction of V4, available by M2. By V5 the present labels form a full fusion subcategory $\mathcal E$. Every absent label has bottom tending to infinity, and $p$ is absent. By (c), $\liminf_nf_n(J)\ge\log2$ on this extraction, against the hypothesis. The label set is finite.

**⟨1⟩QED.** Steps 3–5 are the four assertions.

**Use.** If PR58.1 is accepted, the same fixed pair with $\limsup_nf_n<\log2$ first gives the joint gap and then, by (d), survival. At the threshold $\log2$ the application in PR59 is then independent of PR51.5. For the larger threshold of PR58.2, or for a criterion with no order test, use PR59.3. Attack 1 shows that (a) and (b) are sharp.

## Repairs requested

None changes a hypothesis or a conclusion.

1. **§1 ⟨1⟩3 ⟨2⟩1.** Say that $\mathcal E'$ is a full fusion subcategory before applying A78.1 to it. The reason is naturality, the hexagons and bending, as in [S1 of the A78 review](../present-dimensions.md#supplement). Also cite G1 ⟨1⟩3–4 for the directness of the charge decomposition, which the definition of $P_{\mathcal E}$ needs.
2. **§2 ⟨1⟩1 ⟨2⟩1.** Name the chart. Put the common cut at a fixed interior point of the gap before $X$, recutting the G1 presentation by A54.2 ⟨1⟩4. Take a fixed collar of the right window clear of the cut and the left window. Use the charged row of P2 (3) with both exterior energies zero, and (H) for $p$ and $\bar p$. State the choice of near-maximising contractions.
3. **§2 ⟨1⟩2.** Replace "dualise (1)" by a direct application of (1) to the positive density $w_n\in M_n$.
4. **§2 ⟨1⟩QED.** Display the constant $\tfrac12(1+\log\dim\mathcal E')$.
5. **§3 Output and QED.** Say "for all sufficiently large sizes", since $K_{p,n}$ can be empty at small $n$. State that the bound is not effective. Note at ⟨1⟩1 that closure fails without the joint gap, by attack 2.
6. **Application.** State the schedule. In the reflection setting the order threshold and the unit purity are needed on all sufficiently large even sizes with $\mathcal D>1$. Only the half-turn test may be restricted to multiples of 40.
7. **Application, last sentence.** "The original upper bounds for the even-ring examples" names no example or bound. Cite the studies or delete it. I did not check it.
8. **Header and scope.** Add the author line, the dependency list and a scope paragraph, including that (II), (III), reflection and any rate are not used or claimed. The symbol $Y$ denotes both the site and a window word, and $L_z$ collides with the bend $L_X$ of A1.

## Scope of acceptance

Accepted are PR59.1 for every unitary fusion category under (F), PR59.2 on its stated inputs at fixed windows, and PR59.3 under the joint gap, joint heat growth and (I), given PR51.5 at the hash above. The result constructs no interaction and proves none of its three analytic hypotheses. PR0 stays open. Not decided here are whether (I) is necessary for survival, any rate or explicit energy bound, and any statement for windows that shrink with the size.
