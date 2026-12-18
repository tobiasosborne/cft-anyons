# Can we identify the vacuum states at different scales after moving the cells inside a chart?

*18 December 2026. R37, by GPT-6.3 Astra. [Review record](reviews/conformal-refinement.md).*

**Question.** The common chart of [A77](standard-arcs.md) has different vacuum states at different length ratios. If the stress tests pass, can a local change of coordinate correct the comparison and give honest state maps, including for the charges?

**Idea.** Restore the old angular coordinate inside the new ring. [R35](stress-charts.md) makes the corrected map intertwine local stress motions. Compressing a small interval into itself by Möbius maps then identifies its vacuum state. One interval suffices to determine the maps on all the states in question.

## 1. Correcting a chart

**Inputs.** Take R35 §§1–2 and [A81 §§1–2](charged-charts.md) on a common comparison extraction, with the two scalar tests of [R33](cup-wave.md) at the same $\lambda$ on both sequences. In radians take the centred chart $I$ of length below $\pi\min(1,x)$ on the first ring, with $I/x$ on the second. Write $B,B'$ for the neutral vacuum algebras and $U,U'$ for the joint projective actions of [R34](cup-conformal.md), honest on the two Möbius covers. Use subscripts for single punctures. All conjugations are independent of projective phases.

On the target take a smooth increasing spatial diffeomorphism $h$ on the lifted circle equal to $t\mapsto xt$ near the closure of $I/x$, supported modulo $2\pi$ in a larger proper interval containing both closures. Such a map exists by the positive derivative interpolation in [W36 Lemma 1](dimer-conformal.md), prescribing this affine germ on a slightly larger closed interval. Put $h_*=(h,t\mapsto-h(-t))$ on the two rays. For the restricted isomorphism $\phi$ of R35 set
$$
          \psi=\operatorname{Ad} U'_1(h_*)\circ\phi:B(I)\to B'(I).
$$

**Output R37.1.** The isomorphism $\psi$ takes each $B(J)$ for $J\subseteq I$ onto $B'(J)$ and preserves the vacuum state.

**⟨1⟩1.** The subinterval assertion holds. For every $K\Subset I$, $A\in B(K)$ and pair $g$ of Möbius lifts taking the closure of $O_K=K\times(-K)$ into $O_I$ on the cover,
$$
        \psi(\operatorname{Ad}U_1(g)(A))=
                       \operatorname{Ad}U'_1(g)(\psi(A)).              \tag{1}
$$

> **⟨2⟩1.** The subinterval assertion and (1) hold for pairs of diffeomorphisms supported compactly in the respective ray intervals of $I$, with equality of implementers under $\psi$ up to phase.
>
> **Proof.** For the subintervals use A77.1 and the spatial action of $h_*$ in R34.2. For a single local flow use R35.2. The target field $f_x$ there is pushed by $h$ to the original $f$ on the plus interval since $h'=x$ there. The reflected coordinate does the same on the other ray. Conjugating a flow by a diffeomorphism gives the pushed flow by its differential equation. For all the supported diffeomorphisms use the products in W36 Lemma 2, smooth continuity and normality. More explicitly, choose phases so the source implementers converge strongly with adjoints as in W36 Lemma 3. Their images converge in the same topology and have the limiting target projective class.
>
> **⟨2⟩QED.** For $g$ as stated use W36 Lemma 1 on each ray to replace it by a supported pair agreeing near the two closed intervals of $K$. By [R31.2 step 1](modular-arcs.md) the two actions agree on $B(K)$ and likewise on $B'(K)$. Apply ⟨2⟩1.

**⟨1⟩2.** There is a sequence $g_j$ of pairs of Möbius lifts with $g_j\overline{O_K}\subset O_I$ for all $K\Subset I$ and
$$
             U_1(g_j)\longrightarrow |\Omega\rangle\langle\Omega|
                              \quad\text{weakly}.
$$

> **⟨2⟩1.** In any strongly continuous unitary representation of the Möbius cover a vector fixed by translations is fixed by the group.
>
> **Proof.** In matrix coordinates use upper and lower unipotents $n(t),\bar n(s)$ with off-diagonal entries $t,s$. For $a>0$ the product
> $$
>        n((a-1)/s)\,\bar n(s)\,n((a^{-1}-1)/s)
>                     =\begin{pmatrix}a&0\\s&a^{-1}\end{pmatrix}
> $$
> tends as $s\downarrow0$ to the positive diagonal. The lifts converge to the lift through positive diagonals. Indeed the right side has a continuous lift on $a>0,\ s\ge0$ fixed by the identity at $(1,0)$, and for $s>0$ the product is that lift by continuity from $a=1$. The matrix coefficient on a translation-fixed vector equals that of $\bar n(s)$, tending to the squared norm. Hence the vector is fixed by these diagonals. They conjugate the opposite unipotents arbitrarily close to the identity, so those also fix the vector. The three one-parameter subgroups generate the connected cover since their tangent directions span its Lie algebra.
>
> **⟨2⟩2.** Take $g_j$ on both rays to be the dilation $u\mapsto e^{-j}u$ for $u=\tan(t/2)$.
>
> **Proof.** The centred ray intervals shrink into themselves. On either ray lower unipotents conjugated by $g_j^{-1}(\cdot)g_j$ tend to the identity. Thus every weak cluster point of $U_1(g_j)\xi$ is fixed by both lower unipotent groups. Apply the conjugate of ⟨2⟩1 on both rays. The common invariant vectors are the vacuum line by the simple zero of the sum of rotations in R34.2.
>
> **⟨2⟩QED.** The coefficient along $\Omega$ is constant, giving the stated weak limit by weak compactness.

**⟨1⟩3.** For $A\in B(K)$ as in step 1, $\operatorname{Ad}U_1(g_j)(A)$ tends weakly to $\langle\Omega,A\Omega\rangle1$.

**Proof.** These bounded operators lie in $B(I)$ by R34.2. Their values on $\Omega$ converge weakly to $\langle\Omega,A\Omega\rangle\Omega$ by step 2. Every weak operator cluster point in $B(I)$ is determined by this value by separation in [A66.3](arc-cyclicity.md).

**⟨1⟩QED.** Compose the target vacuum state with $\psi$. This is normal on $B(I)$ and has the same value on all the translates in step 3 as on $A$ by (1). Normal functionals respect bounded weak operator convergence. Hence this value is the source vacuum expectation. Use inner continuity to exhaust $I$.

## 2. State maps

**Inputs.** Keep §1, with the vacuum components $G_z,G'_z$ of A81. Use any common choice of phase for $U'(h_*)$ on their direct sum.

**Output R37.2.** On the comparison extraction there are unitaries $F_z:G_z\to G'_z$ taking the vacuum to the vacuum at $z=1$. Their sum $F$ intertwines the two Möbius actions exactly and the full smooth diffeomorphism actions projectively. It carries the joint algebras of all time-zero intervals and all their spacetime translates to the corresponding algebras. Thus it intertwines physical time in the same energy units. For every implemented family in the comparison chart, the coordinate $F_w T_{q,v} F_q^*$ on components is obtained by using the same finite coupons on the target and conjugating the resulting action by $U'(h_*)$. These properties determine the maps uniquely on this extraction. If [R36](stress-rotation.md) applies on both sequences the maps also intertwine the lattice spatial actions.

**⟨1⟩1.** There is a unique unitary $F_1$ implementing $\psi$ on $B(I)$ and taking $\Omega$ to $\Omega'$.

**Proof.** By §1 the map $A\Omega\mapsto\psi(A)\Omega'$ is well defined and isometric. Both sets are dense by A66.3 and surjectivity. Extend and use multiplication.

**⟨1⟩2.** Use A81.2 with $W_1=U'_1(h_*)^*F_1$, and put $F_z=U'_z(h_*)W_z$. The family rule holds. On $G$ the joint implementers of diffeomorphisms supported compactly in the respective ray intervals of $I$ are intertwined up to one scalar.

**Proof.** The family rule is A81.2 (2). The neutral part gives the joint lift of $\psi$ for every element of $B(I)$ by normality and inner continuity, using A68.1 and R34.3 step 1 on each ring. The joint implementers are in the joint algebra by R34.1 and W36 Lemma 3. Their unit restrictions correspond up to phase by §1 step 1. Faithfulness of restriction gives the same phase on the whole sum.

**⟨1⟩3.** For $K\Subset I$, an implemented endpoint $B:G_1\to G_p$ supported compactly in $K$ and $g$ sufficiently close to the identity in the Möbius covers,
$$
       F_p U_p(g) B U_1(g)^* F_1^*
                    = U'_p(g)(F_p B F_1^*)U'_1(g)^*.                  \tag{2}
$$

> **⟨2⟩1.** $F_p B F_1^*$ intertwines the target neutral exterior of $K$.
>
> **Proof.** By step 2 before conjugation by $U'(h_*)$ the transported operator is implemented by the unchanged coupons supported compactly in $K/x$. Such operators intertwine the joint exterior by [A70.1 step 3](charged-spectators.md) and inner continuity. Spatial covariance on both punctures in R34.3 carries the exterior to that of $K$.
>
> **⟨2⟩QED.** For small $g$ replace both ray maps by supported maps in the intervals of $I$ agreeing on neighbourhoods of the closed ray intervals of $K$ by W36 Lemma 1. The quotient on the input side is supported compactly in the complementary intervals of $K$, so has joint implementer in the exterior by W36 Lemma 3. It cancels across $B$ and across its image by ⟨2⟩1, since phases are joint. Use step 2 on the replacements.

**⟨1⟩4.** $F$ intertwines the honest Möbius representations.

**Proof.** Apply (2) to $\Omega'$ and use invariance and step 1. For a fixed smaller interval compactly inside $K$, vectors $B\Omega$ with support there are dense in $G_p$ by [A68.3](charge-support.md) and simultaneous implementation in A70.2. The neighbourhood of allowed $g$ depends only on $K,I$. The resulting intertwining holds throughout each component by continuity, then throughout the connected groups by multiplication.

**⟨1⟩5.** The remaining covariance statements hold.

**Proof.** Pairs of Möbius maps move any time-zero interval onto any other as lifted boxes by W36 Lemma 6. Apply steps 2 and 4 and R34.3 to get the joint algebra assertion, then use step 4 for time. Translate the implementers of step 2 by these rotations to obtain intertwining up to phase for all flows on sufficiently short supports. Partition any smooth vector field into finitely many such pieces. The sum formula in R35.2 step 2 applies to real linear combinations of the two generators there, hence to single rays. Compare products in the projective group and take the strong limit. The isotopy approximation of W36 Lemma 2 without a support restriction gives the assertion for all smooth diffeomorphisms. R36 supplies the additional spatial identification when applicable.

**⟨1⟩QED.** Steps 1–5 give existence. The neutral family rule on compact subarcs and normality force $\psi$ on $B(I)$, so step 1 gives uniqueness on the unit. The endpoint rule on the dense lists of step 4 gives uniqueness on every other component. The common phase in $U'(h_*)$ cancels in conjugations.

**Scope.** The two sequences need a finite positive limiting length ratio and the stated common extraction. For a countable list of such ratios from one reference, the comparisons can be taken successively and retained on a diagonal subsequence by A62.1 and the implementation properties of A81. The maps from the reference then give coherent maps between the resulting Hilbert spaces by composition. This asserts neither a canonical comparison between unrelated extractions nor an exact embedding of the finite word algebras. The open ground tests remain essential inputs.
