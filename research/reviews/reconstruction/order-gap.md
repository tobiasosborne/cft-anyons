# Independent referee report on PR58

19 December 2026. Signed **Claude Opus 5.5**. Reviewed [order-gap.md](../../reconstruction/order-gap.md), by Sol, at SHA-256 `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff`. The verdict covers those bytes only.

**Verdict.** Pass. PR58.1, PR58.2 and PR58.4 hold on their stated hypotheses. PR58.3 holds too, and its necessity direction is conditional on PR51.5, which is under separate review. No step needs repair. There is no blocking finding and no required mathematical amendment. Three editorial changes are recommended below.

## Inputs and their status

| input | SHA-256 | status used here |
|---|---|---|
| [PR47](../../reconstruction/neutral-pair.md) | `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` | reviewed, unmodified since `989c300` |
| [PR48](../../reconstruction/neutral-tests.md) | `5ecf204edd06441e8f660caecf7918b94600730ca714b55cc4cd01630e34556b` | reviewed, unmodified since `989c300` |
| [PR51](../../reconstruction/charged-order.md), as submitted with PR58 | `5352d01080433d003855939f656f52c741cc2d2cfa6702e506a3385641bd9bdf` | named input, [separate review](charged-order.md) |
| PR51, revised during this review | `b86e2e83b2ad8244225c0522eefbd809b7b3f42049a33411341cf39fc0a43cec` | named input, awaiting its recheck |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` | reviewed |
| [PR6](../../reconstruction/puncture.md) | `bce2cefaad95e5b3d4d4bf58f9dc6bdb24282b740855720d6caa737517abf816` | reviewed |
| [A1–A2](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | reviewed |
| [A54](../../arc-fields.md) | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` | reviewed |
| [A57](../../endpoint-exchange.md) | `ee0932155e1ddccab560b39487120a172a9d0e90b3f357d023064d1f3b04e00d` | reviewed |
| [A70](../../charged-spectators.md) | `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d` | reviewed |
| [L3](../../tube-paths.md) | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` | reviewed |
| [L6](../../tube-product.md) | `97db7f1243b862954331cde48fe027ce96f714265885d80cdae7e6ff6189f594` | reviewed |

I compared the two PR51 versions line by line. The parts used by PR58.1, PR58.2 and PR58.4 are unchanged. These are PR51.1, step 2 of PR51.2, PR51.3(b), PR51.4 and PR51.7–8. The statement of PR51.5 is unchanged and its proof now gives more detail. The correction concerns invariant **mixed** states. PR58 uses the certainty equality only for the vector state $\Omega_n$, so the correction does not affect it.

## What is established and from what

1. **Finite identities under (F), with no dynamics.** Formula (4). The clipping bound. Membership of $x_n$ in $M_n$ and $E_n(x_n)=0$. The two entropy lower bounds as functions of the finite probabilities.
2. **Finite bound under translation invariance.** For an antipodal pair as in §4 and a vector state that is a shift eigenvector, $f_n(I)\le\log\mathcal D$ at every late size. No gap or extraction is used.
3. **Statements on an extraction.** PR58.1, PR58.2, and the count and saturation in PR58.4. They use PR47.1 with V3–V4, the simple gapped unit ground and $D_n\ge0$ on the joint sum. They do not use PR51.5.
4. **The equivalence PR58.3.** Sufficiency is item 3 with the reviewed PR47.4 or PR48. Necessity also uses PR51.5.

## PR58.1. One pair of windows

- **⟨1⟩1 / ⟨2⟩1.** PR47.1 gives one global $U$ with representatives in every open arc. Two placements in one proper chart give the same simultaneous family with the same conjugate, by V4 step 5 substep 3. Cutting in one complementary gap puts both windows in such a chart. Extension to the full window word preserves the maps and does not raise the coupon norm. [A54.2 step 4](../../arc-fields.md#2-a-local-coupon-and-its-conjugate)
- **⟨1⟩1 / ⟨2⟩2.** I recomputed the clipping. With $P=t^\sharp t^{\sharp*}=\operatorname{ptr}^L(t^*t)$ the new first square is $cPc\le1$ and the new conjugate is $ct^\sharp$. The bound is needed on the unit column and in fact holds on every input. PR47.1 makes every $U_q$ isometric, so the action of $P$ tends strongly to one on **all** incoming labels. This is needed for the conjugate, whose clipping acts on the output space $H_{\bar p}$. The function $\max(1,x)^{-1/2}$ is continuous on a fixed bounded spectrum, so polynomial approximation suffices. The clipped adjoint is $cB^*$ on the unit space and converges as well.
- **⟨1⟩2.** Both endpoints intertwine each gap algebra, including the gap containing the cut after recutting. Hence $x_n\in M_n$ and $\|x_n\|\le1$. PR51.4 deletes it for $p\ne1$, also when $Fp$ contains the unit of $\mathcal C$. The expectation $\langle B_{1,n}\Omega_n,B_{2,n}\Omega_n\rangle\to\|\xi\|^2=1$ uses norm convergence of both columns in the full output. The binary entropy of $(a,1-a)$ against $(1/2,1/2)$ tends to $\log2$ as $a\to1$.
- **Order of limits.** The arcs are fixed, then size tends to infinity. The subsequence realising the lower limit is taken **before** the further extraction. Ordered energies, and so $\ker D_p$, persist. Nothing is claimed for windows shrinking with $n$.
- **⟨1⟩QED.** The assumed sign $D_n\ge0$ on the joint sum turns a vanishing second energy into a zero vector. The unit gap places it at a nonunit label. The contradiction needs one pair only.

## PR58.2. The weighted count

- **⟨1⟩1.** I checked types and order in $M\cong\bigoplus_a\operatorname{End}(XaY)$. The product of the two blocks gives $Q:Fq\to Fp$ and then (E) of L6 with $x=Q$. At equal labels the half-braiding on $X$ cancels, leaving $t_pt_q^*$. The trace restricts to $\mathcal D\operatorname{Tr}_X\otimes\operatorname{Tr}_Y$ on $N_n$, so the factor is exactly $d_p^{-1}$. The result is orthogonality for the $N_n$-valued product as well as for the trace. [L6 (E)](../../tube-product.md#1-setting)
- **Independent check of (4).** Put $X=Y=1$ in the trace pairing. Then $x_a$ is a scalar $s_a$, and (4) becomes the isometry in L3.1 with seam and word equal to the unit. For the Fibonacci label $\tau\boxtimes\bar\tau$ one has $s_1=1$, $s_\tau=-\varphi^{-2}$. The mean is zero, and $(1+\varphi^2\varphi^{-4})/(1+\varphi^2)=\varphi^{-2}=1/d_p$, as claimed. This checks the averaging only, since these words do not satisfy (F).
- **⟨1⟩2 / ⟨2⟩1.** With the conventions of A70.1 both rotated vertices are identities. This gives $K(v)S_p=U^*/\sqrt{d_p}$ and $K(w)T_{\bar p}=S_1^*/\sqrt{d_p}$, hence (5).
- **⟨1⟩2 / ⟨2⟩2.** A70.3 (3) with $T$ on the left and $S$ on the right, unit input, is $S_pU=K(c_{\bar p,p})T_{\bar p}S_1$. Contravariance gives $K(v)K(c_{\bar p,p})=K(c_{\bar p,p}v)$, so the phase is on the stated side. A shorter argument is R1 below.
- **Comparison with V5.** V5 finds $S_1^*S_1=d_p1$ for a unitary family under the joint gap. Here $S_1^*S_1=1$. There is no conflict, since a charged zero violates that gap and $T_{\bar p}$ need not be onto. V5 is not used.
- **⟨1⟩2 / ⟨2⟩3 and QED.** The translated unit column has vacuum output $e^{itD_p}\xi=\xi$. V4 identifies the whole family and its conjugate from that vector, so $S_1\Omega$ is time invariant. The map $\xi\mapsto S_1\Omega$ is additive by uniqueness, conjugate-linear and isometric. Its return map for $\bar p$ is the inverse. Hence $m_{\bar p}=m_p$.
- **⟨1⟩3.** Equality of states for every unit vector in $\ker D_p$ polarises to $U_i^*U_j=\langle\xi_i,\xi_j\rangle1$. In (6) the diagonal needs both tensor factors to converge to one. The right one uses the first square and the left one uses $S_1^*S_1=1$. Off the diagonal it suffices that one factor kills $\Omega$ in the limit while the other stays bounded. For different labels (4) is exactly zero.
- **⟨1⟩QED.** The probability of $Y_n^*Y_n/L^2$ under $\omega_n\circ E_n$ tends to $(1+\sum_id_{p_i}^2/d_{p_i})/L^2=1/L$. This gives $\log L$ with $L=\sum_pd_pm_p$. The multiplicities are finite by the heat trace. For a nonselfdual zero label the dual contributes separately, which is the factor in (3).
- **Control.** The product vacuum of PR51.6 has $m_p=\dim\operatorname{Hom}(Fp,1)$, with $\sum_pd_pm_p=\mathcal D$, and its exact order is $\log\mathcal D$. The bound (2) is attained there.

## PR58.3. Circularity, reflection and survival

- **No circular use of the gap.** PR47.1 uses V3–V4, unit simplicity and the stress actions. PR47.4 step 1 and PR48.2 steps 1–2 supply these before any joint gap. Neither uses V5, the pair response or the presence of a charge. PR51.5 uses the joint gap, but only in the direction where that gap is the hypothesis.
- **No hidden survival.** PR51.5 allows $H_p=0$. Its use of G2 needs V4, the shifts, positivity and the joint gap. It does not need V5, unitary endpoints or any lowest-energy bound. I checked this against the proof of G2.
- **Role of (R).** Reflection gives $D_n\ge0$ on all punctures, the joint heat growth and (II) from unit-ring data, and it lifts the unit window test to joint preparation. It plays no part in the order argument. Without (R) these remain assumptions on **all** punctures. PR58 then replaces only the gap in the nonunit punctures.
- **Meaning of the equivalence.** The joint gap gives the **existence** of a passing pair. A pair fixed in advance can fail when the gap holds. Under the same hypotheses PR51.5 makes $f_n(I)$ close to $2\log\mathcal D$ when the two gaps are short. Failure at one pair therefore proves nothing.
- **Necessity.** Choose a separation below half a turn and antipodal windows shorter than the bound of PR51.5. This gives an upper limit below $\log2$, hence below every threshold in §2.
- **Survival.** The order test proves the joint gap. PR58 does not derive bounded lowest energies for the other charges. The separate test $\liminf_nR^{\rm loc}_{p,n}(\tau)>0$ on a generating set does, since $R_{p,n}(\tau)\le(2/(\tau e_{p,n}))^2$ with $e_{p,n}>0$ the lowest energy at $p$. Use one $\tau$ inside the collar of PR48.1 and then V5.
- **Controls.** The PR15 and PR14 statements agree with PR51.7–8, X1 and PR14 §1 step 4. In PR15 the preliminary condition (I) fails, so PR58.1 does not apply there. The order test may pass, which shows that it cannot replace preparation.

## PR58.4. Shifts and saturation

- **⟨1⟩1.** Both windows move by the same integer nearest $n/4$. The error is at most half a cell, so a fixed clearance absorbs it at sizes of any residue modulo four. The unit ground is simple, so its line is a shift eigenline. Enlarging the shifted windows to the two gaps is allowed by PR51.3(b), since all the arcs have positive length and satisfy (F) at late sizes. The exchanged partition has order $f'_n(J)$. Adding $f_n(I)+f'_n(J)=2\log\mathcal D$ gives $f_n(I)\le\log\mathcal D$. Such windows exist, for instance with half-widths below one eighth of a turn.
- **⟨1⟩2.** The two bounds give $\sum_pd_pm_p\le\mathcal D$. Equality squeezes $f_n(I)$ to $\log\mathcal D$ along the extraction.
- **Fibonacci.** The only nonunit simple of twist one is $\tau\boxtimes\bar\tau$, with dimension $\varphi^2$ and $1+\varphi^2=\mathcal D$. So $m=1$ and saturation holds at any charged zero. Here $L_{\mathcal C}=\mathcal D$.

## What this says about arbitrary categories

- The argument covers every nontrivial unitary fusion category, with noninvertible charges and multiplicities. The test uses the unit ground, the word algebras and the dimensions.
- It is a conditional implication. No interaction is shown to pass for any category. The preparation, wave, unit gap and positivity inputs are untouched.
- The bound (2) is a lower bound. The study rightly leaves equality below saturation open. The proof does not identify $\bigoplus_pm_pp$ with an algebra object.
- For antipodal windows $\log\mathcal D$ is free and carries no information. By R2 the threshold $L_{\mathcal C}$ never exceeds $\mathcal D$. When the two agree, as for Fibonacci, any uniform gain below $\log\mathcal D$ suffices under §1.

## Recommended amendments

None affects the verdict. A new version needs its new hash recorded.

1. **§2 ⟨1⟩1–2.** The symbol $R_p$ denotes the right coupon in step 1 and the central cup in step 2. Rename the coupon.
2. **§3, Output.** Replace "one still needs uniformly bounded lowest energy" by a statement that PR58 does not supply this bound. The concurrent proposal [PR59](../../reconstruction/order-quantization.md), seen at SHA-256 `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7`, claims that the joint gap, heat growth and (I) imply it. I have not refereed PR59 and nothing here depends on it.
3. **Dependency.** Record the final accepted hash of PR51 beside PR58.3. Until PR51.5 is accepted at that hash, list the necessity direction as conditional.

## Two proposed additions by the referee

These are **proposed** and need review by another model. The verdict does not use them.

### R1. A shorter proof of the conjugate square

**Inputs.** Let $\mathcal C$ be a unitary fusion category and $p\in\operatorname{Irr}Z(\mathcal C)$, $p\ne1$. Take an extraction as in PR47.1 with a unit vector $\xi\in\ker D_p$. Let $T$ be the simultaneous family adding $p$ with $T_1=U:H_1\to H_p$ from PR47.1, and $S$ its conjugate, with $S_1:H_1\to H_{\bar p}$ bounded. Use [A57.1](../../endpoint-exchange.md#1-the-exchange-on-an-ordered-arc) for paired limits, with the unit phase $\omega_{\bar p}$.

**Output.** $\omega_{\bar p}=1$ and $S_1^*S_1=1_{H_1}$.

**⟨1⟩1.** There are coupons $t_n$ on a left support and $u_n$ on a separated right support of one chart such that $B_p(t_n),B_p(u_n)$ both implement $U$, and $B_{\bar p}(t_n^\sharp),B_{\bar p}(u_n^\sharp)$ both implement $S_1$, with adjoints on physical inputs.

**Proof.** PR47.1 gives representatives in each support with the same unit column. V4 step 5 substep 3 identifies the simultaneous families and their conjugates after padding.

**⟨1⟩2.** $U^*U=\omega_{\bar p}S_1^*S_1$.

**Proof.** Apply A57.1 (1) to the padded coupons of ⟨1⟩1 and pass to the limit of both products.

**⟨1⟩QED.** The left side of ⟨1⟩2 is $1_{H_1}$ by PR47.1. So $S_1^*S_1=\overline{\omega_{\bar p}}\,1_{H_1}$. A positive operator that is a scalar of modulus one is the identity, hence $\omega_{\bar p}=1$ and $S_1^*S_1=1_{H_1}$. This replaces PR58.2 ⟨1⟩2, ⟨2⟩1–2 and the twist part of its QED. Substep ⟨2⟩3 and the antiunitary statement stay as they are.

### R2. The range of the threshold

**Inputs.** Let $\mathcal C$ be a unitary fusion category with more than one simple and $\mathcal D=\sum_{a\in\operatorname{Irr}\mathcal C}d_a^2$. Let $L_{\mathcal C}$ be the number in PR58 (3). Use [L3.1](../../tube-paths.md#2-results) and A1.4. For $p\in\operatorname{Irr}Z(\mathcal C)$ put $n_p=\dim\operatorname{Hom}(Fp,1)$.

**Output.** $2\le L_{\mathcal C}\le\mathcal D$.

**⟨1⟩1.** $\sum_pd_pn_p=\mathcal D$.

**Proof.** L3.1 with unit seam and simple word $X$ gives $\sum_pn_p\dim\operatorname{Hom}(Fp,X)=\sum_a\dim\operatorname{Hom}(a,aX)$. Multiply by $d_X$ and sum over simple $X$. The left side becomes $\sum_pn_pd_p$. The right side becomes $\sum_ad_{\bar aa}=\sum_ad_a^2$.

**⟨1⟩2.** Some $p\ne1$ has $n_p>0$, and every such $p$ has $\theta_p=1$ and $n_{\bar p}=n_p$.

**Proof.** The unit contributes one to ⟨1⟩1 and $\mathcal D>1$. A1.4 at the empty word gives $f=f\theta_p^{-1}$ for nonzero $f:Fp\to1$. Bending gives the equality for the dual.

**⟨1⟩QED.** For $p$ as in ⟨1⟩2 the terms of $1$, $p$ and, if it differs from $p$, $\bar p$ in ⟨1⟩1 give $1+(1+\mathbf1_{p\not\simeq\bar p})d_p\le\mathcal D$. The minimum in (3) is no larger. The lower bound follows from $d_p\ge1$.

## Links and scope

All relative links and anchors in the study resolve in the live tree. No numerics were run. I edited no file other than this report.

Signed **Claude Opus 5.5**, 19 December 2026, for `order-gap.md` at SHA-256 `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff`.
