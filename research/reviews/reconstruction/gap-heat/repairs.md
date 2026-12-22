# Independent review of the PR140 repairs

22 December 2026

Signed GPT-6.2 Sol

Repository revision **046b72ce65eeda626b9062525bcbbe14250855eb**

Reviewed [research/reconstruction/gap-heat/README.md](../../../reconstruction/gap-heat/README.md) by Claude Opus 5.6. SHA-256 **47329d720b60cad31f0aa3310371f983296dee2a4a2284419af5453835e949e8**, verified before review and immediately before signing.

## Verdicts on this hash

| Output | Verdict | Scope |
|---|---|---|
| PR140.1 | ACCEPTED | Both run bounds under (R). |
| PR140.2 | ACCEPTED | Reflection, reducing blocks, common subtraction and the density on the all-one block. |
| PR140.3 | ACCEPTED | Items 1–6 as precisely stated, including the all-two **summand** in item 6, and the category dichotomy. Inheritance of (III) is conditional. |
| PR140.4 | ACCEPTED | Each fixed bias passes (H), with one common gap constant and threshold. The unit heat is unbounded across the family at every aspect. |
| PR140.5 | ACCEPTED | Equivalence, joint count and repaired second-eigenvalue corollary. |
| Fibonacci instances | ACCEPTED | On the analytic inputs of PR14 F-A, with equal rates for (III). |
| Prose | WORDING REPAIRS REMAIN | Specify the common ground subtraction, the all-two summand and the direction of the free-energy difference. |

## Repairs and earlier findings

I verified the earlier study SHA-256 **1b4084cb1d3592c3d4a1d121864066fb74c608bd11058d88dd13945cc38253df** and the [first review](review.md) SHA-256 **bf8fab5ccb6cb745b70a3cdf299354b47bf82adc45177248983b95bac312ec9a**. The full diff matches (a)–(d), with one additional change to the opening metadata giving the first-review and all-reports links.

| Repair | Verdict |
|---|---|
| (a) PR140.5 cutoff | Correct. The half-margin puts the inclusive count strictly below the second eigenvalue, with multiplicity. |
| (b) PR140.3 locality and heat | Correct. The bound at fixed epsilon tends to zero, and the complementary-cell projection proves item 6 for the joint word algebra. |
| (c) Dimension source | Correct. The unit row of A60.1 applied to the vector in A52.1 gives the claimed identity. |
| (d) Prose | Corrected in substance. Three scope or wording changes remain below. |

| Earlier finding | Status on this hash |
|---|---|
| 1. Inclusive cutoff | Resolved in PR140.5 ⟨1⟩6. |
| 2. Finite-size gain, retained tests and preparation limit | Resolved. The statement specifies conditional (III), bounded bottoms, the size-first limit and an upper bound on mixed heat. |
| 3. Fibonacci hypotheses and PR15 multiplicities | Resolved. Both applications have the stated scope. |
| 4. G1 and sub-bulk cutoffs | Resolved. G1 uses the full even joint schedule and its cutoff limit assumes convergence of the gain. The example leaves the sub-bulk test with (P) open. |
| 5. Free energy and pressure interpretation | Partly resolved. The signed difference, residual entropy and count consequence are correct. “Exceeds” gives the wrong direction. |
| 6. Vacuum access and PR137 | Resolved in the numbered statement and its proof. The heading and §7 should use the same summand and word-algebra scope. |
| 7. Selection and failed approach | Resolved. The text gives separate routes to (H) and confines the failed count argument to the flat level. |

## Independent checks

- **PR140.1 ⟨1⟩1–4.** I recomputed the open-block bound using a top eigensummand, even repetition count and a fixed even padding word containing every simple. Exactly $r+2q$ bonds lie outside the $r$ blocks. Dividing by $r$ leaves $cf+J$ at fixed $c,q$. The two end strands of a proper run add only $B$ bonds. Counting them gives $|\beta-m/2|\le1$, including the two whole-cell-free cases.
- **PR140.2 ⟨1⟩1–6.** I expanded the two cup contractions. They select $R_a$ at the input and $R_b^*$ at the output, giving $R_aR_b^*$ in that order. The embedded $X$ has the copy-one inclusions on all exterior legs. Thus $S^\sharp(\Sigma)=(R_1-R_2)(R_1-R_2)^*$ and it annihilates $R^\sharp$. The two diagonal contractions give a standard symmetric cup. For the seam check, (T) transports the inclusion of the moved strand word through the cap and cup. Naturality moves its transpose through the half-braiding, and the inclusion of the stationary word passes by postcomposition. The recut therefore intertwines the old and new type embeddings. A cut at a change edge exposes all runs with their original bond parities. The recut argument uses A1 for arbitrary objects, so the use of strand boundaries needs no vacancy in a single strand. The scalar term is $-2\mu k$. The sum of the run errors is at most $k(3J+|f|+1)$, yielding $nf-k$. The constant blocks give the claimed common top and centred spectra. On copy one the scalar changes in the two terms defining each $h_j$ cancel. [A1–A2](../../../annulus-lattice.md#2-results) · [A24 §1](../../../turned-strip.md#1-the-cut)
- **PR140.3 ⟨1⟩1–6 and ⟨1⟩QED.** The primitive self-dual fusion matrix has unit Perron coefficient $1/\mathcal D$. I took the auxiliary size to infinity at fixed microscopic $T=bn$ in ⟨1⟩2. The weighted lower bound is $\mathcal D e^{-ba_n}$ after centring. The simple weight-one vacuum and the gap give the upper bound $1+e^{-(b-1)g}\sup_n W_n(1)$, where $W_n(1)=\sum_z d_z\operatorname{Tr}e^{-D_{z,n}}$. One sufficiently large fixed $b$ gives $a_n\ge \log\mathcal D/(2b)$ eventually. At the two lengths $l=n,2n$ I used input heat at $b,b/2$, and the count with $k$ changes is bounded by $2\binom{2l}k$. The mixed relative error is $O(n e^{-bn})$ and the all-one relative error is $O(N_l^{-1})$. At the same microscopic time the bulk exponent cancels and $N_{2n}/(\mathcal D N_n^2)\to1$. Every puncture eventually has a nonzero all-two block. T-B gives (II), and the unchanged ground and density on the all-one block preserve the entire test vector of (III). The dichotomy is exhaustive since an (R), (G) datum either already fails (H) or is a seed for doubling. [PR49 §2](../../../reconstruction/variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences) · [PR129 §1](../../../reconstruction/rg/scale.md#1-a-lower-heat-bound-and-a-nontriviality-test)
- **PR140.3 ⟨1⟩7.** I checked the ordinary joint Gibbs restriction in PR1 (I). Its density commutes with the represented arc projection $e$ because the full Gibbs state is invariant under the local unitary $2e-1$. The restricted vacuum density is supported on $e$. Hölder gives the claimed bound because the restricted vacuum has trace one. With $M_n=\sum_z\dim K_{z,n}$, the exact all-two heat is $e^{-ba_n}M_n$. Each mixed string has heat at most $e^{-ba_n-bnk}$ times its dimension. The corrected factor cancels the all-two factor in the probability estimate. The all-one contribution is bounded at this fixed $b$, and its ratio to the full heat tends to zero since $M_n\ge N_n$ and $a_n\le K$. Thus the trace goes to zero for each fixed $0<\epsilon<1$ before the limit in $\epsilon$. [PR1 §2](../../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input)
- **PR140.3 ⟨1⟩8.** I checked the joint representation and the uniform quantifier in the Lamport argument below. An operator from the word algebra is represented by one categorical word endomorphism jointly over the punctures and preserves those punctures. Its action may change strand types within the word.
- **PR140.4 ⟨1⟩1–3.** I recomputed the centred contributions. The flat suppression for fixed $x<f$ is Gaussian in $n$ and dominates $N_n\le d_Y^n$. The mixed contribution is $O(n e^{-n(b-\log d_Y)})$ at $b>\log d_Y$, uniformly in $x$. To prove divergence at any fixed $b$, choose one sufficiently large even $n$ first, then take $x$ close to $f$ at that length. The common gap constant and threshold are independent of $x$.
- **PR140.5 ⟨1⟩1–6.** Convex even-lattice slopes are increasing and the linear upper bound prevents any slope exceeding the asymptotic upper growth rate. Their limit equals $u(T)$ by averaging, and root monotonicity gives the upper estimate on $u(T)$ at a sampled length. I checked the sign of the bulk centring in (4), the bounded-aspect choice in ⟨1⟩3 and the multiplicity bound in ⟨1⟩4. In ⟨1⟩5 the common $T=bn$ gives pressure cost at most $C_0/b$. The largest sample $m\le n/\lambda$ has $m>n/(\rho\lambda)$ by the successor bound and $m\le n/2$. So its aspect is in $[b\lambda,b\rho\lambda]$, the low contribution is at most $M e^{b\rho\lambda K}$ and the tail is contracted by at least the factor in (5). Induction at sampled $n$ bounds every tail from finitely many starting terms. The estimate then holds at every late even $n$. In ⟨1⟩6 the strict inequality $a_m+\epsilon/2<a_m+\epsilon$ leaves at most one eigenvalue below or equal to the smaller cutoff. The infinite even bounded-ratio sequence is understood as in (N).
- **§1 dimension identities.** At the unit coordinate, A52.1 gives $(C\mathbf d)_1=\mathcal D$ and A60.1 gives $(C\mathbf d)_1=\mathcal D^{-1}\sum_z d_z^2$. A60.1 ⟨1⟩2 for the identity on the seam word with trivial side, resolved into simple seams, gives $\mathcal D\operatorname{Tr}_{Y^n}(1)=\mathcal D d_Y^n$ for the dimension-weighted trace. [A52 §1](../../../turned-ring.md#1-changing-the-direction-of-the-trace) · [A60 §1](../../../cup-pressure.md#1-the-weight-of-the-unit-coordinate)

I checked the cited results as inputs. PR129's heat extension substep uses (H), T-A and T-B, independently of the gap in the rest of S1. PR14 F-A supplies the two strict margins using A48.2, A53.2 and A56.1, then PR10 T-C gives (G) and (H). F-A also gives (III) at equal rates with the reviewed R63.1 scope and rate transfer. PR15 retains (H) by T-C and its all-unit string is $\operatorname{Hom}(Fz,1)$ at puncture $z$. PR137.7 constructs its limiting space using joint heat growth and a common extraction, with the unit gap for that result. Its operators are taken from the commutant of the exterior word algebra. The doubled chain already has divergent joint heat at each fixed aspect and fails the growth hypothesis. [PR14 F-A](../../../reconstruction/families.md#1-a-family-on-both-sides-of-loop-value-two) · [PR10 T-C](../../../reconstruction/pressure.md#3-two-strict-purity-tests) · [PR15](../../../reconstruction/coexistence.md) · [PR137.7](../../../reconstruction/charged-recovery/component.md#8-the-reachable-space-does-not-depend-on-the-arc) · [PR130 G1](../../../reconstruction/rg/scale-check.md#g-testing-only-finitely-many-ordered-levels-at-each-size)

I read the cited transfer and Fibonacci arguments for scope and did not re-prove the imported lattice comparison theorems, the external analytic inputs, the transfer-row variant of G1 or PR137. I did not assess literature priority or the open questions in §7. No numerical diagnostics were run.

## Remaining findings and repairs

1. **Wording, introduction and PR140.2 ⟨1⟩6.** “Same ground energies” can be read puncture by puncture. Say “the same common ground subtraction.” The added flat block can affect the puncture bottom if the old bottom lies above it.
2. **Wording, PR140.3 item 6, ⟨1⟩8 and §7.** Say “the all-two summand is inaccessible to proper-arc word operators.” Its energy can coincide with a level of the all-one block. The numbered statement already specifies the summand.
3. **Wording, §6 definition before PR140.5 ⟨1⟩1.** Replace “exceeds” with the equality “the free-energy density is $-f-u(T)/T$.” In particular, its difference from $-f$ is nonpositive.

No fatal findings or proof gaps remain in the numbered outputs.

**Inputs.** PR140.2 ⟨1⟩6 and PR140.3 ⟨1⟩3 with $x=f$, PR1 §1 and A2 item 1 for the doubled cell $Y^\sharp$, and PR140.5 ⟨1⟩1–2. **Output.** The three wording repairs in the scopes stated above.

**⟨1⟩1.** The common minimum of the uncentred Hamiltonian remains $-\Lambda_n$.

**Proof.** PR140.2 ⟨1⟩6 gives $\Lambda_n^\sharp=\Lambda_n$, attained in the unit puncture. For each nonempty puncture the new centred bottom is $\min(\min\operatorname{spec}D_{z,n},a_n)$, since the mixed block lies at least $2n$ above $a_n$.

**⟨1⟩2.** For each fixed proper arc $J_0$, the all-two projection kills every proper-arc word output $O\Omega_n$ for all large even $n$, at a threshold independent of $O$.

> **⟨2⟩1.** For each sufficiently large $n$ there is a projection $p$ in the complementary arc algebra which tests type one on one strand.
>
> **Proof.** The complement has an open subarc of positive length. Choose a whole doubled cell inside it, away from the seam. The endomorphism $q_1\otimes 1_{u^\sharp}$ in $\operatorname{End}(Y^\sharp)$ extends by identities to the complementary word. PR1 §1 represents it jointly over all punctures. The geometric threshold depends on the arc alone.
>
> **⟨2⟩2.** $pO\Omega_n=O\Omega_n$ for all $O\in\mathcal A^\sharp_n(J_0)$.
>
> **Proof.** A2 item 1, applied to the doubled cells, gives $pO=Op$ on each puncture, hence jointly. The all-one ground from PR140.3 ⟨1⟩3 is fixed by $p$. Take the maximum of the geometric and ground thresholds.
>
> **⟨2⟩3. QED.** The all-two projection kills those outputs.
>
> **Proof.** Its range lies in the kernel of $p$ by orthogonality of the type projections. Apply ⟨2⟩2.

**⟨1⟩3.** The free-energy density is $-f-u(T)/T$.

**Proof.** By PR140.5 ⟨1⟩2, the logarithms of $W$ and $F_1$ differ by at most $2\log\mathcal D$. The difference divided by $n$ vanishes. By the definition of $u(T)$ and ⟨1⟩1 of PR140.5, $-(nT)^{-1}\log F_1(n,T)\to -f-u(T)/T$, with $u(T)\ge0$.

**⟨1⟩4. QED.** The three replacements have the asserted scope.

**Proof.** Apply ⟨1⟩1 to the introduction, ⟨1⟩2 to the item heading and §7, and ⟨1⟩3 to the free-energy sentence.
