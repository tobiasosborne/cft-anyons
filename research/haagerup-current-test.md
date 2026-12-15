# A weight-two obstruction for a direct current construction of Haagerup

*15 December 2026. HJ1. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/haagerup-current-test.md).*

**Question.** Could the current-kernel method of [T1](tricritical-currents.md) reach the proposed Haagerup theory at central charge eight just by changing the number of flavours and the compact Lie algebra being removed?

**Answer in brief.** The direct complex-fermion vacuum construction fails a low-weight test. With the total number current imposed, if the surviving weight-one Lie algebra consists of two copies of $\mathfrak{sl}_2$, the two highest weights at energy two have sum at most four. The reported Haagerup weight-two data include $(1,7)$.

## 1. Benchmark from the literature

[Evans and Gannon, §2.4, pp. 20–22](https://arxiv.org/pdf/1006.1326#page=22) analyse the character possibilities at $c=8$ for the Haagerup double. The target here is a **chiral** theory with representation category $Z(\mathcal H_3)$. For the weight data use [Arhancet, Theorem 8.5 and Table 2, pp. 23–24](https://arxiv.org/pdf/2611.01618v2#page=24). The theorem assumes a positive strongly rational VOA with this central charge and braided representation category, with the inclusion of its Proposition 4.1. In both listed cases the two affine ideals have levels $(1,39)$ or $(3,13)$ and their zero modes act on the weight-two space with a summand of highest weights $(1,7)$. The notation counts twice the spins, as defined on pp. 21–22.

The [conformal-net construction, Theorem 1.5 and its hypotheses, pp. 6–7](https://arxiv.org/pdf/2611.03560v2#page=6) concerns continuum nets and extensions. An existence proof for a continuum net does not itself produce a spatial quantum-chain limit. The proposition here is conditional solely on the stated low-weight data as a test of a proposed construction. No proof of the classification or its computational inputs is attempted.

## 2. The test

Take one Neveu–Schwarz sea of finitely many complex fermions with flavour space $V$. Let $\mathfrak h\subset\mathfrak u(V)$ be a compact matrix Lie algebra containing $i1_V$. Retain the joint kernel of all current modes $J_m^A$, $A\in\mathfrak h_\mathbb C$, $m\ge0$. Use the grading inherited from the sea, which is the coset grading on this kernel when the removed stress is the corresponding Sugawara sum. Assume the chiral vacuum space consists of this kernel with its usual current action and no further extension.

**HJ1.** If the weight-one Lie algebra is $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$, then every irreducible summand of its zero-mode action at integer weight $E$ has highest weights $(a,b)$ with $a+b\le2E$. In fact both $a,b$ are even. In particular this mechanism cannot reproduce the pair of weight spaces in §1.

*Proof.* The number zero mode forces equal particle and hole counts. At energy one there must be exactly one particle and one hole, both of energy $1/2$. Such states are $J^X_{-1}\Omega$, $X\in\operatorname{End}(V)$, a linear identification. From the CAR bracket in T1, the zero-mode constraint is $[A,X]=0$ for every $A$, and the first-mode constraint is $\operatorname{Tr}(AX)=0$. Higher positive modes kill the entire grade. Conversely these two conditions imply that every mode of $J^X$ commutes with the imposed currents, and on the surviving kernel the weight-one zero-mode bracket is the matrix bracket.

Write $V=\bigoplus_i U_i\otimes\mathbb C^{m_i}$ for the distinct irreducible $\mathfrak h$-types with their multiplicities. The commutant is $\bigoplus_i M_{m_i}$. Its traceless part on each multiplicity space is orthogonal to the imposed currents. On the block scalars the only conditions come from the centre of $\mathfrak h$, since its derived algebra has zero trace on every type. The centre acts by block scalars and is represented faithfully. In the absence of an abelian summand at weight one it must therefore span **all** the independent block scalars, by the nondegenerate trace pairing on those scalars. The semisimple part of the surviving algebra is precisely $\bigoplus_{m_i>1}\mathfrak{sl}_{m_i}$. Thus there are two multiplicities two and all others one.

Each particle or hole is either a doublet for one of the two ideals and trivial for the other, or trivial for both. At grade $E$ there are at most $2E$ excitations, so the sum of highest weights in any tensor product, hence also any exterior subspace, is at most $2E$. Furthermore the separate block-number constraints force equal particle and hole counts on each type. Each factor therefore sees only even numbers of doublets. The bound and both parity restrictions pass to the kernel. $\square$

The two affine levels in this method would be $\dim U_i$ for the two multiplicities two by the current trace pairing. Thus the level test alone would require at least 80 complex flavours in the first case or 32 in the second. Increasing those counts cannot evade the weight-two bound.

## 3. Scope

This excludes the direct number-preserving bilinear current kernel with the inherited grading and current algebra. It gives no obstruction to adding other sectors, an extension by new fields, a different parent theory or a different lattice prescription. In particular it says nothing against existence of the Haagerup continuum net. The high-spin summand is a criterion a more general construction must accommodate.
