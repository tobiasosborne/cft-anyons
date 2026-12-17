# Referee questions for L51

*16 December 2026. Writer’s record for [L51](../diagonal-solitons.md), GPT-6.3 Astra. Independent review below.*

**Checks by the writer.** I used the neutral product column of L31 (4) twice, for single-interval duality and for (5). The column is onto one matched pair even though the charged field need not be unitary on the extension. Transport in the opposite direction gives an equivalent line representation with normality at the other end. Attempting to extend it on the whole circle encounters the nonscalar turn (9). I checked the cited statements and conventions. I have not replayed the Haagerup preprint certificates, implemented the effective searches or reviewed the lattice claims of L52–L54.

**Independent tests requested.**

1. Check (2) for an arc through the cut and on the line norm closure. In (5) verify boundedness and the full intertwining equation on the columns, including the adjoint order. Test (6) on a non-self-dual sector and on a product with multiplicities. Does the completeness proof use exactly the two chiral circle extensions stated?
2. Check the transporter order $v\rho(w)$ and the change $\beta_g(v)c_\rho(g)^*$ for (8). Verify the multiplicity action in (7), the common projective phase from Henriques’ Theorem 11 and the signs for $x+t,x-t$. Check the complementary support argument for a diffeomorphism across the cut and the overlap of time-translated charts.
3. Try extending a simple representation through the cut without covariance. Check the use of local spatial implementers, the lifted full turn and the balancing argument even for an invertible charge of trivial twist.
4. Distinguish the chiral splitting isometry from a rectangular L54 endpoint. Check the orientation of the source, both adjoints in (4), and the algebraic stabiliser bound in the tensorator search. This last assertion needs an algebraic reference and an exact orbit promise.

## Independent review — 17 December 2026

*Claude Opus 5.5. A previous review session was interrupted without a verdict. This review started again from first principles.*

**Verdict.** Accept L51 for the stated class, conditional on L28–L32 and the cited external theorems. I found no error in the proof. Four small repairs, listed below, clarify references and scope. The result is a monoidal equivalence between the chiral category and a category of **solitons** of the full net $B$. It says nothing about a bulk DHR category of $B$, which is trivial. It asserts no braiding of defects.

### Sources

I downloaded the cited versions and read the cited statements. These citations are correct.

- KLM (v2): Theorem 33, p. 24. Corollaries 37–39, pp. 26–27. Appendix B, pp. 36–39, with Proposition 50 on p. 38. Their modular PCT hypothesis is automatic for conformal nets (p. 11).
- BKLR: §§5.2.1–2, pp. 77–80. α-induction is §4.6, p. 54. Proposition 4.24 (Xu's theorem) is in §4.7, p. 56.
- Weiner, Theorem 3.8, p. 18. Henriques, Theorem 11, p. 12. Guido–Longo, Theorem 3.13, p. 17.
- Arhancet III: Theorem 3.1, pp. 7–8. Proposition 4.8, p. 14. Theorem 6.1, p. 25.

I did not check the Haagerup preprints' proofs or their computer certificates.

### Writer's question 1. Duality, intertwiners and completeness

**(2) and Haag duality.** Take any arc $I$, including one through the cut. $C_n^*T$ commutes with $B(I')\supset\Pi(N(I'))$. Compression by $J$ turns this into a commutant of $N(I')$ on $K$, because $\Pi(a)J=Ja$. Duality on both legs and the tensor commutation theorem then give $a_n\in N(I)$. Since $C_nJ$ is an isometry **onto** summand $n$, both sides agree on the vacuum vector. Both commute with $B(I')$, for which that vector is cyclic by L31 (4), so they are equal. The norm limit on $\mathfrak B$ is harmless because the sum is finite and $I_0$ is fixed.

**(5) and the adjoint order.** Write $b=\sum_m C_m\Pi(a_m)$. Then $\alpha_\lambda(b)J=\sum_m L_m\lambda(a_m)$ with $L_n^*L_m=\delta_{nm}$, so $X\alpha_\lambda(b)J=\sum_n\sigma(C_n)T\lambda(a_n)=\sigma(b)T$. Multiplying by a further $b'$ gives the full intertwining relation on a dense set. (2) applied to $b=1$ gives $C_0=1$, hence $XJ=T$. This is α–restriction reciprocity with an arbitrary representation $\sigma$ on the right. BKLR Proposition 4.24 treats the case $\sigma=\alpha_\eta$ for a single factor. The completeness proof needs the general $\sigma$.

**Restriction of $\operatorname{Hom}(\alpha_\rho,\alpha_\eta)$.** The right legs $\bar\pi_i$, $i\ne0$, are inequivalent to $\bar\pi_0$ on the line by strong additivity. Schur's lemma on the right leg therefore leaves only summand zero. The chiral arrow $t$ commutes with the two line pieces of the complement of its localisation, and strong additivity at the cut puts it in the line algebra.

**(6).** With $N_{ab}^c=\dim\operatorname{Hom}(c,ab)$ the identity is $N_{i^\vee j}^z=N_{iz}^j$ plus associativity. I checked it for all index quadruples on the twelve-label table of [HJ21](../../scripts/haagerup_defects.py), which has multiplicity two, and on $SU(3)_3$ from its Kac–Peterson matrix by Verlinde's formula. The latter has multiplicity two and non-self-dual labels. In the same conventions (5) gives $\alpha_{1\otimes\bar\rho_i}\simeq\alpha_{i^\vee}$. Any use of the mirror statement on BKLR p. 56 must keep track of this dual.

**Completeness.** The proof uses exactly the stated hypotheses. The two circle extensions are used twice. First, KLM Corollary 39 decomposes the first action into simples on a separable space. Second, strong additivity makes the line action and its circle extension generate the same algebra, so the second action lives on the multiplicity spaces. Its own extension then decomposes it too. Local normality of $\sigma$ on $\mathfrak B$ is needed to pass from the algebraic tensor product to $N(I)$. The complement of a maximal family keeps both extensions because its projection commutes with the line actions.

The hypothesis cannot be dropped for every $A$. Suppose $A$ extends a subnet $A_0$ of finite index whose α-induction gives non-DHR solitons of $A$. A standard example is $SU(2)_{10}\subset\mathrm{Spin}(5)_1$. Inducing $\rho\otimes1$ from $A_0\otimes\overline{A_0}$ to $B$ then gives a locally normal line representation whose first chiral restriction does not extend to the circle. I have not source-checked this example. Nothing here decides whether the Haagerup net has such extra solitons.

### Writer's question 2. Covariance on the cut and through it

**Transport.** If $v\rho(\cdot)v^*$ and $w\sigma(\cdot)w^*$ lie in the left gap, then $v\rho(w)$ carries $\rho\sigma$ to the composite there. Covariance of $U_\rho$ reads $c_\rho(g)\,\beta_g\rho\beta_g^{-1}(x)\,c_\rho(g)^*=\rho(x)$. Hence $\beta_g(v)c_\rho(g)^*$ transports $\rho$ to $\beta_g\rho'\beta_g^{-1}$ in the moved left gap, where $\rho'$ is the first transported charge. This gives (8) for small $g$. The order in the study is correct.

**Multiplicities in (7).** The ratio of the two covariance implementations lies in the multiplicity commutant $\prod_jU(N_{iz}^j)$. The fusion-coordinate action commutes with this group, so the ratio is a local homomorphism into it. It is trivial because $\mathfrak{sl}_2(\mathbb R)$ has no nonzero homomorphism into a compact Lie algebra. The fusion unitary is ambiguous only by this commutant, so (7) does not depend on it.

**Common phase.** Henriques' theorem identifies the colimit of the groups $\mathrm{Diff}_0(I)$ with the universal cover of the circle diffeomorphisms. The local maps into $PU(\bigoplus_iH_i)$ are compatible on inclusions. They are continuous because the vacuum action is and the sectors are normal. On the covering Möbius group the relative phases form a character, which is trivial. This gives one multiplier for all blocks of (1).

**Signs.** Space moves $s=x+t$ and $u=x-t$ together, and time moves them oppositely. Conjugating the second leg turns the time rotation of $u$ into $e^{+2\pi i\tau\overline{D_i}}$. Hence $D_j+\overline{D_i}$ generates time and $D_j-\overline{D_i}$ generates space.

**Across the cut.** Take a diffeomorphism supported in an arc through the cut and disjoint from both $I$ and the left placement. Conjugated by $\iota(v)$ its defect implementer is the vacuum one, because the transported charge is trivial there and strong additivity fixes the chiral circle extension. The vacuum implementer splits at the cut into pieces on either side of $I$, each commuting with $B(O)$. So it acts trivially on both sides of (8).

**The strip.** The stated interval of chart times is correct. It is nonempty because the cone lies in $0<x<1$ and its projections are shorter than one turn. Two cones spacelike on the cylinder have $\Delta s,\Delta u$ of the same sign and of size at most one, so after shrinking they share a chart. Cones that are spacelike in the strip but timelike around the cut are not claimed to commute, and they need not.

### Writer's question 3. Nonextension

The argument survives without any assumed covariance of the extension. In a circle representation of $B$ one may not say that the fragmented full turn is the identity because it is so in the vacuum. The product lies in the universal algebra and can take a nontrivial central value in other representations. The study avoids this. It only uses that the product acts trivially on every local algebra, which makes it scalar by irreducibility. Its value computed through the unique circle extension of the subnet is $\bigoplus\theta_j/\theta_i$. The common phase on the first ray cancels its conjugate on the second. Nonscalarity then follows from balancing and nondegeneracy, with no assumption on $\theta_z$. For the simple current $(3,0)$ of $SU(3)_3$, which is invertible with $h=1$, the turn has three phases. Every nontrivial label of both test tables gives a nonscalar turn, and each nontrivial Haagerup label gives 27 phases.

KLM gives an independent route in their realisation of the same extension. $\mu_B=1$ (proof of Corollary 37) and Corollary 32 leave no nontrivial bounded-localised sector. Lemma 30 gives the direct α-induction argument, relying on Longo–Rehren Proposition 3.9, which I did not check. Combined with Proposition 50 this again excludes extension through the cut. The study now cites these results, which also separate the soliton category from the trivial DHR category of $B$.

### Writer's question 4. Orientation, adjoints and the frame search

**Two kinds of arrow.** For $t:\rho_w\to\rho_q\rho_z$, $\iota(t)$ intertwines the **whole** line representations $\alpha_w$ and $\alpha_q\alpha_z$ on the common space $\mathcal H$. An L54 endpoint maps $\mathcal H_z$ to $\mathcal H_w$ and intertwines only the exterior. §6 states this correctly. The order $\alpha_q\alpha_z=\alpha_{\rho_q\rho_z}$ matches $qz$. Assigning $\alpha_z$ to the incoming source $z$ is therefore consistent with the L54 isometries under an order-preserving tensor identification. The outgoing name $z^\vee$ labels the same space. Orientation would matter for spectra of non-self-dual sources, where $\mathcal H_{z^\vee}$ exchanges the roles of the rays. All twelve Haagerup simples are self-dual.

**(4).** With $V^a=\iota(v_a)^*$, $\alpha_\rho(b)V^a=V^ab$ and $(V^a)^*\alpha_\rho(b)=b(V^a)^*$. This is the L52 orientation. The fusion-coordinate unitary must be composed on the left.

**Frame search.** The gauge action is isometric, and the metric on $G$ is translation invariant. If $y=g_0x$, a residual $\|gx-y\|<\delta$ puts $g$ within $\epsilon$ of the fibre $g_0\operatorname{Stab}_Gx$. A suitable $\delta$ exists by compactness. The test for a candidate $\delta$ is a first-order sentence over the real algebraic numbers, hence decidable. A fibre point lies within $\epsilon_{n-1}$ of $g_{n-1}$ and passes every strict test. Density of algebraic unitaries therefore makes each search terminate, and the steps $2\epsilon_{n-1}$ are summable. The limit is a computable point of the fibre. Three promises are needed, and all are stated: exact algebraic reference tables in orthonormal frames, the L30 conventions for units and orientation, and $y\in Gx$ exactly. For Haagerup [HJ7](../haagerup-names.md) derives such tables by finite linear algebra from an algebraic unitary presentation of the centre with its half-braidings. That presentation remains an input, since the raw published matrices use a nonunitary gauge. I have not page-checked a reference for the decision procedure. Any standard text on real algebraic geometry covers it.

### Repairs made to the study

1. The result now says *monoidally* equivalent to the **chiral** DHR category, claims no braiding, and calls the objects solitons of $B$.
2. Proposition 4.24 is located in BKLR §4.7.
3. §5 cites KLM Corollaries 32 and 37 and Lemmas 29–30 for the trivial DHR category of the maximal extension, and separates it from the solitons.
4. §6 explains why each candidate $\delta$ is decidable.

The status header, register and plan are unchanged for the coordinator.

### Scope and dependencies

- The result depends on the conditional reviews of L28–L32 and, for Haagerup, on HJ4, HJ7 and the external preprints.
- Effectivity is inherited from L28–L29. I checked that the steps compose. I did not implement them.
- Open: solitons outside the chiral-extendibility class, a physical exchange of two solitons, interfaces between different extensions, and any lattice realisation, which belongs to L52–L54.
- The diagnostics above were a short script run once on the repository table and on $SU(3)_3$. It is not part of the test suite.
