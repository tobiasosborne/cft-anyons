# Cross-check of PR73, transport of a noninvertible line

19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [noninvertible-twist.md](../../reconstruction/noninvertible-twist.md), proof by GPT-6.3 Astra, at SHA-256 `0704341e3107758b5bd0368aeb15d8bef79fe690c268d71adbdaeafa90d59134`, and its test at `d5831c8885ba6bab80b1dabb2e49fb458b2b3035a463b65128eaeb8478ee3c51`, on base `294a7b0`. The verdict covers those bytes only. A separate Sol report appeared while I worked. I have not opened it.

**Verdict.** Pass. PR73.1–5 hold on their stated hypotheses. I re-derived every numbered step and could not falsify one. There is no blocking finding. Findings 1–4 ask for sentences on scope. The proofs in the last section are mine, are **proposed** and need review by another model.

## Does this give an $O(1/N)$ bound outside the unit?

**Yes, conditionally.** For a simple nonunit $x$ the bound (5) follows from three finite conditions and one size restriction.

1. There is a **central** $y$ with $Fy\simeq Fx$ and $1\subset y$ in $Z(\mathcal C)$. This is a test on the forgetful multiplicities.
2. The unit top bounds every puncture. PR10 (R) with $A=B=h$ is a finite sufficient test, on $M=2n$ strands with $n$ even and large.
3. $e^x_u$ and $e^y_u$ lie in one connected component of the crossings obeying both unitarities and (4).

| Case | Status of the path | Status of the bound |
|---|---|---|
| General input | Assumed | Proved from the assumption |
| Three-cycle flux in $\mathrm{Rep}(S_3)$, hopping bond | Proved, explicit and rational | Proved, with the exact value $2\pi/9$ |
| Haagerup $b$, pure $\rho$, four distinct bond eigenvalues | Proved impossible | None from this method |
| Haagerup $b$, other bonds | No path exhibited | Open |

**Still lacking.** There is no construction for $b$ or any other Haagerup charge, no estimate for a projected component whose whole trial is expensive, and no lower bound on the charged energy. No interaction here is shown to pass the rest of PR1.

## Findings

None of these invalidates a step.

1. **Say which labels can be reached (§2).** "Suppose $1\subset y$" must mean a central unit. The unit in $Fy$ alone is insufficient, since $b$ itself has $1\subset Fb$. Also $\operatorname{Hom}(1,F(x\bar y'))\simeq\operatorname{Hom}(Fy',X)\ne0$. So whenever $x\bar y'$ is simple its restriction contains the unit. For $\mathrm{Vec}_G$ with $G$ abelian and nontrivial this leaves only the pure characters, which do not generate the centre. The method alone then cannot supply the generator bound in PR1 test 1. For $\mathcal H_3$ the label $b$ would suffice, as $b^2=\Sigma$. If $x\bar y'$ is reducible, the bound concerns its best simple summand, which is not identified.
2. **Say that the example has a continuous symmetry (§3).** The category has no nontrivial scalar grading, but the chosen bond commutes with all rotations $\operatorname{diag}(e^{i\theta},e^{-i\theta})$ as well as $s$. On $v_1$ the trial is the ordinary Lieb–Schultz–Mattis twist of that $U(1)$. The example proves the bound for a noninvertible **puncture**. It does not show the mechanism working without a continuous symmetry of the bond. More generally, (4) makes the closed $X$ line at each parameter commute with the unit-ring Hamiltonian, by (4) on unwrapped bonds and rotation of the closed diagram on the wrapped one. An exact path is thus a continuous family of line operators commuting with that Hamiltonian.
3. **State the extent of the Haagerup obstruction (§4).** It concerns crossings of a single $\rho$ strand. A crossing $X\rho^k\to\rho^kX$ that does not factor through single strands, tested only against a blocked bond, needs its own generation check. For degenerate bonds see the table below and C2.
4. **Separate three kinds of path (§§2, 4).** The obstruction uses continuity only. The estimate uses a Lipschitz bound. The certificate uses piecewise rational entries, which is sufficient and need not be available on every component. C3 shows that a continuous path can always be replaced by a Lipschitz one, so there is no gap between the first two. A numerical chain of small steps is not a certificate unless it is shown to lie in the exact solution set.
5. **Small repairs.**
   - §2 should ask for *orthonormal* fusion bases, so that matrix unitarity is categorical unitarity.
   - In §5 the conclusion on repeated eigenvalues should say "for inequivalent endpoints".
   - The truncation in §5 step 3 loses a further $C_0/E$ from the norm of the retained vector. The limit is unchanged.
   - Equation number (6) is missing.
6. **A consequence worth recording.** Step 2 of §4 answers the first open item of [W13](../../crossing.md#open) positively. Padding at every length forces $c=(1_Y\otimes A)e_Y$ for a half-braiding $e$, also when the detail is not simple.

## Stepwise check

**PR73.1.**

- **⟨1⟩1.** The zigzag gives $(1\otimes R)(R_X\otimes1)=(R^\natural\otimes1)(1\otimes R_X)$. Only $R^{\natural*}R^\natural=1$ is used, and $H$ acts on a disjoint factor. For a central crossing the bend is $(e^{\bar z}_u)^*$. Both unitarities are needed: the first cancels later crossings, the second the earlier ones. Unitarity of $R$ alone does not imply the second.
- **⟨1⟩2.** $\Phi\Phi^*$ is the right partial trace of $BB^*$, so $\|\Phi\|^2=\operatorname{Tr}_X1=d_X$. The earlier crossings come off from the inside outwards in the order required by step 1.
- **⟨1⟩3.** The transpose of $v^*$ is an isometry $\overline{y'}\to\bar y$. Applying step 1 to all $M$ crossings gives $\operatorname{Tr}_X(vv^*)=d_{y'}$ exactly. The norm does not need $v$ central. Compatibility with the seam does.
- **⟨1⟩4.** I redrew the bend. The return leg through $x$ cancels $R_1$ by naturality at $\operatorname{ev}_u$. The return leg through $\bar y$ becomes $e^y_u$ after the two displayed identities. No middle crossing is used as a natural map.

**Dependence on the identification of $Fx$ with $Fy$.** Changing it by a unitary $V$ on $X$ replaces $e^y_u$ by $(1\otimes V)e^y_u(V^*\otimes1)$. The unitary group of $\operatorname{End}(X)$ is a product of groups $U(n)$, hence connected. The same formula along a path $V(s)$ preserves both unitarities and (4). Thus existence of a path does not depend on the identification. The constant $L$ does.

**PR73.2.**

- **⟨1⟩1.** The mixed difference is the normalised partial trace of $A^*(H_B-H_A)A-B^*(H_B-H_A)B$. The two factors $2\|A-B\|$ and $2\|h\|\|A-B\|$ give the constant four.
- **⟨1⟩2.** $L_M$ commutes with $L_u^1$, so a common eigenvector exists without assuming a simple ground. After the shift both final crossings are terminal, so the wrapped bond costs zero. Position $i$ in one list pairs with $M-i$ in the other, with the same two crossings in opposite order. The sum has $M-1$ terms of size at most $4\|h\|L^2/(M-1)^2$.
- **QED.** The two trials lie in $x\bar y$ and $y\bar x$, and both deficits are nonnegative because the same $\Lambda_M$ bounds every puncture. This is the only place where opposite ramps are compared, and it needs the common subtraction. Discarding the complementary component is legitimate for the same reason. Simplicity of $x$ only names the sector. A degenerate charged top is allowed.

**PR73.3.**

- **⟨1⟩1–2.** Equivariance, simplicity of $x$, the central unit in $y$, the symmetric cup and $S(h)=|{++}\rangle\langle{++}|+|{--}\rangle\langle{--}|$ all check. Here $z(0)=\zeta$, $z(1)=1$ and $|z'|\le2\sqrt3$. The phase on two spins depends on their sum, which $h$ preserves.
- **⟨1⟩3–4.** The seam phases are $\zeta^{\pm2}$, an offset of one third of a grid spacing up to sign. The occupied indices remain the closest to zero, as $p/2-1/6<p/2+1/6$. Half filling is $g$ invariant.
- **QED.** With $M=2N$ the limit is $2N\cdot(2N/\pi)\cdot\pi^2/(18N^2)=2\pi/9$. Division by the frequency $2\pi$ of PR62.5 gives $1/9$. The modified example has top $M$ in both punctures and correctly shows that a path gives no lower bound.

**PR73.4.**

- **⟨1⟩1–2.** Unitarity extends (4) from the generators to the star algebra. The two-cell comparison gives $c(A\otimes1)=(1\otimes A)c$. The outgoing factor $A^{*j}$ preserves the test at $b+1$ cells, so W13 applies, with a formula continuous in the parameter. At the ends $A=1$.
- **⟨1⟩3.** The averaging map is the identity for equal lifts and continuous in the pair. The part of the L3 lemma used here precedes Schur's lemma and allows reducible lifts.
- **⟨1⟩4–5.** The blocks on $\rho^3$ have sizes $4,3,3,1,1,1$. All overlaps are nonzero and $y_0^2\ne z_0^2$. On $\rho^4$ the only outputs missing from $\rho^2$ are $g_1,g_2$, with unique predecessors $r_1,r_2$. My exact ranks below reproduce the full dimensions $37$ and $397$.
- **⟨1⟩6.** Both identities follow from $D^2=1+3D$ and L26 (2).

**PR73.5.**

- **⟨1⟩1–2.** Equation (8) uses $g_M=0$ at both ends and has no linear remainder. The list with a constant interior has $M-3$ equal links and two outer links. Nonnegativity then gives the stated lower bound and $g_\infty\ge0$.
- **⟨1⟩3.** PR6 G2 at $p=1$ needs V3–V4, A58.2 and a simple zero-energy line in the **unit** space only. The joint separation of V4 transfers the scalar to every puncture. I found no use of a charged gap, V5, charged simplicity or a stress tensor.
- **⟨1⟩4 and QED.** The two Hilbert–Schmidt norms are equal and so is their overlap, which gives (9). One subsequence fixes $\rho_*$ for all parameters, as the rigidity test requires. The obstruction applies to the whole trial and to states with the same local limit. The text correctly leaves projected components outside it.

## Dependencies

I read the cited statements and the steps used in A1–A2, A24 §1, A58, A70.1, A94.1, HJ10 §2, L3 §3, L6 §1, L26 §3, L83.2–3, W13, PR1–PR3, PR6, PR10, PR51.5, PR62.5 and PR71.3. They match their uses. PR62 is still untracked, and its current bytes `184a66e9…` appear in its signed review. I read PR74 for context only and did not review it. If it stands, its Potts bond has the $1/N$ upper bound without any such path, so condition 3 above is sufficient and not necessary.

## Diagnostics

These checks test the statements and prove nothing.

- The two supplied tests pass.
- Direct diagonalisation of the $g$-invariant hopping problem at $M=4,8$ agrees with both closed formulas to rounding.
- Random crossings on $\mathbb C^2\otimes\mathbb C^2$ with both unitarities reproduce the norm, both component weights and (2) on three links, to $10^{-14}$.
- The table gives the dimension of the algebra generated on $\rho^3,\rho^4$ by a bond with the stated channel partition. Full dimensions are $37,397$. The ranks are exact modulo two primes, which agree, and are lower bounds in characteristic zero. An earlier floating-point count at $\rho^4$ was unreliable and was discarded.

| Equal eigenvalues within each part, with $*$ the unit | Dimensions | Covered by |
|---|---|---|
| $*\vert0\vert1\vert2$ | $37,397$ | PR73.4 |
| $*j\vert k\vert l$, three cases | $37,397$ | Computation, then PR73.4 ⟨1⟩5 |
| $*\vert01\vert2$ and $*\vert02\vert1$ | $27,397$ | C2 |
| $*\vert0\vert12$ | $26,377$ | C2 |
| $*\vert012$, the cup | $5,14$ | Not covered |
| $*j\vert kl$, three cases | $18,369$ for $j=0$, otherwise $19,389$ | Not covered |
| $*jk\vert l$, three cases | $14,232$ for $l=0$, otherwise $15,268$ | Not covered |

The last row with $l=0$ contains the single-channel bond $P_\rho$.

## Proposed additions, not yet reviewed

**C1. Compatibility survives a quarter turn. Inputs.** Let $u$ have a symmetric standard cup $\kappa:1\to uu$ with both zigzags and $\kappa^*\kappa=d$. Let $R:Xu\to uX$ be unitary and $R^{[m]}$ its successive crossing of $m$ strands. Let $\mathcal G_m$ be the set of $T\in\operatorname{End}(u^m)$ with $(T\otimes1_X)R^{[m]}=R^{[m]}(1_X\otimes T)$. Use the turn $S(T)=(1_{uu}\otimes\kappa^*)(1_u\otimes T\otimes1_u)(\kappa\otimes1_{uu})$ of [A24 §1](../../turned-strip.md#1-the-cut). Suppose $\kappa\kappa^*\in\mathcal G_2$.

**Output C1.** $S(\mathcal G_2)\subset\mathcal G_2$.

**⟨1⟩1.** There is a unitary $A$ on $X$ with $R^{[2]}(1_X\otimes\kappa)=\kappa\otimes A$ and $(\kappa^*\otimes1_X)R^{[2]}=A(1_X\otimes\kappa^*)$.

**Proof.** Put $A=d^{-1}(\kappa^*\otimes1_X)R^{[2]}(1_X\otimes\kappa)$. Compose the hypothesis with $1_X\otimes\kappa$ on the right, then with $\kappa^*\otimes1_X$ on the left. Unitarity of $R^{[2]}$ gives $A^*A=AA^*=1$.

**⟨1⟩2.** $(1_{uu}\otimes A)R^{[2]}=R^{[2]}(A\otimes1_{uu})$.

**Proof.** The map $T=(1_{uu}\otimes\kappa)(\kappa^*\otimes1_{uu})$ is the product of the three translates of $\kappa\kappa^*$ on $u^4$, by the zigzags, so $T\in\mathcal G_4$. Compose $R^{[4]}(1_X\otimes T)=(T\otimes1_X)R^{[4]}$ with $1_X\otimes\kappa\otimes1_{uu}$ and expand $R^{[4]}=(1_{uu}\otimes R^{[2]})(R^{[2]}\otimes1_{uu})$. By step 1 the two sides are $d(1_{uu}\otimes\kappa\otimes1_X)$ applied to the two sides of the claim. Cancel the multiple of an isometry.

**⟨1⟩3.** For $T\in\mathcal G_2$, $R^{[2]}(1_X\otimes S(T))=(S(T)\otimes1_X)(1_{uu}\otimes A^*)R^{[2]}(A\otimes1_{uu})$.

**Proof.** Step 1 gives $R^{[2]}(1_X\otimes1_{uu}\otimes\kappa^*)=(1_{uu}\otimes A^*)(1_{uu}\otimes\kappa^*\otimes1_X)R^{[4]}$. The middle copy of $T$ passes $R^{[4]}$. Step 1 also gives $R^{[4]}(1_X\otimes\kappa\otimes1_{uu})=(\kappa\otimes1_{uu}\otimes1_X)R^{[2]}(A\otimes1_{uu})$.

**⟨1⟩QED.** Insert step 2 into step 3.

**C2. Degenerate Haagerup bonds. Inputs.** Use A94.1 and PR73.4 on pure $\rho$, with $h=c_*P_*+\sum_jc_jP_j$ Hermitian.

**Output C2.** If $c_*$ differs from every $c_j$ and the three $c_j$ are not all equal, no continuous path of unitary crossings obeying (4) joins inequivalent lifts. If $h$ is a scalar plus $A$ with PR10 (R), that is $S(A)\ge0$ and $S(A)P_*=0$, the same holds unless $h$ lies in the span of $1$ and the cup projection.

**⟨1⟩1.** Under the first hypothesis all four projections lie in $\mathcal G_2$ at each parameter.

**Proof.** Spectral projections of $h$ give $P_*\in\mathcal G_2$ and at least one $P_j$, since a partition of three labels into at least two parts has a singleton. C1 gives $S(P_j)=P_*+\sum_iX_{i+j}P_i\in\mathcal G_2$. Its four eigenvalues are $1,x,y,z$ in some order. They are distinct, since $x<y<0<z<1$. Take its spectral projections.

**⟨1⟩2.** Under (R) with $h$ outside the stated span, the first hypothesis holds.

**Proof.** Write $S(A)=\sum_jK_jP_j$ with $K_j\ge0$. As $S^2=1$, $A$ has eigenvalue $\sum_jK_j$ on $P_*$ and $\sum_jK_jX_{i+j}$ on $P_i$. If $\sum_jK_j=0$ then $h$ is scalar. Otherwise $|X_k|<1$ makes the first strictly larger than the others. If those three agree then $h$ is in the span.

**⟨1⟩QED.** Step 1 replaces the distinct eigenvalues in PR73.4. Apply its steps 4–5, then 1–3. Step 2 gives the last assertion.

**Meaning.** On a homogeneous pure $\rho$ chain whose common top comes from PR10 T-A, the exact path of §2 is excluded for every bond except a positive multiple of the cup plus a scalar. For the cup itself I have not decided whether a path exists. Its loop value exceeds two.

**Later proposal.** [PR75](../../reconstruction/biunitary-path.md) appeared in the worktree as I finished. It claims that the two unitarities alone already exclude a path from $b$ to any $1\oplus d_i$ on a single $\rho$, for every bond. I read only its statement. If it stands, it settles the cup and the uncovered rows above for these endpoints. C2 would remain independent of it, since C2 does not use the second unitarity and allows any pair of inequivalent lifts.

**C3. Continuous paths are enough. Inputs.** Let $\mathcal R$ be the set of crossings $Xu\to uX$ with both unitarities and (4), for fixed $X,u,h$. Use the finiteness of components and semialgebraic path connectedness of Bochnak, Coste and Roy, *Real Algebraic Geometry*, Theorem 2.4.4 and Proposition 2.5.13. I saw these cited in [arXiv:2203.03961](https://arxiv.org/pdf/2203.03961) and [arXiv:2605.02778](https://arxiv.org/pdf/2605.02778). The numbering still has to be checked in the book.

**Output C3.** Two points of $\mathcal R$ joined by a continuous path in $\mathcal R$ are joined by a Lipschitz path in $\mathcal R$. There is $\delta>0$ such that every list in $\mathcal R$ with successive distances below $\delta$ stays in one component.

**⟨1⟩1.** $\mathcal R$ is a compact real algebraic set with finitely many components.

**Proof.** The adjoint is real linear and the bend (1) complex linear, so the conditions are real polynomial equations on a finite-dimensional real space. Unitarity bounds the set. Apply the cited finiteness.

**⟨1⟩2.** Two points of one component are joined by a path of finite length.

**Proof.** Take a continuous semialgebraic path. Each real coordinate is monotone on finitely many intervals, so it has bounded variation.

**⟨1⟩QED.** Parametrise the path in step 2 by constant speed. Its Lipschitz constant is its length in the operator norm. The finitely many compact components in step 1 have positive mutual distances. Take $\delta$ to be the smallest, or any positive number if there is one component.

**Scope of C3.** It gives existence of $L$ without a value, and does not produce the rational certificate of §2.
