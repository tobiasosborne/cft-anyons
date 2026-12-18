# Independent review of A70

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charged-spectators.md](../charged-spectators.md) at SHA-256 `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d`.*

**Verdict.** A70.1, A70.2 and A70.3 are accepted on this revision as stated. A70.1 is a finite categorical identity for any unitary modular centre with the A1 conventions. A70.2 and A70.3 hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, on the further extraction of A70.2 ⟨1⟩1 and a fixed cut line. They inherit A44 (R) through A48 and A54.3, and the suppressed seam copy caveat of the A68 review. No numbered step needs repair. The crossing cancellation in A70.1 ⟨1⟩3 is compressed, and supplement S1 spells it out. The **Scope** paragraph lies outside the numbered argument and is consistent with it.

## Findings by step

- **A70.1 ⟨1⟩1.** $\langle fFv,g\rangle_w=\mathrm{Tr}_{Fw}(Fv^*f^*g)=\mathrm{Tr}_{F(pq)}(f^*gFv^*)$ gives $K(v)^*=K(v^*)$. Then $\sum_{w,v}K(v)^*K(v)f=f\sum Fv\,Fv^*=f$ and $K(v)K(v')^*=\delta_{v,v'}$ give unitarity. The square uses $\mathrm{Tr}_{aFq}\big((1_a\otimes f^*)Y(1_a\otimes f')\big)=\mathrm{Tr}_{Fq}\big(f^*\mathrm{ptr}^L_a(Y)f'\big)$ with $Y=t^*t\otimes1_W$, and $\mathrm{ptr}^L_a(t^*t)=t^\sharp t^{\sharp*}$ is literal from the definition of $t^\sharp$. The bound $\|T_q\|\le\sqrt{d_p}\|t\|$ follows from $\|R_a\|=\sqrt{d_p}$.
- **A70.1 ⟨1⟩2.** At ⟨2⟩1 the left partial trace of $(t^*\otimes1_W)gFv^*$ over $a$ is exactly $S_w g$ precomposed by $F h_v$ with $h_v=(1_{\bar p}\otimes v^*)(R_p\otimes1_q)$. So $T_{q,v}^*=K(h_v)S_w$, and the factor $\sqrt{d_w/d_q}$ is the normalisation of $\widetilde v=\sqrt{d_q/d_w}h_v$. At ⟨2⟩2 one has $h_v^*h_{v'}=\mathrm{ptr}^L_p(vv'^*)$, scalar on simple $q$ with trace $d_w\delta_{v,v'}$. Orthogonality gives independence, and Frobenius reciprocity matches the dimension. That $R_p$ is central with underlying $R_a$ is the A54.2 convention, and the forgetful functor preserves spherical dimensions. The third line of (1) then reads $\sum_{q,v}S_w^*K(\widetilde v)^*K(\widetilde v)S_w=S_w^*S_w$, and double conjugation of A54.2 gives $\pi_w(tt^*)$. I checked the weights $d_q/d_w$ against $(d_w/d_q)$ in the adjoint and they cancel exactly.
- **A70.1 ⟨1⟩3 (chart extensions and order of crossings).** With the A1 bend $L=\gamma\beta\alpha$ and $\beta g=ge_{\bar L}$, the half-braiding of $pq$ factors as stated, with $\bar L$ crossing $Fq$ before $a$. The two crossings of $a$ with $\bar L$ and $L$ are separated only by $f$ acting on the $Fq$ strand. Interchange makes them adjacent, multiplicativity combines them to $e^p_{\bar LL}$ and naturality at $R_L^*$ removes them. See S1. The trailing $L$ and the commutation of $K(v)$ with $\alpha,\beta,\gamma$ follow from A1 §3 step 2. Terms supported in $L$ commute with $t'$ by naturality of $e^p_L$, which is the intertwining used later.
- **A70.1 ⟨1⟩QED.** Naturality $K(1_p\otimes v)T_q=T_wK(v)$ is substitution. Accepted.
- **A70.2 ⟨1⟩1.** The images of the finite coupon balls are compact subsets of a fixed compact metric product of weak balls. Selecting a Hausdorff-convergent subsequence diagonally over the countable data makes upper and lower Kuratowski limits agree. This is exactly what "attainable along the whole new sequence" requires.
- **A70.2 ⟨1⟩2.** The finite list of entries all intertwine the same exterior terms, including seam terms after a cut move by ⟨1⟩3. So the A54.3 collar argument applies uniformly to the list. The diagonal in widths is legitimate because the averaged families are uniformly bounded, so convergence on a dense set of basis vectors with adjoints extends to all physical inputs. The coupon bound survives because conjugation is unitary and the kernel is a probability measure.
- **A70.2 ⟨1⟩3.** Products of maps implemented with adjoints converge by L60 §2. The finite words $t^\sharp t^{\sharp*}$ and $tt^*$ are bounded and compactly supported in $I$, so L83.3 (5) places the joint limits in $\mathcal A(I)$. A68.1 then identifies them as $\widehat{B^*B}$ and $\widehat{S_1^*S_1}$. The second line of (1) passes to the limit in the same way. Polarisation needs only a common chart, which ⟨1⟩3 of §1 supplies.
- **A70.2 ⟨1⟩4 (uniqueness).** For two simultaneous implementations of the same $B$, the difference of coupons on a common chart is again a simultaneous implementation with unit coordinate zero. Then $T_q^*T_q=0$ and the third line of (1) gives $S_w^*S_w=0$. Uniqueness of the conjugate also follows from the second line, since the $K(\widetilde v)$ are unitary coordinates.
- **A70.3 ⟨1⟩1.** On a common word the finite identity is $T_q^*\pi_{pq}(A_N)T_q=\pi_q\big(\mathrm{ptr}^L_a(t^*A_Nt)\big)$ for every $q$ with the same word. Joint representatives of $\widehat A$ exist by A68.2 ⟨1⟩3 and unitary decomposition. The limit then follows as in A70.2 ⟨1⟩3.
- **A70.3 ⟨1⟩2.** $T_{rq}(t)U_q(u)f=\big(t(1_a\otimes u)\otimes1_W\big)(1_{ab}\otimes f)$ is direct. Precomposing the coupon by $Fv\otimes1_X$ gives $K(v\otimes1_q)$ at every input. The conjugate coordinates of the channel family are fixed linear combinations of converging adjoints by the second line of (1), so the channel family is a simultaneous implementation.
- **A70.3 ⟨1⟩3 (exchange).** With $u'=(1_X\otimes u)(e^r_X\otimes1_Y)$ the composite coupon is $u'(1_b\otimes t\otimes1_Y)$. Naturality and $e^r_{aX}=(1_a\otimes e^r_X)(e^r_a\otimes1_X)$ rewrite it as $t(1_a\otimes u')(e^r_a\otimes1_{XY})$. This is the composite in the opposite order precomposed by $e^r_a=F(c_{r,p})$, and ⟨1⟩2 turns that into $K(c_{r,p}\otimes1_q)$. Domains check, with $K(c_{r,p}\otimes1_q):K_{prq}\to K_{rpq}$. The text writes $c_{r,p}=e^r_{Fp}$ where $F(c_{r,p})=e^r_{Fp}$ is meant. This is notation only.
- **A70.3 ⟨1⟩QED.** Representatives of a central projection on an exterior arc commute with the coupons at each size by exterior intertwining, and the lift is arc independent by A68.1.

## Supplement

**S1.** *Inputs.* A1 §3 step 1 bend $L_L=\gamma\beta\alpha$, a half-braided $p$ with $a=Fp$, central $q$, $f\in\mathrm{Hom}(Fq,LV)$. *Output.* $\beta\alpha\big((e^p_L\otimes1_V)(1_a\otimes f)\big)=1_a\otimes\beta\alpha(f)$, where the left side uses $e^{pq}_{\bar L}$ and the right side uses $e^q_{\bar L}$.

**⟨1⟩1.** The left side equals $(R_L^*\otimes1_{aV})(1_{\bar L}\otimes e^p_L\otimes1_V)(1_{\bar La}\otimes f)(e^p_{\bar L}\otimes1_{Fq})(1_a\otimes e^q_{\bar L})$.

**Proof.** Definitions of $\alpha$, $\beta$ and the stated factorisation of $e^{pq}_{\bar L}$.

**⟨1⟩2.** $(1_{\bar La}\otimes f)(e^p_{\bar L}\otimes1_{Fq})=(e^p_{\bar L}\otimes1_{LV})(1_{a\bar L}\otimes f)$.

**Proof.** Interchange law, since the two factors act on disjoint tensor factors.

**⟨1⟩3.** $(R_L^*\otimes1_a)(1_{\bar L}\otimes e^p_L)(e^p_{\bar L}\otimes1_L)=1_a\otimes R_L^*$.

**Proof.** Multiplicativity of the half-braiding gives $e^p_{\bar LL}$ on the left, and naturality of $e^p$ at $R_L^*$ with $e^p_1=1_a$ gives the right.

**⟨1⟩QED.** Substitute ⟨1⟩2 into ⟨1⟩1 and apply ⟨1⟩3. What remains is $1_a\otimes\big((R_L^*\otimes1_V)(1_{\bar L}\otimes f)e^q_{\bar L}\big)=1_a\otimes\beta\alpha(f)$. Applying $\gamma$, which is compatible with $1_a\otimes{}$, gives the claim in ⟨1⟩3 of the study.

## Scope of acceptance

- **Accepted.** A70.1 as finite identities, with exact chart extension, local conjugation and exterior intertwining. A70.2 existence, the limiting form of (1), uniqueness of the whole family from $B$, small time translates and fixed products, on the further extraction and the fixed cut line. A70.3 equations (2) and (3) and intertwining of central projections, with $B$ strictly left of $C$ for (3).
- **Conditional.** A70.2 and A70.3 inherit A44 (R) through A48 and the A54.3 collar estimate, and the A68 review caveat on suppressed seam copies. The family and its uniqueness are relative to the chosen extraction and cut line.
- **Not claimed and not accepted.** Surjectivity of $T_q$ on a nonunit input. Exchange formulas across the cut or after a full winding. Any braiding statement for the continuum sectors.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then the study at the stated SHA with A1 §3, A47.1, A48 §§2–3, A54.2, A68, A69 and the signed reviews of A68 and A69. I recomputed every finite identity in (1), (2) and (3), including normalisations and the direction of each half-braiding. I ran no numerics. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
