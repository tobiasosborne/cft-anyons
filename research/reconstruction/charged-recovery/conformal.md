# Does the reconstruction theorem need the preparation condition?

*22 December 2026. PR137, §15, by Claude Opus 5.6. Review status is in the [guide](README.md#status) · [Survival](survival.md) · [Vacuum component](component.md)*

The conditional theorem of [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input) assumes the local preparation test (I) on the full joint lattice comparison. [PR137.7–9](component.md) instead give a space $H^0=QH$ carrying every charge, on which the local density conclusion of that test holds. Here the later steps of PR1 are run on $H^0$.

**Result.** For a nontrivial fusion category, conditions (H), (G), (II) and (III) give all conclusions of PR1 on $H^0$. The preparation condition decides only whether $H^0$ is the whole space of bounded-energy states.

**Mechanism.** The projection $Q$ lies in every local algebra and commutes with all of them. So it splits every local structure into two parts, and the part containing the vacuum satisfies the conclusions that (I) was used to obtain.

## 15. The reconstruction on the reachable space

**Inputs.** The setting of [§1](survival.md#1-setting) for a nontrivial unitary fusion category $\mathcal C$, with (H), (G), and conditions (II) and (III) of PR1 §2 for one speed $v>0$. Neither (I) nor a separate bound on lowest charged energies is assumed. Take a common extraction as in [§10](component.md#10-unitary-charged-operations-on-the-reachable-space). Further selections for countably many bounded families are allowed. Write $M_p=\operatorname{Hom}(1,Fp)$ and
$$
 H^0=QH=\bigoplus_pH^0_p,\qquad
 \mathcal H^{0,\rm cl}=\bigoplus_pH^0_p\otimes M_p,\qquad
 \widehat Q=\bigoplus_pQe_p\otimes1_{M_p}.
$$

**Output PR137.10.** Read the conclusions of the conditional reconstruction theorem of PR1 §2 with $H^0_p$ for $H_p$, the restrictions $N^0$ of the word net to $H^0_1$ and $\mathcal B^0$ of the height net to $\mathcal H^{0,\rm cl}$, and $D/v$ restricted to $H^0$ for the physical Hamiltonian. They all hold. Explicitly:

1. Every puncture is present. Each open arc prepares a dense set in each $H^0_p$ from the vacuum. Local operations on $H^0$ have bounded lattice representatives with full output convergence, adjoints and fixed real-time products. For $t>0$, $e^{-tD}Q$ is the trace-norm limit of $q_ne^{-tD_n}$ for bounded words $q_n$ supported in any one prescribed arc.
2. $N^0$ and $\mathcal B^0$ are conformal vacuum nets on the cylinder with this Hamiltonian. Their two ray central charges agree between the two nets, are given by PR1 (7), and at least one is positive.
3. $[\mathcal B^0(I):\pi N^0(I)]=\mathcal D$, $\mu_{N^0}=\mathcal D^2$ and $\mu_{\mathcal B^0}=1$. The simple transportable localised sectors of $N^0$ with finite statistical dimension are the $H^0_p$, with braided category $Z(\mathcal C)$. Localisation is in bounded line intervals, or by the Minkowski criterion of D3.
4. The oriented inclusion $\pi N^0\subset\mathcal B^0$ determines $\mathcal C$ up to monoidal equivalence, and the seam representations on $\bigoplus_qH^0_q\otimes\operatorname{Hom}(d,Fq)$ fuse as in PR9. As in S-D, every separable locally normal representation of the cut net of $\mathcal B^0$ whose restriction to $N^0$ is a direct sum of the line sectors in 3 is a direct sum of simple seam representations. This is a relative classification.

**⟨1⟩1.** The following facts hold on $H^0$.

- (a) $D|_{H^0}\ge0$ has finite multiplicities, trace-class heat with (H), simple zero energy on the whole sum with vector $\Omega$, and gap $g$. Every $H^0_p$ is infinite-dimensional.
- (b) $\mathcal A^0(J)=\mathcal A(J)Q$ is an isotone, local, inner continuous net of von Neumann algebras with the propagation inclusion. Its elements are implementable jointly in all punctures by words. $\Omega$ is separating for each $\mathcal A^0(J)$, cyclic for each $\mathcal A^0(J)'$, and restriction to one $H^0_p$ is a normal isomorphism.
- (c) Endpoints have unique simultaneous families on $H^0$ satisfying A70.1 and A70.3, with unitary endpoints in every arc for every $p$. $N^0(J)$ is properly infinite.
- (d) A bounded map $H^0_1\to H^0_p$ intertwining all arcs whose closure avoids a point is zero for $p\ne1$ and scalar for $p=1$. $N^0$ is strongly additive.
- (e) For separated arcs the product extends to a normal homomorphism $\mathcal A^0(I)\bar\otimes\mathcal A^0(J)\to\mathcal A^0(I)\vee\mathcal A^0(J)$, faithful if both are factors.

**Proof.** (a) is (H), (G), $Q$ commuting with $D$, PR137.8(b) and PR137.9(b). (b) is L83.3, PR137.7, and PR137.9 ⟨1⟩1 and ⟨1⟩3. (c) is PR137.9 ⟨1⟩2, ⟨1⟩5 and ⟨1⟩7. (d) is PR137.9 ⟨1⟩8. For (e), [P3](../separation.md#3-multiplication-on-separated-arcs) uses only (H) and L83.3 and gives a normal homomorphism $m$ on $\mathcal A(I)\bar\otimes\mathcal A(J)$ with $m(Q\otimes1)=m(1\otimes Q)=Q$. So $m(Q\otimes Q)=Q$. Restrict $m$ to the corner by the central projection $Q\otimes Q$, and take ranges in $H^0$. Faithfulness for factors is as in P3 ⟨1⟩4.

**⟨1⟩2.** [Q1–Q4](../wave.md) hold on $H^0$ with energy span $\mathcal V^0=Q\mathcal V$ and algebras $\mathcal A^0(I)$. The energy is $D/v$, and the times in (W+) are $av,tv$ as in PR1 §2 ⟨1⟩2. For an eigenvalue $e$ of the limiting energy let $R_e$ be its spectral projection. The limiting modes are first defined only by their matrix blocks $R_{e'}E_mR_e$.

> **⟨2⟩1.** Steps ⟨1⟩1 and ⟨1⟩2 of Q1 hold on $H$ and $\mathcal V$. They give the blocks of every $E_m$, the vacuum columns, and for smooth $g$ of small support the smoothed fields $E_g(f):\mathcal V\to H$ with Q1 (2) in a proper arc $I$ that contains the propagation collar of $\operatorname{supp}f$. Moreover $R_{e'}E_g(f)R_e=\widehat g(e'-e)\sum_m\widehat f_mR_{e'}E_mR_e$ with $\widehat g(x)=\int g(s)e^{isx}ds$.
>
> **Proof.** The two steps use (II), (III), the ordered heat comparison, propagation, L78.3 (4) and L83.3 (5). They use neither separation nor density of prepared vectors. The affiliated extension at the end of Q1 ⟨1⟩2 is defined on the span of $\mathcal A(I)'\mathcal V$, which contains $\mathcal V$. The block formula is the smoothing of an entry between two eigenvectors. The sum over $m$ converges by (II) and the rapid decay of $\widehat f$.
>
> **⟨2⟩2.** $E_g(f)Q=QE_g(f)$ on $\mathcal V$, and $R_{e'}E_mR_e$ commutes with $Q$ for all $m,e,e'$.
>
> **Proof.** Let $\operatorname{supp}f$ be short. $Q$ lies in $\mathcal A(I)'$ by PR137.7 and preserves $\mathcal V$. For $\xi,\eta\in\mathcal V$, Q1 (2) with $Y=Q$ and then with $Y=1$ on the input $Q\xi$ gives $\langle\eta,QE_g(f)\xi\rangle=\langle E_{\bar g}(\bar f)\eta,Q\xi\rangle=\langle\eta,E_g(f)Q\xi\rangle$. For the second claim fix $e,e'$ and choose a nonnegative $g$ of integral one supported so close to zero that $\widehat g(e'-e)\ne0$. Since $Q$ commutes with $R_e$ and $R_{e'}$, ⟨2⟩1 shows that $\sum_m\widehat f_mR_{e'}E_mR_e$ commutes with $Q$ for every short $f$. A finite smooth partition writes $e^{2\pi imx}$ as a sum of short functions.
>
> **⟨2⟩3.** Let $X:\mathcal V^0\to H^0$ be symmetric with $\langle X\eta,Y\xi\rangle=\langle\eta,YX\xi\rangle$ for $\xi,\eta\in\mathcal V^0$ and all $Y\in\mathcal A^0(I)'$. If $X\Omega=0$ then $X=0$.
>
> **Proof.** Put $\xi=\Omega$. Then $X\eta$ is orthogonal to $\mathcal A^0(I)'\Omega$, which is dense in $H^0$ by ⟨1⟩1(b).
>
> **⟨2⟩4.** On $\mathcal V^0$ the smoothed fields satisfy Q1 (3), and $R_{e'}E_mR_eQ=0$ unless $e'-e\in\{m,-m\}$.
>
> **Proof.** By ⟨2⟩2 the smoothed fields map $\mathcal V^0$ into $H^0$. An operator $Y\in\mathcal A^0(I)'$ on $H^0$, extended by zero, commutes with $\mathcal A(I)$ because $Q$ is central for it. So Q1 (2) holds on $\mathcal V^0$ for the reduced algebras. For real $f,g$ and small times the difference of the two sides of Q1 (3) is a real symmetric field of this kind on one enlarged arc, by L83.3 (6). It kills $\Omega$ by the vacuum columns in Q1 ⟨1⟩1. By ⟨2⟩3 it vanishes on $\mathcal V^0$. Complex linearity gives (3) for all short $f$ and all small $g$. Now fix $e,e'$, take blocks in (3), choose $g$ as in ⟨2⟩2 and use a finite partition of $e^{2\pi imx}$. This gives $\big(\cos((e'-e)u)-\cos(mu)\big)R_{e'}E_mR_eQ=0$ for all $u$ in an interval about zero.
>
> **⟨2⟩5.** The blocks define operators $E_m:\mathcal V^0\to\mathcal V^0$ with adjoint partners $E_{-m}$ and $\|E_m1_{[0,K]}(D/v)Q\|\le C'(2+K+|m|)^2$. The unsmoothed fields $E(f)$ satisfy Q1 (2) on $\mathcal V^0$ for $\operatorname{supp}f\Subset I$ and $Y\in\mathcal A^0(I)'$.
>
> **Proof.** By ⟨2⟩4 an input of energy $e$ has output only at $e\pm m$, so the full column is a finite sum of blocks and lies in $\mathcal V^0$ by ⟨2⟩2. (II) at the cutoff $K+|m|+1$ bounds the finite coordinate blocks. The sums over $m$ converge in norm on each bounded input band. In the smoothed (2) of ⟨2⟩4 let the support of a nonnegative $g$ of integral one shrink to zero, after the size limit. On a fixed eigenvector each mode is multiplied by at most two numbers $\widehat g(\pm m)$ of modulus at most one, which tend to one. Dominated convergence over $m$ gives the unsmoothed (2).
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** ⟨2⟩4–5 are the output of Q1 on $H^0$. The proofs of Q2, Q3 and Q4 start from this output. Beyond it they use the simple zero energy, finite multiplicities and the nontrivial unit space, which are ⟨1⟩1(a), locality, positivity and the uniqueness ⟨2⟩3. In Q3 QED the last is quoted as density of $\mathcal A(I)'\Omega$. In Q4 it gives the constant mode and the nonzero total charge. Apply these proofs with $H^0$, $\mathcal V^0$ and $\mathcal A^0$. The scalars in the brackets multiply the identity of $H^0$, and the local flows of Q4 lie in $\mathcal A^0(I)$.

No operator $E_m$ on $(1-Q)\mathcal V$ is claimed. There (II) gives only matrix blocks, and nothing excludes other energy transfers.

**⟨1⟩3.** [C2](../height.md#2-the-algebra-of-operations-after-closure) holds for $\mathcal B^0(I)=\mathcal B(I)\widehat Q$ on $\mathcal H^{0,\rm cl}$.

> **⟨2⟩1.** $\widehat Q$ lies in $\mathcal B(J)$ and commutes with $\mathcal B(J)$ for every proper arc $J$.
>
> **Proof.** Neutral words are height operations, so the closed form of $Q\in\mathcal A(J)$ lies in $\mathcal B(J)$. Steps ⟨1⟩1–3 of C2 use the simultaneous implementation of coupon tuples and no separation. They show that $\mathcal B(J)$ is generated by the closed fields (2) of C1 of families $T_q$. Each such family commutes with $Q$ by PR137.9 ⟨1⟩2 ⟨2⟩2.
>
> **⟨2⟩2.** $\mathcal B^0(I)$ is generated by the restrictions to $\mathcal H^{0,\rm cl}$ of the fields $D^{p,\eta}$ of families in compact subarcs. The vacuum is cyclic and separating.
>
> **Proof.** The first assertion is ⟨2⟩1 and reduction by a central projection. On the unit column a field sends $\Omega$ to $B\Omega\otimes\eta$. By (7) of PR137.7 and PR137.9 ⟨1⟩1 these vectors span a dense subspace of $\mathcal H^{0,\rm cl}$. Locality gives separation.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** The product rule and real-time products are the finite rule C1 (4) and L60 §2, restricted to $\mathcal H^{0,\rm cl}$.

**⟨1⟩4.** [C3](../height.md#3-conformal-consequence) and the exact equality of [P4](../separation.md#4-closed-paths-and-complementary-unions) hold for $\mathcal B^0$, and the integration result [R34.1](../../cup-conformal.md#1-from-energy-levels-to-local-flows) holds on $H^0$.

> **⟨2⟩1.** The stress actions of ⟨1⟩2 integrate on $H^0$ as in R34.1, with local flows in $\mathcal A^0$ and one projective multiplier in all punctures.
>
> **Proof.** This is Q4 ⟨1⟩4 on $H^0$ with common core $\mathcal V^0$. The estimates of R10 B2–B3 are first used on finite bands of $\mathcal V^0$ and then extend the bracket identities to the smooth domain of $1+D|_{H^0}/v$. R11 I3 integrates once on the direct sum $H^0$, so the restrictions to all punctures have the same multiplier. A real smearing that is weakly local in $I$ has a symmetric extension affiliated with $\mathcal A^0(I)$. It agrees with the essentially self-adjoint closure from $\mathcal V^0$, so its exponentials lie in $\mathcal A^0(I)$. The physical time on the closed vacuum space is generated by the amplification of $D|_{H^0}/v$.
>
> **⟨2⟩2.** $\mathcal B^0$ is a conformal vacuum net with Hamiltonian $D/v$ and single-interval duality.
>
> **Proof.** C3 ⟨1⟩1–2 verify the hypotheses of R31.2 and W36 from C2, the stress actions, finite multiplicities and the simple ground on the closed space. These are ⟨1⟩3, ⟨2⟩1 and ⟨1⟩1(a). The unit is the only label with a zero-energy state, and $\dim M_1=1$.
>
> **⟨2⟩3.** For alternating pairs $E,F$ of arcs, $\mathcal B^0(E)=\mathcal B^0(F)'$ on $\mathcal H^{0,\rm cl}$.
>
> **Proof.** P4 ⟨1⟩1–2 use finite matrix algebras, L78.3 and P3. They give $\mathcal B(E)\subseteq\mathcal B(F)'\subseteq\bigcap_{E^+}\mathcal B(E^+)$ on $\mathcal H^{\rm cl}$. Reduction by the common central projection $\widehat Q$ gives the same inclusions for $\mathcal B^0$, since an operator in $\mathcal B(F)'\widehat Q$ lies in every $\mathcal B(E^+)$ and equals its product with $\widehat Q$. By ⟨2⟩2 diffeomorphisms act geometrically and continuously on $\mathcal B^0$. P4 ⟨1⟩QED then applies on $\mathcal H^{0,\rm cl}$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Combine ⟨2⟩1–3.

**⟨1⟩5.** [D1–D5](../inclusion.md) hold with $A=N^0$, $B=\mathcal B^0$ and $\pi_p$ the action on $H^0_p$.

**Proof.** The hypothesis (V) and the generator bounds listed in the inputs of D1 are used in the proofs only through conclusions of V4, V5, G2, G3, P3, P4, C2 and C3. Here is the list by step.

- *D1.* Step 1 uses presence and infinite dimension, ⟨1⟩1(a). For the comparison of the unit net with the joint net in its ⟨2⟩2, lift a finite unit contraction by zero to a joint word contraction and take a weak cluster on the full space $H$ in a fixed inner arc. It lies in $\mathcal A$ of a slightly larger arc by L83.3. Then compress by $Q$. The reduced restricted range is weakly closed by ⟨1⟩1(b). Conversely implemented joint generators restrict to $H^0_1$. No lattice projection with range $H^0_1$ is used. Step 2 uses duality and covariance, which are R31.2 and W36 with ⟨1⟩2 and ⟨1⟩4, and uniqueness of joint lifts, ⟨1⟩1(b). Step 3 is ⟨1⟩1(d). Step 4 uses strong additivity, proper infiniteness, the stress flows and separation for $\mathcal B^0$, which are ⟨1⟩1(c),(d), ⟨1⟩2 and ⟨1⟩3. Its QED uses ⟨1⟩1(e) and ⟨1⟩4.
- *D2.* Step 1 uses unitary endpoints, polarised squares, duality, strong additivity and G2 on the charges in $\bar pr$. Step 2 uses the family identities and unitarity on every input. These are ⟨1⟩1(c),(d) and D1.
- *D3.* It uses D1, D2, the multiplicities $m_p$ of the closed space, which are unchanged, trace-class heat and the simple ground. The split property, strong additivity and the index are inputs of the sector theorems that it quotes. The remaining input, modular PCT, is supplied by L76 §2 through the two positive light translations and the identification of half-lines with wedges. The line and Minkowski localisation criteria are those of D3.
- *D4.* It uses C2, separation for $\mathcal B^0$ and D2.
- *D5.* It is a calculation in $Z(\mathcal C)$ and $\mathcal C$.

**⟨1⟩6.** [S-A to S-D](../seams.md) hold on $\mathcal K^0_d=\bigoplus_qH^0_q\otimes\operatorname{Hom}(d,Fq)$.

**Proof.** The fields (1) of S-A commute with the projection $\bigoplus_qQe_q\otimes1$ by PR137.9 ⟨1⟩2 ⟨2⟩2, so they restrict. S-A ⟨1⟩2 ⟨2⟩1 reads on $\mathcal K^0$: a bounded tuple of height matrices whose weak limit vanishes on $\mathcal K^0_1$ has weak limit zero on every $\mathcal K^0_d$. This follows from uniqueness of families on $H^0$ from the unit column, ⟨1⟩1(c). Formula (3) of S-A uses duality for $N^0$ and separation for $\mathcal B^0$. The remaining steps of S-A to S-D use unitary endpoints on every input, A70.3, the fusion calculus, D1 and D2 on the reduced spaces.

**⟨1⟩7.** The central charge formula PR1 (7) holds, and the speed is unique.

**Proof.** $E_m\Omega\in H^0$ by ⟨1⟩2 ⟨2⟩2. PR1 §3 ⟨1⟩4 and QED use norm convergence of damped vacuum vectors, which follows from (II) and (H), and Q4 on the vacuum.

**⟨1⟩QED.** The output follows.

**Proof.** Item 1 is ⟨1⟩1, with $q_n$ a bounded implementation of $Q$ in the chosen arc and trace-norm convergence of the heat. Item 2 is ⟨1⟩2, ⟨1⟩4 and ⟨1⟩7. Items 3 and 4 are ⟨1⟩5 and ⟨1⟩6.

**Consequence for PR1.** For nontrivial $\mathcal C$ the four conditions of PR1 reduce to (H) with (G), (II) and (III), if one accepts conclusions on the vacuum component of a common extraction of each size sequence. For conclusions on the full space of bounded-energy states add (I) on a single arc, which by PR137.8 means $Q=1$ on every common extraction. The separate bound on generator energies is redundant in both cases.

**Scope.** This is a statement about limits of an interaction that satisfies the hypotheses. None is constructed. The complement $(1-Q)H$ may carry further bounded-energy states with their own local behaviour, as in [PR15](../coexistence.md), and nothing is claimed about it. In particular the lattice heat trace converges to the trace over $H$ and can exceed the trace over $H^0$. The two agree exactly when $Q=1$ on that extraction. The projected traces $\operatorname{Tr}q_ne^{-tD_n}$ converge to the trace over $H^0$ in every case. No identification with a chiral character, or of lattice with stress rotations in a trace, is made here. For the trivial category the argument needs $\dim H^0_1>1$, which is not implied by a second unit level of bounded energy when (I) fails.
