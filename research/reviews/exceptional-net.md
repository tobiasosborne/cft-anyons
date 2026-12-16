# Review request for T18

*16 December 2026. Writer’s checks for [T18](../exceptional-net.md). Proposed, awaiting an independent model.*

1. **Subalgebra.** Verify that the Virasoro mode at vertex index zero is $S_{-1}$. A zero-mode kernel alone would not give the field commutator without the norm calculation in [T17](../exceptional-kernel.md). Test adjoint closure on the algebraic grading and projection of the free conformal vector using [CGH Definition 3.32 and Proposition 3.35, pp. 29–30](https://arxiv.org/pdf/2304.14263v3#page=29).
2. **Bounded algebra.** Compare (1) with the actual subnet in the proof of [CGH Theorem 6.1, pp. 56–58](https://arxiv.org/pdf/2304.14263v3#page=56). Does the theorem give the full reducing algebra on restriction? Verify parity averaging, faithful lifting and cyclicity on the entire determinant module. Check the quasi-primary and locality hypotheses of [CKLW Theorem 8.1, p. 59](https://arxiv.org/pdf/1503.01260v4#page=59). A formal mode identity alone gives no bounded lift.
3. **Extension.** Recheck the simply connected affine subnet identification, strong additivity in its representation on the larger space and affiliation of the local stress used in the partition of unity. Does local irreducibility follow before any index calculation? The alternatives to exclude in [Kawahigashi and Longo, Theorem 2.4, pp. 12–13](https://arxiv.org/pdf/math-ph/0201015v3#page=12) include $(G_2)_1$ at level 28. Check the grade-one distinction there, the $p=2$ boundary case and the finite-index rationality transfer for both chiral nets.

This review concerns continuum algebras. The lattice approximation of the reducing lifts belongs to T16.

For the optional 22-real variant verify quasi-primarity of the new generator containing derivative fields, using its affine highest-weight property.

## Independent review

*Referee: Opus 5.5 (Claude), 16 December 2026, independent of GPT-6.3 Astra. Read AGENTS, the register rows, [T17](../exceptional-kernel.md) (reviewed alongside, see [its report](exceptional-kernel.md#independent-review)) and [T18](../exceptional-net.md). Every cited theorem was opened at the stated page: CGH arXiv:2304.14263v3, CKLW arXiv:1503.01260v4, Kawahigashi–Longo math-ph/0201015v3, Longo math/0102196v2 and Bischoff arXiv:1506.02606. All page numbers are correct. Nothing in `archive/` was used.*

### Verdict

**Accept** T18 as a continuum statement. It covers formula (1), the identification of the triplet branch with $B_{D_{p+2}}$ for every even $p\ge2$ ($B_{D_{16}}$ at $p=14$) and of the other branch with $\mathcal A_{G_2,1}$. It also covers complete rationality, the bounded even reducing lifts with isometric restriction, spectator independence and the 22-real variant. One minor repair was made in §3: the definition of the current subnet on $K$ and the transfer of strong additivity are now stated precisely. The claim is unchanged. Nothing about lattices or T16 is covered.

### What was checked

1. **Subalgebra.** $Y(\sigma,z)=\sum S_nz^{-n-2}$ means $S_n=\sigma_{(n+1)}$. So the mode at vertex index zero is $S_{-1}$, and [CGH (16), p. 14](https://arxiv.org/pdf/2304.14263v3#page=14) involves exactly $S_{j-1}v$ for $j\ge0$. Without $S_{-1}W=0$ a term $z^{m+1}Y(S_{-1}v,z)$ would remain. T17 proves $S_{-1}W=0$ by the norm identity. A zero-mode kernel alone would not suffice, as the request warns. [CGH Definition 3.32, p. 29](https://arxiv.org/pdf/2304.14263v3#page=29) asks for (i) $L_0W\subset W$ and (ii) $a^+_{(n)}b\in W$. Here $a^+_{(n)}$ is the algebraic adjoint on $V$ ([Definition 3.25(ii), Lemma 3.26, p. 26](https://arxiv.org/pdf/2304.14263v3#page=26)), and an adjoint of an operator commuting with the symmetric, grade-preserving $S_0$ commutes with it. Both hold. By [Proposition 3.35, p. 30](https://arxiv.org/pdf/2304.14263v3#page=30), $\nu^W=e_W\nu$, and $e_W\sigma=0$ because $\sigma$ has $S_0$-eigenvalue $2$. So $\nu^W=t$, and $L^W_n=D_n$ on $W$ for $n=0,\pm1$, consistent with $S_{0,\pm1}W=0$.
2. **Bounded algebra.** The proof of [CGH Theorem 6.1, pp. 56–57](https://arxiv.org/pdf/2304.14263v3#page=56) defines $B_W(I)=\mathcal A_V(I)\cap\{e_W\}'$ and concludes $\mathcal A_W(I)=B_W(I)e_W$. This is (1) with the full graded algebra. The even version agrees: $\Gamma P=P$ since $K$ is even, so the parity average of a reducing element is reducing, and an odd reducing $x$ has $xP=\Gamma xP=-x\Gamma P=-xP$, hence $xP=0$. I also rederived (1) directly. An even reducing element of $\mathcal F(I)$ commutes with $\mathcal F(I')\supset\mathcal A_W(I')$, so its restriction lies in $\mathcal A_W(I')'=\mathcal A_W(I)$ on $K$ by Haag duality of the local net. [CGH Remark 7.3, p. 67](https://arxiv.org/pdf/2304.14263v3#page=67) confirms the free-fermion setting. Faithfulness uses Reeh–Schlieder ([CGH p. 9](https://arxiv.org/pdf/2304.14263v3#page=9)). An injective $*$-homomorphism of C$^*$-algebras is isometric, so the lift is unique among reducing elements and has the same norm.
3. **Generators.** [CKLW Theorem 8.1, p. 59](https://arxiv.org/pdf/1503.01260v4#page=59) needs a generating set of quasi-primary vectors in an energy-bounded VOA, with locality. Energy bounds are inherited from $V$, and locality comes from §2. It does not need Hermitian generators, since its proof replaces $F$ by $F\cup\theta F$ (Lemma 6.5), so the complex vector $v_p$ is admissible. $D_1v_p=0$ because $[D_1,b_{-1/2}]=0$. The identification of the extension does not depend on this step.
4. **Affine subnet.** $U$ is a unitary subalgebra, since adjoint current modes are current modes. By [CKLW Theorem 7.1, p. 55](https://arxiv.org/pdf/1503.01260v4#page=55) and [Example 8.7, p. 63](https://arxiv.org/pdf/1503.01260v4#page=63), its net is the loop group net of the simply connected group. The proof of Theorem 7.1 gives the canonical subnet on $K$ as $\mathcal A_W(I)\cap\{e_U\}'$, which is the repair below.
5. **Local irreducibility.** Strong additivity transfers because restriction to $\overline U$ is a normal injective $*$-homomorphism. An arc across an endpoint of $I$ splits into its parts in $I$ and $I'$, and an arc containing both endpoints is cut twice. In the partition-of-unity step, $xT(f_j)\subset T(f_j)x$ holds for a self-adjoint $T(f_j)$ affiliated with $\mathcal A(I_j)$. Hence $x\Omega\in\mathrm{dom}\,T(f_j)$, $\sum_jT(f_j)\Omega=T_0\Omega=0$, and $x\Omega\perp$ every positive grade. The rotation-invariant line in $K$ is $\mathbb C\Omega$, since $D_0=T_0$ on $K$. So $\mathcal A(I)'\cap\mathcal A_W(I)=\mathbb C$.
6. **Extension.** [Kawahigashi–Longo, Theorem 2.4 and Table 2, pp. 12–13](https://arxiv.org/pdf/math-ph/0201015v3#page=12) classify irreducible local extensions. Its proof also gives finite index from complete rationality. $D_{2n}$ occurs at $k=4n-4$, so $k=2p$ gives $D_{p+2}$. $E_6$ occurs only at $k=10$ ($p=5$, excluded as odd) and $E_8$ only at $k=28$ with $\theta=\lambda_0\oplus\lambda_{10}\oplus\lambda_{18}\oplus\lambda_{28}$. The trivial extension is excluded by $v_p$. At $p=14$ the conformal Hamiltonian is intrinsic by Bisognano–Wichmann ([CKLW (29), p. 19](https://arxiv.org/pdf/1503.01260v4#page=19)), so a net isomorphism to $(G_2)_1$ would preserve the weight-one dimension, which is $14$ there and $3$ here. This argument avoids identifying VOA modules with DHR sectors, which is a good feature. At $p=2$ only $A_5$ and $D_4$ exist. $D_4$ is $SU(3)_1$, with weight-one dimension $3+5=8$, and this matches the grade-one kernel found numerically in the T17 review. Complete rationality: [Longo, Theorem 24, p. 20](https://arxiv.org/pdf/math/0102196v2#page=20) for an index-2 extension. Strong additivity of $SU(2)_k$ is cited through [Longo, proof of Corollary 28, p. 22](https://arxiv.org/pdf/math/0102196v2#page=22), which refers on to Xu and to Longo's [41]. That is acceptable as a citation chain. For the $G_2$ branch, $U=W$, and finite index comes from the $E_8$ row. Local irreducibility of $SU(2)_{28}\subset(G_2)_1$ follows by the same stress argument, since the two stresses coincide.
7. **22-real variant.** Every normally ordered term of $T_1$ has a positive current mode on the right, so $T_1$ kills affine tops. With $D_1=T_1$ on $K$, the grade-seven top is quasi-primary whatever derivative fields it contains. The weight-one dimension is still $3$.
8. **Spectators.** The kernel is the active kernel tensored with the spectator vacuum, so $W$ and the net are unchanged.

### Counterexamples attempted

- A larger algebra $\mathcal F(I)_{\rm even}\cap\{P\}'$ restricting beyond $\mathcal A_W(I)$: excluded by Haag duality on $K$.
- Odd reducing operators acting nontrivially on $K$: they vanish.
- Failure of strong additivity in the nonvacuum representation on $K$: excluded by the normal isomorphism.
- The $E_8$ alternative at $p=14$: excluded by the weight-one count.
- A non-Hermitian generator violating Theorem 8.1: not an obstruction.

None succeeds.

### Repair made to T18

In §3, the phrase "the current subnet $\mathcal A$ on $K$" now carries the definition $\mathcal A(I)=\mathcal A_W(I)\cap\{e_U\}'$ from the proof of CKLW Theorem 7.1, with $\mathcal A(I)e_U=\mathcal A_U(I)$. The sentence "Strong additivity persists in the locally normal subnet representation on $K$" is replaced by its reason: $x\mapsto xe_U$ is a normal $*$-isomorphism of $\mathcal A(I)$ onto $\mathcal A_U(I)$, injective because $\Omega$ separates. No claim changed.

### Remarks

- In KL the table puts $E_6$ at level $10$, while the proof text writes $k=12$. This is a typo in the source and does not affect T18.
- A reducing lift is unique. Non-reducing $X$ with the same compression $PXP$ are plentiful, and for those the product defect $PX(1-P)YP$ noted in the study is the relevant obstruction.

### Not checked

- The lattice approximation of the lifts (T16), the sector category (T19) and any periodic-sector statement.
- Xu's strong-additivity proof for $SU(2)_k$, which was taken from the citation chain.
