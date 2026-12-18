# Can a single sequence of comparisons recover every charged product?

*18 December 2026. A92, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** The comparisons of [A90](full-cup-limit.md) identify all the neutral measurements and all the charged representations. Can they also recover how the very same lattice endpoint acts on all possible incoming charges?

**Idea.** For each charge and short interval add the whole graph of the endpoint operation to the compact data of A90. The finite exterior commutant gives the domain of the limiting graph. [A91](fusion-phase.md) gives only finitely many graphs up to phases after the neutral theory has been identified. Compare consecutive rings in a single small interval.

## 1. The graphs

**Inputs.** Take A90 §1 with a fixed cut. Use bounded open intervals in the line obtained by removing this point, so their closures avoid the cut. Use the same cut paths and bases of isometric vertices as in [A70 §§1–3](charged-spectators.md). For each simple $p$ and each such rational interval $I$ append to $a_N$ the set of all tuples
$$
          (T^p_{q,v}(t))_{q,w,v:w\to pq},
             \qquad \|t\|\le\sqrt{d_p},\qquad \|T^p_1(t)\|\le1,         \tag{1}
$$
where $q,w$ are simple, $t:Fp\otimes X\to X$ is a coupon and $X$ is the consecutive word of the cells in $I$. Use the unit vertex for $q=1$. Embed the rectangular maps by the corresponding two label coordinates. All entries have norm at most $d_p$ by A70.1. Use the Hausdorff metric of A90 §1 with these finite products of bounded weak operator balls. Call the enlarged tuple $b_N$.

In a limit set $I^c$ equal to the open complementary circle arc. Write
$$
  \mathcal B_p(I)=e_p\mathcal A(I^c)'e_1
           \ \subseteq B(\mathcal H_1,\mathcal H_p)
$$
using the joint neutral net and label projections. Write the families of A70.2 as $T^p_q(B)$ and their channels as $T^p_{q,v}(B)$. The same notation is used in each limit, without identifying families in advance.

**Output A92.1.** The enlarged data are precompact. In every cluster tuple the joint net of A90.1 has families on all $\mathcal B_p(I)$, with arbitrarily small extra clearance for their simultaneous implementation. Each appended set is exactly the graph
$$
       \{(T^p_{q,v}(B))_{q,w,v}: B\in\mathcal B_p(I),\ \|B\|\le1\}.    \tag{2}
$$

**⟨1⟩1.** The compact selections are available and the indicated families exist.

**Proof.** Each finite set in (1) is the continuous image of a compact set of coupons. Use A90.1 step 1 on the enlarged countable product. On a convergent subsequence take the extractions of A90.1 and A70.2. For $B$ as stated, [A68.3 step 2](charge-support.md) applies with $J=I^c$ and localisation in any slightly larger interval. Thus A70.2 gives the simultaneous family with arbitrary extra clearance, independent of the enlargement by uniqueness in a common chart. Include irrational intervals in this argument. Any finite number of bounded intervals of the line fit in a common larger one.

**⟨1⟩2.** Each weak cluster tuple in (1) has the form (2).

**Proof.** Its unit component $B$ is contractive and intertwines the joint action of the open complementary arc. Indeed pair the finite exterior relations with strongly convergent neutral representatives with adjoints on each compactly contained subarc, using [L83.3 (5)](local-time-limit.md) and inner continuity. On the subsequence giving the cluster tuple, the argument of A70.2 step 2 makes the tuple simultaneously implementable inside any larger interval. The adjoints also determine the conjugate coordinates by A70.1 (1). By A70.2 step 4, comparison with the family of step 1 on this subsequence gives (2).

**⟨1⟩3.** Every contraction $B\in\mathcal B_p(I)$ has strong representatives with adjoints on the unit input using the bounds and support of (1).

> **⟨2⟩1.** On the finite direct sum let $N_N$ be the commutant of the word algebra on exactly the remaining cells outside $X$. Every member of $\mathcal A(I^c)'$ is implementable with adjoints in $N_N$.
>
> **Proof.** The weak cluster points of the unit balls of $N_N'$ lie in $\mathcal A(I^c)$ by A90.1 (1) and L83.3 (5). Indeed the remaining cells lie eventually inside any fixed open proper arc containing $\overline{I^c}$. Apply [L78.3 (4)](local-reconstruction.md) on this extraction.
>
> **⟨2⟩QED.** Lift the block $B$ by ⟨2⟩1, compress to the two finite labels and clip to contractions as in A90.1 step 4. These projections are in $N_N$. Apply [A54.2](arc-fields.md) on the finite complementary word to get exactly these maps by coupons in (1).

**⟨1⟩QED.** For each $B$ in (2) take the coupons of step 3 and a cluster tuple of their full families. Step 2 forces this tuple to be its entire prescribed graph value. This proves both inclusions by the convergence of sets. Step 1 gives the other assertions.

## 2. Comparing the graphs

**Inputs.** Keep §1. Equivalence means the equivalence of [A89.2](intermediate-rigidity.md) by $F=\bigoplus_p F_p$ with the further property
$$
        F_w T^p_{q,v}(B)F_q^*
                      =T'{}^p_{q,v}(F_p B F_1^*)                       \tag{3}
$$
for all bounded intervals in the cut line, all $B\in\mathcal B_p(I)$ and every channel, with the prime referring to the target.

**Output A92.2.** All cluster tuples of the enlarged data are equivalent in this sense. One can choose the comparisons $j_N$ of A90.3 so that the enlarged tuples converge to a single reference tuple on the entire sequence.

**⟨1⟩1.** There are only finitely many possible equivalence classes.

**Proof.** Identify the represented nets by A90.2. This takes all exterior intertwiner spaces to one another. Apply A91.2 using §1, including its existence with extra clearance and [A85.2](vacuum-exhaustion.md). The phase changes in A91.2 preserve all the original data and act as (3) on the graphs.

**⟨1⟩2.** Two cluster tuples are equivalent exactly when they are in the same compact block orbit of A90 §2 for the enlarged tuple.

**Proof.** Under an equivalence the transformation of (2) is entrywise by (3), preserving the unit bound. Conversely a conjugation of the graph sets gives (3) for all rational intervals by uniqueness at the unit coordinate, first for contractions and then by scaling. Every bounded interval fits into a larger rational one, and §1 step 1 gives consistency. The neutral assertions and compactness follow from A90.2 step 1 with the same uniform weak ball continuity also for rectangular maps.

**⟨1⟩3.** The limits of convergent pairs of enlarged tuples at consecutive sizes are equivalent.

**Proof.** Use the comparison extraction of [R63.2](uniform-conformal.md) and [R37.2](conformal-refinement.md) as in A90.2 step 3. Use a short comparison chart in the cut line, taking its centre as angular origin, and the identity coordinate correction at ratio one. The family rule of R37.2 gives (3) for a localised unitary of each simple supported with clearance inside the chart by [A69.3](charge-unitaries.md) and §1. After identification by these unitaries between limits from R37.2, the comparison cocycle of A91.2 is the identity by its one-chart assertion. Thus (3) holds on the whole line.

**⟨1⟩QED.** By steps 1–2 and compactness the enlarged data approach a finite disjoint union of compact orbits. By step 3 a change of nearest orbit at arbitrarily large sizes would give a contradictory limiting pair as in A90.2 QED. Minimise distance to one reference by the same block group as in A90.3 step 1, now on the enlarged data. The same compactness argument gives distance tending to zero. Forgetting the added coordinates gives all the conclusions of A90.3 by its steps 2–4.

## 3. Strong implementation on the specified interval

**Inputs.** Use §2 on the entire sequence. Use $B\in\mathcal B_p(I)$ contractive where $I$ is any bounded open interval in the cut line. Real times on the direct sum are in the units of R63 (1).

**Output A92.3.** There is one sequence of coupons as in (1), supported on the cells in $I$, implementing the graph value of $B$ strongly with adjoints on all input spaces, including the conjugate family. The limiting families obey A70.1–3. Their fixed composable products, also with neutral representatives from A90.3 and real-time translations, converge strongly with adjoints. The entire sequence uses the same $j_N$ for all these assertions.

**⟨1⟩1.** If $B\in\mathcal B_p(J)$ for a rational $J\Subset I$, the conclusion about the family holds.

**Proof.** Equations (1)–(2) and §2 give weak approximants at all sizes with the two bounds in (1). Apply the local time average of A70.2 step 2 inside $I$ using the heat comparisons of A90.3. Both bounds persist, since conjugation is by word unitaries and the averaging is convex. The weak tuple gives weak adjoints and conjugate coordinates by the rotated basis of A70.1. The averaging gives strong convergence with adjoints for all of them simultaneously.

**⟨1⟩2.** There are contractions $B_j$ as in step 1 whose graph values converge strongly with adjoints to those of $B$.

> **⟨2⟩1.** The $B_j$ themselves can be taken to converge strongly with adjoints to $B$.
>
> **Proof.** Choose orientation-preserving spatial Möbius maps $g_j$ tending to the identity with $g_j\overline I\subset I$. In a real projective coordinate with the cut at infinity, contract about an interior point by factors tending to one from below. Take the lifts near the identity. Conjugate the rectangular block by the joint spatial implementers of [R34 §§1–3](cup-conformal.md). Covariance sends the exterior to the new exterior. Choose rational $J_j$ enclosing $g_j\overline I$ compactly inside $I$. Strong continuity gives the stated convergence.
>
> **⟨2⟩QED.** Choose a unitary $U_p$ inside $I$ by A69.3. In a larger common chart,
> $T^p_q(B_j)=T^p_q(U_p)\pi_q(U_p^*B_j)$
> as in A91.2 step 2, and likewise for $B$. The neutral factors on the unit input converge strongly with adjoints and are bounded. Normality of the chart representations gives the same convergence in each label, by testing the squares of the differences against normal vector functionals. Use the finite channel resolutions of A70.1 also for the conjugates.

**⟨1⟩QED.** Apply step 1 to each term of step 2 and take increasing size thresholds giving error at most $1/j$ on the first $j$ vectors of fixed countable dense lists for every coordinate and adjoint. The uniform bounds in (1) extend convergence to all vectors. This proves simultaneous implementation on $I$ itself. The identities are those of the reference extraction. Use bounded strong multiplication and A90.3 for all the indicated products.

**Scope.** The interval containing the supports is prescribed. A positive margin uniform in $N$ at both ends need not remain in §3. Representatives may depend on the operation. The construction fixes one cut for all families and retains the channels of ordered exchange there. It imposes no trivial full winding.
