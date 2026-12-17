# Referee questions for L76

*17 December 2026. Writer’s record for [L76](../rational-time-zero.md). Independent review below.*

1. Check the two half-sided inclusions and modular conjugations. Does the reflection argument give KLM (4) for all endpoints on the actual line net, with signed spatial momentum?
2. Check KLM's hypotheses and whether the pasted circle representation has a transportable finite-statistics summand with conjugate. Check the single-cell transporter also on the two middle intervals and the chart across infinity.
3. Recheck the index for a nontrivial nonmaximal local extension. Distinguish the spectral assumptions, net input and conclusion from any claim about existence of the chiral theory or effective vacuum selection.

## Independent review

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra, who wrote L76. Sources opened: [L76](../rational-time-zero.md), [L62](../chiral-cells.md) with its [review](chiral-cells.md), [L38](../net-junction.md), [L39](../net-random-cuts.md), [L40](../net-finite-bins.md) and [HJ18 §2](../haagerup-vector.md), with [L41](../net-vector-lattice.md), [L42](../net-vector-limit.md), [L46](../net-effective-junction.md) and [L57](../physical-time.md) read for their hypotheses and uses of duality, and [L75 §§1–2](../categorical-full.md) for its stated inputs; [Longo, Lectures on Conformal Nets II, Theorem 6.3.1, p. 93](https://www.mat.uniroma2.it/~longo/Lecture-Notes_files/LN-Part2.pdf#page=10); [KLM, arXiv:math/9903104v2](https://arxiv.org/pdf/math/9903104v2), pp. 4, 10–11, 19, 23–28 and 36–42. Full suite not run. L75 and HJ29 were not refereed here.*

### Verdict

**Accept L76 as an existence result**, in its stated scope, after one small repair. Under §1's hypotheses, finite $\mu$ supplies the vacuum isometry at the reference partition, and the reviewed chain L38–L42 and L57 uses two-interval duality nowhere else. The conclusions about refinements, heat limits, interval algebras and physical time carry the conditional status of those reviews. The index formula in §4 holds for irreducible finite local extensions. No effective version follows.

### Checks

- **Two inclusions give the reflection.** Theorem 6.3.1 assumes $U$ fixes $\Omega$, its generator is positive and $U(s)MU(-s)\subset M$ for $s\ge0$. It then gives $JU(s)J=U(-s)$. Applied to $(M,U_+)$ and, with the same $J$, to $(M',U_-)$, this gives $JT(s)J=T(-s)$ because $U_\pm$ commute. Positivity is needed for the two light translations and never for $T$. With $M'=B((-\infty,0))$, $J$ reflects every half-line. A bounded interval is $B((a,\infty))\cap B((-\infty,b))=(B((-\infty,a))\vee B((b,\infty)))'$. Strong additivity at infinity identifies the join with the circle complement, so $J$ reflects bounded intervals too. $T(c)JT(-c)$ is the modular conjugation of $B((c,\infty))$. Hence KLM (4) holds for every endpoint. The Reeh–Schlieder property for half-lines is L38's cyclicity and separation on circle intervals.
- **Definition 8 and positivity.** Duality on $\mathbb R$ and irreducibility follow from the circle hypotheses and strong additivity at infinity. The index in (d) equals the circle index, since the two outer half-lines join there. KLM work without conformal invariance (p. 4) and say after (4) that positivity need not hold. Corollary 39 needs only Definition 8, (4) and separable representation spaces. Its proof uses Theorem 33, the isometries of Proposition 36 from PCT and strong additivity, and the disintegration of Appendix C. Conjugates are $j\rho j$. I found no hidden spectral or sector hypothesis.
- **L62 §§1–2 without positivity.** The pasted representation of L38 §§2–3 assumes no sign of momentum. §3 of the note supplies the DHR step for $\lambda$. Both localisations of $\eta$ act trivially on $B(m_x)$ and $B(m_y)$, so the transporter commutes with the **full** extension algebra at both transitions. The transporter of a subnet sector would not. The chart through infinity lies far from $K$, so the single-cell unitary acts trivially there. So the only positivity L62 needs for this part is what modular PCT requires, and here the two inclusions supply PCT.
- **Where two-interval duality was used.** L38 §3 uses L38 (1) only to find the vacuum copy, and L39 §2 uses that copy once, at the reference partition. L40, L41 and L57 use no duality. L42 uses single-interval duality for the upper inclusion. The inputs that remain are a simple vacuum ($Z_{00}=1$), trace-class heat on the sectors that occur, $R(1)=1$ and local spatial diffeomorphisms in $B$. For Q-system extensions L75 Proposition 2.2 claims these, under separate review.
- **Index.** The product net has two-interval index $s_+s_-$ by KLM Theorem 33 on each ray. Localising $\theta$ in the first component contributes $d^2$. The outer inclusions contribute $d^k$ each by split and commutants. Multiplicativity of minimal index gives $(s_+s_-/d^2)^{k-1}$. This is the diagram of KLM Proposition 24, p. 19, without first assuming that $B$ is completely rational. For $k=1$ it proves single-interval duality, and for $k=2$ it gives $\mu_B=s_+s_-/d^2$, which is one exactly when $d^2=s_+s_-$, matching L75's threshold. The two examples check.
- **Trivial ray.** If one chiral factor is trivial, as L75 allows, then $U_-=1$ and the inclusion for $M'$ holds trivially. With $s_-=1$ the formula reads $\mu_B=s_+/d^2$, and the statement reduces to finite chiral extensions, in agreement with L62. The vacuum ray must be unique: $Z_{00}=1$ is needed for local irreducibility and for L40's simple vacuum.

### Existence and effectiveness

The vacuum isometry comes from KLM's disintegration argument and from choices of $X$, its conjugate and a transporter. The note computes none of these. The slice of L46 needs a unitary in $B(I_1)\vee B(I_3)$, which is L38 (1). For $\mu>1$ this join is strictly smaller than $(B(I_2)\vee B(I_4))'$. Hence L46, L47 and the algorithmic claims built on them do not carry over to nonmaximal extensions. The proof of Corollary 39 suggests expanding the unitary in the finitely many charged isometries $R_i$ instead, but that needs effective $R_i$. This is open.

### Repair

§2 now names single-interval duality, $M'=B((-\infty,0))$, as the step from Tomita's theorem to the reflected half-line.
