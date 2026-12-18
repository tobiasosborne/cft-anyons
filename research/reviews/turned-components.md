# Independent review of A73

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writers Gemini 4 Neon (idea) and GPT-6.3 Astra (development). Reviewed [turned-components.md](../turned-components.md) at SHA-256 `72b66f6f8885844119f5955fece0e3fb857d5d3d9b8c8592464cf3f3c56c705b`.*

**Verdict.** A73.1 and A73.2 are accepted on this revision as stated. Both hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, $0<b<a<1/2$, on the joint extraction fixed in the §1 inputs, and conditional on the reviewed inputs A48, A51, A52, A53, A60, A61, A62, A64, A65, A66, A67, A68, L6, L78 and L83. No step fails. One bound at §1 ⟨1⟩2 ⟨2⟩2 is misprinted and is corrected in R1. Two compressed justifications are spelled out in R2 and R3. The **Scope** paragraph lies outside the numbered argument and is consistent with it.

## Findings by step

- **§1 ⟨1⟩1 ⟨2⟩1 (repeated bands on a resized ring).** The target ring has $l=mk+\sum_ij_i$ with $l/n\to u=ma+\sum_ix_i>a$, so each copy occupies the fraction $a/u<1$ and A65.2 permits such a target arc. The A62 image of the centred copy is stationary by local time comparison as in A65.1 ⟨1⟩1, and A66.2 gives $\alpha_s(Q)=Q$ for every $s$ directly. A64.3 then identifies the actions of all roundings of the offsets. The step is correct.
- **§1 ⟨1⟩1 ⟨2⟩2 (weak to strong).** The expansion gives $\|B_lV_l\xi-V_lQ\xi\|^2\le\langle V_l\xi,B_lV_l\xi\rangle-2\operatorname{Re}\langle B_lV_l\xi,V_lQ\xi\rangle+\|V_lQ\xi\|^2$ from $B_l^2\le B_l$. Weak compression convergence and Gram convergence send the right side to $\langle\xi,Q\xi\rangle-\|Q\xi\|^2=0$. The norm is taken in the full finite space, as claimed. Uniqueness of the weak cluster point uses faithfulness of the unit restriction in A68.1. Correct.
- **§1 ⟨1⟩1 ⟨2⟩QED.** The copies have disjoint supports with positive gaps, so they commute and their product is a positive contraction. L78.3 step 1 gives strong convergence of the product to $Q^m=Q$. The trace comparison is the A65.1 ⟨1⟩1 trace formula applied to two implementing sequences of one stationary projection, with the A48.3 tails. See R2.
- **§1 ⟨1⟩2 (turned matrix expansion).** The turned trace of the $m$-copy torus is $\operatorname{Tr}(S_n^{j_1}V_n\cdots S_n^{j_m}V_n)$ with all coupons on one row, so the transverse seam avoids them as in A61.1 ⟨1⟩2. Entries obey $|v_{ij}|\le\|V_n\|_{\rm HS}$, bounded by A61.1 ⟨2⟩2. In ⟨2⟩2 the displayed bound $\gamma_{i,n}\le C_0-\log i$ is off by the factor $\delta$. See R1. The tail estimate in ⟨2⟩QED is uniform in $n$ and justifies the interchange. Correct after R1.
- **§1 ⟨1⟩3 (power traces).** Both sides of the comparison describe the same $u=ma+\sum_rx_r$. The single copy contributes only diagonal exponent tuples, with coefficient $e^{(m-1)a\gamma}\operatorname{Tr}V_\gamma$. The diagonal coefficient on the $m$-copy side is $\operatorname{Tr}V_\gamma^m$ because the block of each finite exponent is finite. Uniqueness for absolutely convergent series with real exponents, finitely many above each threshold, holds one variable at a time on the open orthant. Correct.
- **§1 ⟨1⟩4 (power series).** $\operatorname{Tr}D_\gamma^m=\operatorname{Tr}D_\gamma$ for all $m\ge1$, and the generating identity $\sum_{\lambda\ne0}n_\lambda\lambda/(1-s\lambda)=t/(1-s)$ forces every nonzero eigenvalue to equal one, with $t=n_1$. This holds for nondiagonalisable blocks. Correct, and $m_{w,y}(\gamma)\ge0$ follows.
- **§1 ⟨1⟩QED.** For $E=1$ the formula returns the eigenvalue multiplicities of the empty transfer, a useful sanity check. Correct.
- **§2 ⟨1⟩1.** A65.1 gives the dichotomy for each puncture at all $u>b$, hence on $u>a$. A functional vanishing on $C\mathbb C^S$ annihilates every coefficient vector by uniqueness of the combined finite sum of series. Correct.
- **§2 ⟨1⟩2.** The normalised vector tends to $e_1$ by the simple unit ground and the positive bottom of the other punctures in A48.2–3. $Ce_1=\mathbf d/\mathcal D$ is A60.1 (1), confirmed independently by A78.1. Each $Ch_y(1)$ is a convergent series of vectors in the closed space $V$. Correct.
- **§2 ⟨1⟩3.** ⟨2⟩2 is the identity $d_{I(i)}=\mathcal D d_i$ for the induction, with $\mathcal D=\sum_id_i^2$ as in L6 where $D^2=\mathcal D$. The field argument in ⟨2⟩1 is correct.
- **§2 ⟨1⟩QED (dimension span).** With a basis $b_1,\ldots,b_r$ of integer vectors and $\mathbf d=\sum_jc_jb_j$, every $d_w$ lies in $\mathbb Zc_1+\cdots+\mathbb Zc_r$, so $[K:\mathbb Q]\le r\le|S|$. Correct.

## Repairs and supplements

**R1 (replaces the bound in §1 ⟨1⟩2 ⟨2⟩2).** With $\sum_ie^{\delta\gamma_{i,n}}\le K_\delta$ eventually and decreasing order, $ie^{\delta\gamma_{i,n}}\le K_\delta$, so $\gamma_{i,n}\le(\log K_\delta-\log i)/\delta$ and $\sup_{i>L}e^{\delta\gamma_{i,n}}\le K_\delta/L$. The remaining argument uses only this form.

**R2 (trace comparison in §1 ⟨1⟩1 ⟨2⟩QED).** *Inputs.* The positive contractions $A^{(1)}$ (centred copy) and $B=A^{(1)}\cdots A^{(m)}$ on the target ring, both implementing $Q$ in every puncture by ⟨2⟩2 and L78.3. The A65.1 ⟨1⟩1 trace formula. *Output.* Both bulk-normalised traces tend to $e^{ya(u)}\operatorname{Tr}(e^{-(y/u)D_{z,u}}Q_z)$.

**⟨1⟩1.** Each of $A^{(1)}$ and $B$ is a positive contractive word sequence implementing $Q$ with adjoints in a proper arc with clearance.

**Proof.** Disjoint supports give commuting factors, so $B\ge0$ and $\|B\|\le1$. Self-adjointness gives the adjoint statement. Implementation is ⟨2⟩2 and L78.3 step 1.

**⟨1⟩QED.** A65.1 ⟨1⟩1 applies to any such sequence and gives the displayed limit, which depends only on $Q$.

**R3 (translation in §1 ⟨1⟩1 ⟨2⟩1).** The phrase "A66.2 fixes it under spatial translations" is exactly the first clause $\alpha_s(P)=P$ of A66.2 applied on the target ring. No appeal to finiteness of the centre is needed.

## Diagnostic

For the half-$E_8$ input the $E_8$ graph with $d=2\cos(\pi/30)$ gives $[\mathbb Q(d_Y):\mathbb Q]=4$, so (3) predicts at least four present central labels. This is a consistency check and was not used.

## Scope of acceptance

A73.1 and A73.2 are accepted as stated on the indicated extraction. Nothing is rejected. Both results inherit the A48 hypotheses, the A68 seam copy caveat and the reviewed inputs listed above. The study does not identify which labels are present beyond the count, does not show $H_\Omega$ exhausts the unit heat space and assumes no conformal covariance.
