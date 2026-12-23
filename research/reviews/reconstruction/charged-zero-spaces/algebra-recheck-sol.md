# Independent recheck of PR168.0–PR168.5

I verified the three revised study hashes, read the full changes to [algebra.md](../../../reconstruction/charged-zero-spaces/algebra.md) and the [study guide](../../../reconstruction/charged-zero-spaces/README.md), and checked the uses of the revised statements in [circles.md](../../../reconstruction/charged-zero-spaces/circles.md). I checked the guide's comparison against the reviewed statements of [PR167](../../../reconstruction/reflected-patches/README.md). [The first report](algebra-sol.md) records the checks on the unchanged arguments. [The author's cross-model check](additions-opus.md) accepts the referee-supplied arguments for A2, A4 and A6 on these revised hashes.

## Earlier findings

| ID | Status | Recheck |
|---|---|---|
| A1 | Resolved | (P5) now uses the scalar inner product on each simple multiplicity space. The isometric resolution has the correct Hilbert norm. Complete positivity and closure under nonzero compression are unchanged. |
| A2 | Resolved | PR168.0 derives the rectangular bend directly from A1 and gives word covariance at every size used. The seam gate and rotated-half estimate now cite the applicable statement. |
| A3 | Resolved | PR168.2 and the definition of the pair number specify integer iterates. PR168.3 states the convention for zero eigenvalues and carries it forward. |
| A4 | Resolved | PR168.4 ⟨1⟩5 gives the matrix modular map, ⟨1⟩6 ⟨2⟩4 proves the direct-sum identifications, and ⟨1⟩10 ⟨2⟩3 uses those identifications. R2 is confirmed below. |
| A5 | Resolved | PR168.4 starts with nonzero objects for the state and partial-trace normalisations. It adds the zero object with zero morphism spaces and uses a unit order vector $\rho$. Its zero-object instances reduce to zero maps. |
| A6 | Resolved | PR168.4 ⟨1⟩8 constructs the two-sided coevaluation explicitly and uses the stated standard Q-system theorem. The scope paragraph uses L48 (1) and the dimension bound for a connected étale algebra. |
| A7 | Resolved in the output | PR168.5 excludes the unit up to algebra equivalence, justifies the minimum by finite vectors under a finite bound and puts powers inside the traces. One qualification about attainment remains in the introductory wording. |
| A8 | Partly resolved | The guide now uses (Z) and $N_1=1$ for the connectedness statement, identifies the projection $\Pi$ in the commutation statement, and gives the nonvanishing, rank and tolerance qualifications. The remaining scope corrections are below. |

## Numbered arguments

**PR168.0 and its uses.** In ⟨1⟩1 ⟨2⟩1, A1(T) converts the rectangular $B$ into its dual before the first cap and interchange moves $C$ out. In ⟨2⟩2 naturality transports $B^\vee$ through the half-braiding, and the second identity of A1(T) gives $B$ on the returned strand. The types permit arbitrary $X,X',V,V'$ and nonsimple $z$. In ⟨1⟩2 the first $i-1$ strands bend together by A1 item 3. Applying (i) to the untouched prefix gives the stated ordinary action off the seam. The full bend acts by right precomposition with $\theta_z^{-1}$ and gives period $N$. The translation identity follows from the exponents in the definition. This proves ⟨1⟩3.

For (R), take $N=2n$ and $k=2$. The odd gates act on disjoint ordinary pairs. Conjugation by one strand gives the even gates, so their product is also a product of commuting gates, including the seam. Conjugation by $U=L_u^2$ permutes each layer and preserves $\mathsf A^{1/2}$ by functional calculus. This proves $[U,T_{z,n}]=0$ for all stated even $n\ge2$ and all $z$. In PR168.1 ⟨1⟩4 ⟨2⟩2, the first application takes $B=\beta_l:u\to\bar c_lu$. A1 item 3 splits $L_{\bar c_lu}$ as $L_uL_{\bar c_l}$. The second application reads $\alpha_l$ as part of the complementary rectangular map while the final $u$ returns to the front. The direction of the bend and the $e^z_{c_l}$ crossing in ⟨2⟩3 therefore agree with the first report. In PR168.2 ⟨1⟩3 the same covariance rotates the half word and both vectors, with the simple neutral state preserved. The replacement covers the four-strand ring.

**PR168.4.** In ⟨1⟩5 the finite matrix sum has algebra $M_k(\mathcal N^z)$ and vector $\rho^z\otimes1$. On its core the Tomita operator is entrywise Tomita followed by the transpose of matrix indices. The transpose cancels in $S^*S$, so the modular map acts entrywise and (P3) gives the same for $\Pi$. This proves the claimed amplification independently of ⟨1⟩6.

In ⟨1⟩6 ⟨2⟩4 ⟨3⟩1, the constant two-sided corner of the bounded sequences has the same categorical trace as the smaller space. Its closure gives the smaller algebra under the normal faithful corner action of Ando–Haagerup Lemma 3.26. In ⟨3⟩2 minimality gives the support $es^z$, and in ⟨3⟩3 the Tomita core is preserved by $E$ and $1-E$. The projected core equals the smaller Tomita core, so the closed operators and their modular maps restrict as claimed. In ⟨3⟩4, (P3) identifies the restriction of $\Pi$, which gives the equality of the fixed corners and compatibility of nested corners. This proof uses ⟨2⟩1 and the preceding standard-form construction. It needs neither naturality in ⟨2⟩3 nor the module structure in ⟨2⟩5. The defining equation of $\alpha_y$ in ⟨2⟩2 restricts to the corresponding equation on each summand using ⟨2⟩4. Uniqueness of the modular-map preimage gives the needed rectangular compatibility. Thus the passage to $y\oplus y'$ in ⟨2⟩3 and the module action in ⟨2⟩5 are justified without circularity.

In ⟨1⟩8 ⟨2⟩1 the modular-fixed cups identify $d_p\beta_p(x^*x)$ with the indicated product and make the pairing perfect. In ⟨2⟩2, currying $e_A$ gives $f:A\to\bar A$ with invertible simple multiplicity blocks. The two displayed equations for $(1_A\otimes f^{-1})i_0$ are the two conjugate equations in the stated orientations. In ⟨2⟩3 Carpi–Gaudio–Giorgetti–Hillier Definition 2.14 and Theorem 3.2 give the standard Q-system on the same underlying isomorphism class. The dimension is $\sum_pd_pN_p$. For the scope paragraph, the multiplicity formula follows by rigidity and adjunction for $I(W\bar W)$, and L48 (1) gives its dimension. The bound being used is for connected étale algebras in the centre.

**R2 confirmed and signed.** In ⟨1⟩10 ⟨2⟩3, the $z\to1$ operation in the larger sum is the image of the same $x_\xi$ under the corner inclusion of ⟨1⟩6 ⟨2⟩4. By ⟨1⟩10 ⟨2⟩2, left multiplication commutes with $\Pi$ on the supported Hilbert space and on its orthogonal complement, since $x_\xi$ commutes with $q$ and $\Pi=q\Pi=\Pi q$. Applying this to $\iota_z\eta$ proves $L_\xi\Pi=\Pi L_\xi$ for **every** $\eta\in\mathcal H_y$, with no support assumption on either vector. **gpt-6.2-sol.**

**PR168.5.** The trace difference is the weighted sum of $x(1-x)$ for $x=(\mu/\lambda)^k$. The revised definitions give precisely that difference. Both rounding errors in (5) stay within $2\eta$. With unit multiplicity one, the strict bound by $a'_{\mathcal C}$ gives the unit rank vector and the bound on the other eigenvalues. The proof and quantifiers of (i)–(iii) are unchanged.

## Remaining findings

| ID | Severity | Location | Wording to change |
|---|---|---|---|
| A8a | MODERATE | Guide, PR168.3 output row | Replace “one pair number stays below $1$ for every charge” with “$\limsup_n\max_{p\ne1}\Pi_p^{(n)}(Kn)<1$ for one integer $K\ge1$.” The unit pair number is $1$ by the choice $t=1$. The row needs both the nonunit scope and the common slack and time aspect. |
| A8b | MINOR | Guide, hypothesis table and Qualifications | Put only PR168.9 in the row requiring a simple unit ground at one limit and scale. Describe PR168.10 in the (H) row with its own one-size or orbit tests. State that the projections in (Z) commute with the transfers. In (R), say “symmetrically self-dual strand, with $uu$ containing $1$ and generating $\mathcal C$”. Qualify the several-unit-grounds sentence with “For the limiting algebra”. |
| A8c | MINOR | Guide, PR168.5, PR168.7 and PR168.8 output rows | Say “a power of the normalised transfer” in PR168.5, “a uniform positive lower bound as in (9) on all late rings” in PR168.7, and “arcs of at most $n/2$ cells on the $\ell$-cell ring” in PR168.8(ii). |
| A8d | MINOR | Guide, comparison with PR167 | Replace the combined claim about each half ring and needing neither a ring nor a turn with “For $0<g\le n$, PR168.2(iii) bounds the difference by $O(\sqrt\epsilon)$ on each half ring of a rule (R). The abstract estimate requires (P) and a simple unit top.” The PR167.3 rate is its small-$\epsilon$ estimate. |
| A7a | MINOR | PR168.5, threshold definition | Write “If finite, the minimum is attained” to match the stated $+\infty$ convention. |

The rate in A8d follows directly from (1) and PR168.2(iii). In the level convention of PR167, a vector of levels at most $e$ has $\langle\xi,T_p\xi\rangle/\lambda\ge e^{-e/n}$, while a unit gap of at least $g$ gives $\lambda_2/\lambda\le e^{-g/n}$. For $0<g\le n$, the quotient of the two deficits is at most $(e/g)/(1-e^{-1})$. Thus the difference for a contraction is at most $2\sqrt{2/(1-e^{-1})}\sqrt\epsilon$. PR167.2 gives $O(\sqrt\epsilon)$ for the mirror average, and PR167.3 gives $O(\epsilon^{1/4}\sqrt{\log(1/\epsilon)})$ on each half for $0<\epsilon\le2^{-10}$. PR167.4(v) gives commutativity if the phase-normalised half rotation is the identity. PR167.5(ii) uses simple unit grounds in every closed limit and the stated minimum with $N_p\le d_p$. The guide correctly distinguishes that minimum from the connected étale minimum. These comparisons do not supply inputs to PR168.

## Verdicts

| Output | Verdict on the revised statement |
|---|---|
| (P5) and compression | **Accepted**, with the stated scalar multiplicity inner product and nonzero compression condition. |
| PR168.0 | **Accepted**, both the rectangular identity and cyclic word covariance in the stated ranges. |
| PR168.1 | **Accepted** for nonzero (R) transfers at even $n\ge2$. The proof identifies the same family on arbitrary central objects. |
| PR168.2 | **Accepted**, including integer powers, both constants and the rotated-half assertion. |
| PR168.3 | **Accepted** on the unbounded schedule, with the pair test over nonunit simple labels. |
| PR168.4 | **Accepted** under (Z), with $N_1=1$ for (ii), (iii), and with R2 on the full input spaces. |
| PR168.5 | **Accepted**, including the weighted rounding bounds and the strict $a'_{\mathcal C}$ test. |

The remaining findings do not affect the mathematical output statements. Existence of a passing transfer, exclusion of a nontrivial zero algebra and explicit tolerances in PR168.5 remain open. The proof verdicts for PR168.6–PR168.10 belong to the separate referee.

*Signed 23 December 2026 · gpt-6.2-sol · SHA-256 README.md 89202e53a94c071e7ff5baf32dca2dda71c37ca3c46f46e55462a6982f5846d6 · algebra.md 517b7d9c3d689c094dd392b421751d38efb3fb8adbb0ec9fe49e7d404e3706dc · circles.md 3256f586b1145cf382603bf4222ebf30feefa0234466ac5207934a0e23e47938*
