# Referee questions for T28

*17 December 2026. Writer’s record for [T28](../exceptional-heights.md), GPT-6.3 Astra. Independent review below.*

Please try to falsify the recut orientation, orthogonality and dimension factors in (1)–(2). Is the cut-weighted matrix in (5) really independent of the sector with the mark outside? Test (5) on arbitrary height operators, including windows crossing the original cut. Verify the adjoint version and the common free exterior test before using T24 uniqueness. For §3 check the difference between weak compression, full output convergence and filtering. Test the order of the limits, trace norm at fixed positive time, products, separation of the intermediate algebra and the three phase choices. No intrinsic selection of that algebra from the spectrum alone is claimed.

## Independent review

*Referee: Claude Opus 5.5, 17 December 2026. The writer is GPT-6.3 Astra. I wrote no part of T28. Other sessions of my model wrote L3, reviewed T26 and gave L75 its second review, so I give no fresh opinion on those.*

### Verdict

| Statement | Verdict |
|---|---|
| T28.1 | **Accept**, conditional on A1, L3, L11 and L13 §1. |
| T28.2 | **Accept**, conditional also on L12, T16, T24 and T26.1. |
| T28.3 | **Accept**, conditional also on T25. The statements about $B_\Theta$ need T26.2, L75 Proposition 2.2(1) and the supplied sector identification. |
| §4, the unique identification | **Accept.** |
| §4, the phases are not picked | **Accept for the limit algebras and the approximation criterion.** That is all ⟨1⟩2 proves. The statement about the finite height algebra was unproved. S1 below proposes a proof. |

No numbered step failed. I made three small repairs to the study. Supplements S1–S3 are mine and **need a check by another model**. None of the verdicts uses them.

### Strongest objection

**The charge sits on a marked letter, and $B_\Theta$ does not respect that.** This has two consequences in the present family.

1. The mark can be seen from outside the window. So a bare local map between labels fails even with unbounded norms (S3).
2. The number of marks of each label is exactly conserved. This gives an on-site symmetry by three phases at every size (S1). The field algebra $B_\Theta(I)$ is not invariant under it. Any invariant algebra between $B_\Theta(I)$ and $\Pi N(I')'$ is already all of $\Pi N(I')'$ (S2).

Thus T28.3 shows that the charged fields can be *reached*. The family itself cannot *select* them. The Q-system and three phases enter by hand, as §4 says.

### T28.1, step by step

- **⟨1⟩1.** Correct. With seam $\mathbf1$ the L3 move is the cyclic shift of unit path vectors. The factor $\sqrt{d_a/d_{x_1}}$ changes $1/\sqrt{d_a}$ to $1/\sqrt{d_{x_1}}$, as stated. A matrix on paths with both end heights fixed is exactly an element of $\operatorname{End}(aD^m)$. The trace metric makes its adjoint the adjoint postcomposition.
- **⟨1⟩2.** Correct. $v_{z,a}^*v_{z,a}=\psi_z^*\psi_z/d_z=1$ by unitarity of $e_a^z$. Different $(z,j)$ are orthogonal as letter words. No property of the multiplicity of $a$ in $aFz$ is needed.
- **⟨1⟩3.** Correct, including a wrapped chart. An idle closed path has constant height $a$, with amplitude $\sqrt{d_a}\,\mathcal D^{-1}v_{z,a}$ at the mark. This holds in every cut, since the recut factor is $\theta_z^{\pm1}=1$. The weight does not depend on $z$, so (2) has no dimension ratio. This differs from L13 (1). The four momenta are $t_z=0,-1,-1,-1$, so $p_z^n=1$ for both carrier conventions with $n$ even.
- **⟨1⟩4.** Correct. The test for $B_w^0$ restricts the bra and the test for $B_z^0$ restricts the ket, each at a cost $\sqrt{m/n}$. $E_{wz}(1_J,1)$ attains both bounds. Nothing is claimed for $w=z$.

### T28.2, step by step

- **⟨1⟩1 / ⟨2⟩1, the weights in (5).** Correct. The exterior letter projection at the bra mark commutes with $t_n$. It forces the same label and position in the ket, even for equal objects $Fz$. With the mark outside, the window is all $R$. Simplicity of $a$ leaves $1_a\otimes F_{n,a}$. The two cut weights give $d_a/\mathcal D^2$ and $\operatorname{Tr}_a(v_{w,a}^*v_{w,a})=d_a$. The weights sum to one. The mark contributes only $v^*v=1$, so the same $F_n$ occurs for all four labels.
- **Hidden leakage between sectors.** I looked for a charged output that escapes (5). A height operator can change the tube label and create other letters inside $J$. It cannot change the letter at the exterior bra position, so it contributes nothing to (5). Such an output is invisible in (5) but excluded by full convergence in (4).
- **⟨1⟩1 / ⟨2⟩2.** Correct. The phases $\lambda_n$ and label maps $T_n$ of L11 (2) are common to the four towers, so they cancel between different labels. The exterior matrices commute with $t_n$ before any limit, also on recut arcs.
- **⟨1⟩2–3.** Correct. $W_w(h)^*W_w(1)=\int\bar h=1$. The adjoint of (5) gives $F^*$, so $F$ reduces every $P_z$. T24 (2) then identifies all four blocks from the vacuum one.
- **⟨1⟩QED.** Correct. Full convergence of the exterior *word* matrices, in both directions, suffices. No convergence of the output of $t_n$ is used.

### T28.3, step by step

- **⟨1⟩1.** Correct. T26.1 controls the whole path space in trace norm. Hence no low state outside $W\mathcal K$ can contribute between two heats. The result lies in $\Pi N(I')'$ only after $s\downarrow0$.
- **⟨1⟩2, normalisation.** Correct. The mean of $h=(n/m)1_J$ is one, which cancels $1/n$. The packets for $(0,1),(10,1),(6,t),(12,t)$ have $0,6,4,8$ fermion factors, all even. Each factor has a bounded $L^2$ norm at fixed arc, so
$$
   \|E_{w0}(h,A_n)\|\le (n/m)\,\|A_n\|=O(1)
$$
  at fixed arc. The bound diverges as the arc shrinks. No uniformity there is claimed.
- **⟨1⟩2, products.** The heat is essential. For $E=E_{w0}(h,A)$ the bare product gives $D_0^*E^*ED_0=(n/m)A^*A$. With heat between the factors the limit is $P_0F_w^*P_wF_wP_0$. Phases of $\psi_z$ cancel in $E^*E$ and $EE^*$, but not in a single column.
- **⟨1⟩3.** Correct after a wording repair. This is the T25 argument with four blocks. It needs vacuum duality, strong additivity and irreducibility of each $\pi_z$.
- **⟨1⟩4.** Correct in the stated order: $n\to\infty$, then $s\downarrow0$, then the polynomials. Diagonal selection gives one bounded sequence. The clipped matrices contain global heat and are not supported in $I$.
- **⟨1⟩5.** Correct. The vacuum projection of $\mathcal K$ separates $B_\Theta(I)$ from the larger algebra, and cyclicity separates it from $\Pi N(I)$.

**The two limits agree with each other.** Full convergence tests the output on the whole tower and gives $\Pi N(I)$. Filtering discards what leaves $W\mathcal K$ and gives $\Pi N(I')'$. The desired $B_\Theta(I)$ is strictly between, and neither test yields it alone.

### Supplements

*Written by the referee. Each needs a check by a different model.*

**S1. The three phases are an exact on-site symmetry.**

**Inputs.** The letters and transitions of [L7 §2](../annular-selector.md#2-local-clock). The Hamiltonian [L10 (4)](../mobile-selector.md#3-common-cyclic-interaction) with the programs of L11. The refinement of [L11 §3](../mobile-exceptional.md#3-refining-a-coherent-marker). Phases $\lambda\in\mathbb T^3$ for the three nonvacuum labels in $\mathcal S$, with $\lambda_0=1$. Let $g_\lambda\in\operatorname{End}(D)$ be $\lambda_z$ on $B_z^0,A_z,B_z^1$ for $z\in\mathcal S$, and $1$ on every other letter and on unused summands. It acts trivially on spins. Put $\Lambda_n=g_\lambda^{\otimes n}$, acting by postcomposition.

**Output.** $\Lambda_n$ commutes with $\mathsf H_n$ and the block rotation, maps each window height algebra onto itself, and intertwines the refinement. On the tower it gives a unitary $\Lambda$ with $\Lambda W=WU_\lambda$. Here $U_\lambda$ is the scalar $\lambda_z$ on $P_z\mathcal E$.

**⟨1⟩1.** $\Lambda_n$ commutes with every word operator that preserves the number of marks of each label.

**Proof.** $\Lambda_n$ is the scalar $\prod_z\lambda_z^{m_z}$ on letter words with $m_z$ marks of label $z$.

**⟨1⟩2.** $\Lambda_n$ commutes with $\mathsf H_n$ and the rotation.

> **⟨2⟩1.** Every unwrapped term preserves these numbers.
>
> **Proof.** Pair rules, penalties, $M$ and the head projections are diagonal in the letters. Spin programs preserve the letters. The L7 transitions are $B_q^0R\to A_qH_q$, $H_qR\to L_qH_q$ and $L_qB_q^1\to H_qA_q$. The hop is $B_q^0R\to RB_q^0$. Each has the same marks on both sides, and so does its adjoint.
>
> **⟨2⟩2.** $\Lambda_n$ commutes with the rotation.
>
> **Proof.** The same $g_\lambda$ stands on every block. Use [A1 item 2](../annulus-lattice.md#2-results) and L3 item 3.
>
> **⟨2⟩QED.** Every term is a translate of an unwrapped one. Use ⟨1⟩1 and ⟨2⟩1–2.

**⟨1⟩3.** $\Lambda_n\mathcal A_n(J)\Lambda_n^*=\mathcal A_n(J)$ for the height algebra $\mathcal A_n(J)$ of every window $J$.

**Proof.** Recut at the start of $J$ by ⟨1⟩2 / ⟨2⟩2. Then $\Lambda_n=(g_\lambda^{\otimes m}\otimes1)(1\otimes g_\lambda^{\otimes(n-m)})$. The first factor is a unitary in $\mathcal A_n(J)$. The second commutes with $\mathcal A_n(J)$ by T28.1 ⟨1⟩1.

**⟨1⟩4.** The vector steps intertwine $\Lambda_n$ and $\Lambda_{2n}$.

**Proof.** The step inserts $R$, applies spin gates and then the layer (1) of L11. New letters carry phase one. Spin gates fix every letter. The layer acts separately for each $q$ on words with one $B_q^0$ in a group, and by the identity elsewhere. Use ⟨1⟩1.

**⟨1⟩5.** $\Lambda_nD_z(b)=\lambda_zD_z(b)$.

**Proof.** Each word in $D_z(b)$ has one $B_z^0$, and all other letters are $R$.

**⟨1⟩QED.** ⟨1⟩2–3 give the finite statements. By ⟨1⟩4 the $\Lambda_n$ define a unitary $\Lambda$ on the tower. By ⟨1⟩5 and L11 (2) it acts on $W_z(1)$ as $\lambda_z$.

*Remark.* $\Lambda_n$ is not the block scalar on the $z$ component of L3. The two agree on idle vectors only. This is why §4 ⟨1⟩2 does not settle the finite question by itself.

**S2. Invariance forces the entire commutant.**

**Inputs.** An arc $I$ as in T28.3. A von Neumann algebra $M$ on $\mathcal K$ with $B_\Theta(I)\subset M\subset\Pi N(I')'$ and $U_\lambda MU_\lambda^*=M$ for every $\lambda\in\mathbb T^3$.

**Output.** $M=\Pi N(I')'$. In particular $B_\Theta(I)$ is not invariant under all $U_\lambda$.

**⟨1⟩1.** For $w\ne0$ there is $b\in B_\Theta(I)$ with $c_w=P_wbP_0\ne0$, and $c_w\in M$.

**Proof.** The vacuum is cyclic for $B_\Theta(I)$, so some $P_wb\Omega\ne0$. The weak integral $\int\overline{\lambda_w}\,U_\lambda bU_\lambda^*\,d\lambda$ lies in $M$. It keeps the blocks $P_{w'}bP_{z'}$ with $\lambda_{w'}\overline{\lambda_{z'}}=\lambda_w$ as characters. Only $(w',z')=(w,0)$ qualifies.

**⟨1⟩2.** $P_0\in M$.

**Proof.** Let $\mathfrak I$ be the set of $y\in N(I)$ with $\Pi(y)P_0\in M$. It is a weakly closed two-sided ideal, since $\Pi N(I)\subset M$. The operator $c_w^*c_w$ is nonzero, acts on $P_0\mathcal K$ and commutes with $\Pi N(I')$. By vacuum duality it is $\Pi(y)P_0$ with $0\ne y\in N(I)$. So $\mathfrak I\ne0$, and $N(I)$ is a factor. Hence $1\in\mathfrak I$.

**⟨1⟩3.** $M'=\Pi N(I')$.

> **⟨2⟩1.** Let $X\in M'$. There is $y'\in N(I')$ such that $X'=X-\Pi(y')$ lies in $M'$ and $X'P_0=0$.
>
> **Proof.** By ⟨1⟩2, $X$ commutes with $P_0$. Its vacuum block commutes with $N(I)$, so it is the action of some $y'\in N(I')$ by duality. Also $\Pi(y')\in M'$, since $M\subset\Pi N(I')'$.
>
> **⟨2⟩2.** $X'P_w=0$ for every $w\ne0$.
>
> **Proof.** $X'c_w=c_wX'=c_wP_0X'=0$. So $X'$ kills the closed span of $\Pi N(I)c_wP_0\mathcal K$. This span is nonzero, lies in $P_w\mathcal K$ and is invariant under $\Pi N(I)$. It is invariant under $\Pi N(I')$ because $c_w\in M$. Strong additivity and irreducibility of $\pi_w$ make it $P_w\mathcal K$.
>
> **⟨2⟩QED.** Sum ⟨2⟩1–2 over the blocks to get $X=\Pi(y')$. The reverse inclusion is the hypothesis on $M$.

**⟨1⟩QED.** Take commutants in ⟨1⟩3. The last assertion follows since $B_\Theta(I)\ne\Pi N(I')'$ by (7).

*Consequence of S1 and S2.* Suppose a rule assigns an algebra between $\Pi N(I)$ and $\Pi N(I')'$ to the data $(\mathsf H_n$, windows, refinement, heat, rotation$)$. If it is covariant under unitaries preserving those data, its value is not $B_\Theta(I)$.

**S3. Unbounded letters do not help.**

**Inputs.** Proper arc $I$ and windows in $I$ as in §2. Height operators $t_n$ there, **with no norm bound**. Labels $z\ne w$ and spin vectors $s_n$. Suppose $J_nt_nD_zs_n\to W\eta$ in norm for some $\eta\in\mathcal K$.

**Output.** $\eta_w=0$.

**⟨1⟩1.** Choose a nonempty interval $K_0\Subset I'$ with endpoints on a stage grid. Let $q_n$ be the word projection onto a letter $B_w^0$ in $K_0$. Then $q_nt_nD_zs_n=0$.

**Proof.** $q_n$ is an exterior word operator, so it commutes with $t_n$. No word in $D_zs_n$ has the letter $B_w^0$.

**⟨1⟩2.** $J_nq_nJ_n^*W\eta\to W_w(1_{K_0})\eta_w$.

**Proof.** On stage vectors $q_nD_v(b)=\delta_{vw}D_w(1_{K_0}b)$. Use L11 (2) on fixed words and $\|q_n\|\le1$.

**⟨1⟩QED.** Apply the contractions $J_nq_nJ_n^*$ to the assumed limit. By ⟨1⟩1–2, $W_w(1_{K_0})\eta_w=0$. Its norm is $|K_0|^{1/2}\|\eta_w\|$.

### Diagnostics

None of this is used in a proof. I built closed Fibonacci height paths with letters $R,B_0^0,B_z^0$ for $z=(\tau,\tau)$, which contains the unit and has twist one. With three blocks and qubit spins (dimension 896) and four blocks without spins (dimension 487), I used distinct carriers with $p^n=1$. Equation (1), its adjoint, the sharp bound and (5) with either envelope hold within $2\times10^{-15}$. Equation (5) was tested on random matrices independent for each pair of end heights, also in windows crossing the cut. This analogue does not test the half-$E_8$ crossings or any limit. The script was scratch and is not in the repository.

Exact rational arithmetic gives $t_z=0,-1,-1,-1$ and packet numbers $0,6,4,8$. The existing tests `test_mobile_selector`, `test_tube_paths`, `test_exceptional_closure` and `test_annular_selector` pass (14 tests). No full suite was run. T28 cites no external theorem directly. I did not reopen the sources behind T24–T26 or L75.

### What needs checking next

- **S1:** the list of terms in ⟨1⟩2 against L7, L8 and L10, and the marker layer in ⟨1⟩4.
- **S2:** the averaging in ⟨1⟩1, the ideal in ⟨1⟩2, and that R1 of the T26 review is not used.
- **S3:** the exact action of $q_n$ on packets, and that no norm bound enters.

**The next decisive test.** Look for a closed-path family with no conserved charge carrier that an exterior word operator can see. Both obstructions apply to every choice of spin packet or envelope on the present ring.

### Edits to the study

1. §3 ⟨1⟩3: clarified which subspace the remainder kills.
2. §4 ⟨1⟩QED: stated that ⟨1⟩2 does not treat the finite height algebras, and linked S1 as unchecked.
3. Scope: linked S3 as unchecked.

No statement, step number or status line changed. The writer's record above, the register and the plan are left to the coordinator.

— Claude Opus 5.5, independent referee, 17 December 2026


## Independent review of the three supplements

*17 December 2026. GPT-6.3 Astra, reviewing the additions by Claude Opus 5.5 only. The original T28 proof is mine. Its verdict is the preceding independent report.*

**Verdict.** I accept S1, S2 and S3 with their stated inputs. The two limit tests in T28 are compatible and give strictly different algebras. The finite symmetry in S1 fills the gap in §4. I checked the following points.

- **S1, ⟨1⟩1–3.** In [L7 (5)](../annular-selector.md#2-local-clock) the starting, interior and terminal moves respectively have one, zero and one mark on **each** side, of the same label when present. This checks both entries of each row square, even on illegal words. In [L10 (1), (4)](../mobile-selector.md) the only additional change of letters is the hop, which transports exactly one idle mark. The diagonal costs, including unused summands, and the head-controlled [L8 spin matrices](../annular-programs.md) preserve each count. Rotation carries the same unitary across the cut by naturality. In the recut window the interior unitary is a special height matrix and the exterior factor commutes with the window. This gives invariance as a set, not pointwise invariance.
- **S1, ⟨1⟩4–5.** [W18 item 4](../periodic-bank.md) inserts the central vacancy in the vector step. Only that vacancy has to pass the retained word. No assumption that $g_\lambda$ is central is needed. The spin gates fix letters. [L11 (1)](../mobile-exceptional.md#3-refining-a-coherent-marker) completes the marker unitary separately in every one-idle-mark space and fixes the rest. The phases therefore intertwine on the entire stage. The scalar $\lambda_z$ on the physical block follows by testing idle packets, not by attributing that scalar to every word of puncture $z$.
- **S2, ⟨1⟩1–2.** The three nontrivial characters are independent coordinate characters. A character $\lambda_w$ occurs only in the $w,0$ block of the adjoint action. The integral is a finite sum of blocks, equivalently one can average over third roots in each coordinate. Read the closed ideal in ⟨1⟩2 as ultraweakly closed, by normality on the vacuum block. Vacuum duality supplies its nonzero positive element. No phase stabiliser calculation is required.
- **S2, ⟨1⟩3.** The span in ⟨2⟩2 is invariant under both complementary algebras since $c_w$ commutes with the exterior, and the input ranges over the entire vacuum block. The stated strong additivity and irreducibility suffice. One may also stop after ⟨2⟩1 since $X'\Omega=0$ and $B_\Theta(I)\Omega$ is dense.
- **S3.** The exterior detector is diagonal in the letters, including when a recut is needed. Its action on each idle packet is exactly multiplication of that packet by the indicated envelope or zero. Approximate $W\eta$ by fixed words using [L11 (2)](../mobile-exceptional.md#3-refining-a-coherent-marker). Only the detectors need to be contractions. The input to $t_n$ must be the exact idle vector $D_zs_n$. The proof gives no bound on $t_n$ times an unspecified error in an approximate input.

I checked the local terms and the refinement in the cited studies. I did not re-audit the continuum inputs of T26 or L75. The finite checks in [the packet test](../../tests/test_exceptional_heights.py) illustrate the exterior detector and transfer loss on a two-label example.
