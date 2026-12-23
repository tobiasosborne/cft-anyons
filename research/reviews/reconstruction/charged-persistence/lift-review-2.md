# Referee report on AT1–AT4, the doubled transfer on one ordinary height chain

*23 December 2026. Referee: Claude Opus 5.6. Author of the text under review: GPT-6.3 Astra.*

**Text reviewed.** `astra-pr151-trap-lift.md`, SHA-256 `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e`, hash checked before reading. Repository read at `8065c8e`. The seven input files below do not differ between `fbf3deb` and that commit.

## Verdict

| Claim | Verdict | Exact scope |
|---|---|---|
| **AT1** | **Accepted as written** | Every unitary fusion category. All words $X,D$ for the unitary and item 1. $X=D=u^s$, $s\ge1$, for item 2. |
| **AT2** | **Accepted as written.** R1 removes a citation that is not needed. | Every $F\ge0$ with $S(F)=F$ on a symmetrically self-dual $u$, all $n\ge1$. |
| **AT3** | **Accepted**, read with $1\le k<n$ | One segment of whole cells with at least one exterior cell. $c=(r_0^2k_*\mathcal D d_*^2)^{-1}$ is uniform in $k$, $n$, the position and the multiplicities. |
| **AT4** | **Accepted**, read with $1\le k<n$ | Every simple central $p$ and every coupon $t$. Formula (8) concerns inputs in the unit pair only, and there it extends linearly to entangled vectors. |

No step was found false and no repair is needed for the outputs. R2 and R3 below are additions by the referee. They are **not** part of the accepted text and need a check by a different model before use.

**What this does not give.** No rule $F$, no heat bound, no simple vacuum and no test of the PR151 conjecture. It is a finite kinematic identity for a supplied $F$.

## Inputs checked

All are marked reviewed in the claim register.

| Input | Used for | SHA-256 of the file read |
|---|---|---|
| [A1](../../../annulus-lattice.md) §1 (T), (P), §2 items 1–4 | bends, partial traces, $L_u$, full turn | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [L3](../../../tube-paths.md) §2 items 1–3, §3 both fusion-trace forms and the averaging lemma | (1), the seam move, R2 | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` |
| [A54.2](../../../arc-fields.md) §2 | $B_p(t)$, $t^\sharp$, change of chart | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` |
| [A70.1](../../../charged-spectators.md) §1 | placement of coupons, R3 | `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d` |
| [PR151 VR0(iv)](../../../reconstruction/vacuum-return/closed.md) §1 | the two layers of $T_{p,n}$ | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| [A24](../../../turned-strip.md) §1 | the turn on the left word | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [PR155](../../../reconstruction/finite-return-rank/README.md) §1 | the turn on the right word | `7e8b9c33c8487ac62eef9cc4144f5af983976530c4821afd5bfd61fc3f949097` |

I checked the use of these results. I did not referee their proofs again.

## Step checks

### AT1

- **(1).** L3 has $\Psi(k\otimes\psi)_a=\sqrt{d_a/\mathcal D}\,(1_a\otimes k)e_a(\psi\otimes1_a)$ and norm $\operatorname{Tr}_D(\psi^*\psi')/d_p$ on $\operatorname{Hom}(D,a_p)$. With $\psi=\sqrt{d_p}\,l^*$ this norm is $\operatorname{Tr}(l^*l)$, and $\bar l\mapsto\psi$ is linear. So (1) is unitary with the stated factor.
- **⟨1⟩1.** Correct. The bend is isometric by the first identity of (P). Item 1 follows from $(s^\vee\otimes1)R_D=(1\otimes s)R_D$, which gives $(s^\vee\otimes1)l^\flat=(s^*l)^\flat$. In the padding, $1_{D'}\otimes s\otimes1_{D''}$ has transpose $1\otimes s^\vee\otimes1$ in the nested order, as the text needs.
- **⟨1⟩2.** Correct. In bent coordinates it is L3 item 3 with seam $D$, and $\sqrt{d_a/d_b}$ is the ratio of the two path normalisations.
- **⟨1⟩3 ⟨2⟩1–⟨2⟩2.** Correct. From $e_{ua}=(1_u\otimes e_a)(e_u\otimes1_a)$ and naturality at $\alpha^*$ one gets the stated exchange. The weights combine to $\sqrt{d_bd_p/\mathcal D}\;d_a/d_b$. The mirror lemma applies with $W=1$, $W'=u\bar D'a_p$ and $K:u\to W'u$.
- **⟨1⟩3 ⟨2⟩3.** Correct. $(R^*\otimes1)e_{uu}=1\otimes R^*$ gives the exchange. The adjoint of the displayed $L^*$ is $(R^*\otimes1)(1_u\otimes l\otimes1_u)(1_u\otimes e_u^*)(R\otimes1)=L_ul$. The remaining cups are $R_{D'u}$.
- **⟨1⟩4.** Correct. The order $(1,u)$, then $(u,1)$ is consistent with $u\,a\,u$, and the intermediate normalisations cancel.
- **Full turn.** On the pair $p$ the $2n$-fold move is $\theta_p^{-1}\overline{\theta_p^{-1}}=1$, as the strictly periodic shift of $V^{\otimes2n}$ requires. This is a separate check that the second crossing is conjugated. An unconjugated copy would give $\theta_p^{-2}$. Charts that differ by a full turn therefore give the same operators.

### AT2

- **⟨1⟩1.** Correct. $\operatorname{tr}_a$ of $(\alpha^\natural)^*\beta^\natural$ is $(d_a/d_b)\operatorname{tr}(\alpha\beta^*)=d_a\langle\beta,\alpha\rangle$. So $\natural$ is antiunitary and $\natural^2=1$. The cup of $V$ is then symmetric and satisfies the zigzags.
- **⟨1⟩2 ⟨2⟩1.** Correct. $\sum\bar c_ic_jW_{ij}1_c=(\sum c_jP_j)^*(F^\vee\otimes1\otimes F)(\sum c_jP_j)\ge0$.
- **⟨1⟩2 ⟨2⟩2.** Rederived by naming all legs. By antiunitarity of $\natural$ the ordinary turn satisfies $S_V(G)(\gamma,\beta^\natural;\delta^\natural,\alpha)=G(\delta,\gamma;\alpha,\beta)$, with outputs before the semicolon. So self-turning is the equality of $G$ at these two sets of labels. Write $W_{\rm rot}$ for $W$ at the first set. The normalisations of $\delta^\natural$ and $\beta^\natural$ and the traces over $b$ and $c$ give
  $$W_{\rm rot}=\frac{d_c}{d_b}\sqrt{\frac{d_ad_b}{d_dd_c}}\;W=\sqrt{\frac{d_ad_c}{d_bd_d}}\;W .$$
  On the right word the legs undergo the turn $S$ of PR155 §1. On the left word, whose order is reversed, they undergo its inverse, which is $S_X$ of A24 §1. Both fix the coupon, since $F^\vee=S^2(F)=F$.
- **⟨1⟩2 ⟨2⟩3.** Correct. $(d_bd_d/d_ad_c)^{1/4}(d_ad_c/d_bd_d)^{1/2}=(d_ad_c/d_bd_d)^{1/4}$, and the four support conditions are permuted.
- **⟨1⟩3.** Correct, including the wrapped pair by one move of AT1 item 2.
- **⟨1⟩4.** Correct. Each height is an outer end twice, giving $d^{1/4}$, or a middle once, giving $d^{-1/4}$. The other matching gives the inverse. A mismatch inside a pair of one matching is an outer height for the other, so $S_n$ vanishes off the closed paths.
- **⟨1⟩5.** Correct. $C^*C=A'$, and $C$ factors over the inside pairs because the diagonal does. So $U_n$ is a product of one fixed two-edge unitary that preserves outer heights and does not depend on $n$. The citation of VR0(ii) is not needed. See R1.

**Physical lift or equal traces.** The result is stronger than equality of dimensions or traces. $I_n=U_nJ_n$ is an explicit unitary onto the closed paths. It intertwines the transfers and the cell shifts. By AT1 item 1 and AT3 ⟨1⟩1 it carries a neutral word of both copies on whole cells to an ordinary operator on the same letters. The noncomposable part of $V^{\otimes2n}$ is in the kernel of $S_n$ and has no counterpart in $\mathcal T_n$.

### AT3

- **⟨1⟩1.** Correct for $k<n$. The untouched exterior edges fix both end heights, so the compression to closed paths is exactly the pinching to $\bigoplus_{a,b'}B(\operatorname{Hom}(b',Y'aX))=\bigoplus_a\operatorname{End}(Y'aX)$. The normalisation $1/\sqrt{d_a}$ is the same on both sides because the base height is fixed. For the converse, $x\,I_n=I_n\pi(b)$ holds and not only the compressed identity.
- **⟨1⟩2.** Rederived. On $M(H_y\otimes K_x)\otimes\operatorname{End}(yax)$ the trace-preserving expectation is $(\operatorname{id}\otimes\operatorname{tr}_{yax})/(d_yd_ad_x)$. The weight $d_a^2/\mathcal D$ gives the coefficient $d_a/(\mathcal D d_yd_x)$ of (7). Then $(E1)_{yx}=\sum_ad_a^2/\mathcal D=1$. $\mathcal W$ embeds faithfully at every $a$, and $E$ is the identity on $\mathcal W$.
- **⟨1⟩3.** Rederived. The left side of (6) is $\sum_a\frac{d_a}{\mathcal D}\operatorname{tr}_{Y'aX}(b_a(L\otimes1_a\otimes K))$. For $w=\bigoplus_{yx}M_{yx}\otimes1$ in $\mathcal W$ the same expression is $\sum_{yx}d_yd_x\operatorname{Tr}(M_{yx}(L_y\otimes K_x))$. Inserting (7) gives equality term by term.
- **⟨1⟩4.** Rederived. The three losses are $r_0^2$ from the pairs $(y,x)$, $k_z\le k_*$ on each block $z$ of $yax$, and $\mathcal D d_yd_x/d_a\le\mathcal D d_*^2$ from (7). The middle one uses $b_z\le k_z(\operatorname{id}\otimes\operatorname{Tr}_{k_z})(b_z)\otimes1$ and $\operatorname{tr}_{yax}\ge\operatorname{Tr}_{k_z}$ on positive elements, by $d_z\ge1$. The ordinary multiplicities $H_y,K_x$ do not enter, so $c$ is uniform.
- **⟨1⟩5.** Correct. $s^\vee\mapsto\overline{s^*}$ is linear, multiplicative and preserves adjoints. The full product carries a representation of the finite-dimensional algebra $\mathcal W$, so the norm bound holds on all pairs $(p,q)$ and not only on the diagonal ones.

**Entangled vectors in a sum of punctures.** $E b\ge c\,b$ is an inequality in $\mathcal B$, and $\pi$ is a star representation on all of $\mathcal L_n$. So for every $\xi=\sum_p\xi_p\in\mathcal L_n$, entangled within or between punctures, and every $b\ge0$,
$$
 \langle\xi,\pi(b)\xi\rangle\le c^{-1}\langle\xi,\pi(E b)\xi\rangle=c^{-1}\sum_p\langle\xi_p,\pi(E b)\xi_p\rangle .
$$
This use is valid although $\pi(b)$ itself mixes punctures.

### AT4

- **⟨1⟩1.** Correct. (T) for $t^*:D\to a_pD$ with the nested cup gives the equation. $\|R_{a_p}\|=\sqrt{d_p}$ also for a reducible $a_p$.
- **⟨1⟩2.** Rederived. $(1_{\bar D'}\otimes s)l^\flat=(B_p(t)l)^\flat$ follows from $R_{DD'}=(1\otimes R_D\otimes1)R_{D'}$. The input has the factor $\sqrt{d_a/\mathcal D}$ and (2) at $p$ has $\sqrt{d_ad_p/\mathcal D}$. So the factor $d_p^{-1/2}$ in (8) is exact and does not depend on $a$. R2 confirms it independently through the square of the mark.
- **⟨1⟩3.** Correct. $\|b_a\|\le\|t\|\cdot\sqrt{d_p}\|t\|$. Since the shifts by cells commute with $U_n$, a mark at cell $j$ carries the endpoint $L_p^{-2j}B_p(t)L_1^{2j}$ in both copies. The phase of a full turn cancels between the copies.

## Scope to keep in any use

1. (6) concerns **one** segment at **one** time. For a product of marks separated in space or time the intermediate vectors lie in charged pairs, and one may not replace each factor by its $E$.
2. The compression $x\mapsto b$ is not claimed to be multiplicative. Two adjacent segments share a height, and compressing them separately drops the terms that change it.
3. $\pi(E b)$ is a neutral word on the **product** of the two chains. In general it is not a product of one word for each copy. Turning it into a statement about a single copy needs a further argument. For the marks of AT4 the neutral part of the square is a product, by R2.
4. (8) and the orthogonality after it hold for inputs in the unit pair. On a sum of punctures the mark can return to the same pair or to the unit pair. See R3.
5. Segments start at a cell and consist of whole cells, because $U_n$ is a product over cells.

## Editorial points

- State the domains, $n\ge1$ in AT1–AT2 and $1\le k<n$ in AT3–AT4. The text has only the word *proper*.
- List PR151 VR0(iv), PR155 §1 and A24 §1 among the imported results.
- *DS7(ii)* and *J1 in the separate coexistence proposal* have no register entry with those meanings, and J1 already names other statements in PR17, PR117 and PR160. Neither is used as an input. Remove or replace both labels when the text is integrated.
- $D$ is the left word in §1 and a diagonal matrix in AT2 ⟨1⟩4–5. $Y'$ belongs to the segment, while $D',X'$ belong to the exterior. Rename one of each.

## R1. The norm and trace in AT2 without VR0(ii). Optional

**Inputs.** AT2 ⟨1⟩1–⟨1⟩4 and (4), with $T_{p,n}\ge0$ on the finite-dimensional $K_{p,n}$, $\lambda_n=\max_p\|T_{p,n}\|$ and $Z_p(n,t)=\operatorname{Tr}T_{p,n}^t$, $0^t=0$.

**Output.** For $n\ge1$ and $t>0$, $\|S_n\|=\lambda_n^2$ and $\operatorname{Tr}S_n^t=\sum_pZ_p(n,t)^2$, also if $T_n=0$.

**⟨1⟩1.** $S_n$ is unitarily equivalent to $\mathcal T_n\oplus0$.

**Proof.** (4), and $S_n=0$ off the closed paths.

**⟨1⟩2.** $\|\mathcal T_n\|=\lambda_n^2$ and $\operatorname{Tr}\mathcal T_n^t=\sum_pZ_p(n,t)^2$.

**Proof.** $T_{p,n}$ and $\overline{T_{p,n}}$ are positive with the same eigenvalues $\mu_i$. Their tensor product has the eigenvalues $\mu_i\mu_j$.

**⟨1⟩3. QED.** Combine ⟨1⟩1 and ⟨1⟩2. The zero summand contributes nothing.

## R2. The neutral part of the square of a lifted coupon. Referee's addition, proposed

**Inputs.** AT3 and AT4 with $1\le k<n$, $p$ simple in the centre, $a_p$ its underlying object, $t:a_pX\to X$, the maps $s$ and $b=(b_a)_a$ of AT4 ⟨1⟩1–2 and $x_t$. The averaging lemma of L3 §3, in the form $\sum_a\frac{d_a}{\mathcal D}\operatorname{ptr}^R_a\big(e_{a,p}^*(1_a\otimes x)e_{a,p}\big)=\frac{\operatorname{tr}x}{d_p}1_{a_p}$ for $x\in\operatorname{End}(a_p)$. (P) and (T) of A1 §1. A54.2 §2 for $t^\sharp$. Put $\nu=\operatorname{ptr}^L_{a_p}(t^*t)=t^\sharp t^{\sharp*}\in\operatorname{End}(X)$, and let $\pi_q(\nu)$ be its A2 action on this segment in puncture $q$.

**Output.** $E(b^*b)=d_p^{-1}\,\nu^\vee\otimes\nu$. For every $\xi=\sum_q\xi_q\in\mathcal L_n$
$$
 \|x_tI_n\xi\|^2\le\frac1{c\,d_p}\sum_q\big\langle\xi_q,\big(\pi_q(\nu)\otimes\overline{\pi_q(\nu)}\big)\xi_q\big\rangle ,
$$
and for $\xi$ in the unit pair $\|x_tI_n\xi\|^2=d_p^{-1}\langle\xi,(\pi_1(\nu)\otimes\overline{\pi_1(\nu)})\xi\rangle$.

**⟨1⟩1.** For $b\in\mathcal B$, $L\in\operatorname{End}(Y')$ and $K\in\operatorname{End}(X)$ put $\Phi(b;L,K)=\sum_a\frac{d_a}{\mathcal D}\operatorname{tr}_{Y'aX}(b_a(L\otimes1_a\otimes K))$. Then $\Phi(b;L,K)=\Phi(E b;L,K)$, and $\Phi(w;\cdot,\cdot)$ determines $w$ for $w\in\mathcal W$. This step concerns arbitrary $b$, not only the tuple of AT4.

**Proof.** The equality is the computation in AT3 ⟨1⟩3, which holds for all $L,K$. On $\mathcal W$, $\sum_ad_a^2/\mathcal D=1$ gives $\Phi(w;L,K)=(\operatorname{tr}_{Y'}\otimes\operatorname{tr}_X)(w(L\otimes K))$. This pairing is nondegenerate because the trace is faithful.

**⟨1⟩2.** $\Phi(b^*b;L,K)=d_p^{-1}\operatorname{tr}_{Y'}(s^*sL)\operatorname{tr}_X(\nu K)$.

> **⟨2⟩1.** With $x=\operatorname{ptr}^R_X(t^*t(1_{a_p}\otimes K))\in\operatorname{End}(a_p)$,
> $$
>  \operatorname{tr}_{Y'aX}(b_a^*b_a(L\otimes1_a\otimes K))=
>  \operatorname{tr}_{Y'a_pa}\big((1_{Y'}\otimes e_{a,p}^*(1_a\otimes x)e_{a,p})(sLs^*\otimes1_a)\big).
> $$
>
> **Proof.** Insert $b_a$ and use cyclicity to move $s\otimes1$ and $L$. $K$ commutes with $e_{a,p}\otimes1_X$. Take the right partial trace over $X$ by (P).
>
> **⟨2⟩2.** $\sum_a\frac{d_a}{\mathcal D}$ of this is $d_p^{-1}\operatorname{tr}(x)\operatorname{tr}_{Y'a_p}(sLs^*)$.
>
> **Proof.** Take the right partial trace over $a$ and apply the averaging lemma.
>
> **⟨2⟩3. QED.** $\operatorname{tr}(x)=\operatorname{tr}_{a_pX}(t^*t(1\otimes K))=\operatorname{tr}_X(\nu K)$ by the left partial trace in (P). $\operatorname{tr}(sLs^*)=\operatorname{tr}_{Y'}(s^*sL)$ by cyclicity.

**⟨1⟩3.** $s^*s=\nu^\vee$.

**Proof.** $s=((t^*)^\vee\otimes1)(1_{Y'}\otimes R_{a_p})$ and $((t^*)^\vee)^*=t^\vee$ by unitarity of the dual functor. So $s^*s=(1\otimes R_{a_p}^*)(t^\vee(t^*)^\vee\otimes1)(1\otimes R_{a_p})$ with $t^\vee(t^*)^\vee=(t^*t)^\vee$. This is the right partial trace over $\bar a_p$ of $(t^*t)^\vee$, which is the transpose of $\operatorname{ptr}^L_{a_p}(t^*t)$.

**⟨1⟩4.** $E(b^*b)=d_p^{-1}\nu^\vee\otimes\nu$, and $\pi(E(b^*b))=d_p^{-1}\bigoplus_q\pi_q(\nu)\otimes\overline{\pi_q(\nu)}$.

**Proof.** ⟨1⟩1–⟨1⟩3 give the first claim. For the second use AT3 ⟨1⟩5 and $\nu=\nu^*$.

**⟨1⟩5.** $\|x_tI_n\xi\|^2=\langle\xi,\pi(b^*b)\xi\rangle$ for all $\xi\in\mathcal L_n$.

**Proof.** $x_t$ is the implementation of $b$ in AT3 ⟨1⟩1, so $x_tI_n=I_n\pi(b)$. $I_n$ is isometric and $\pi$ is a star representation.

**⟨1⟩6. QED.** The inequality is ⟨1⟩5, $b^*b\le c^{-1}E(b^*b)$ from (6), and ⟨1⟩4. The equality on the unit pair is ⟨1⟩5, the first equality of (6) and ⟨1⟩4.

*Check against (8).* By A54.2 (3), $B_p(t)^*B_p(t)=\pi_1(\nu)$. So the square of (8) is $d_p^{-1}\pi_1(\nu)\otimes\overline{\pi_1(\nu)}$. R2 obtains the same factor from $E$ without using (8).

## R3. The mark on every pair of punctures. Referee's addition, proposed

**Inputs.** AT1 and AT4 with $1\le k<n$. Simple central $p,q$, vectors $k,l\in K_{q,n}$ in the chart that starts on the segment. As in A70 §1, $T_q(t)k=(t\otimes1_{X'})(1_{a_p}\otimes k)$, isometries $v:r\to pq$ in the centre with $\sum_{r,v}vv^*=1_{pq}$, and $T_{q,v}k=T_q(t)k\,v$, writing $v$ also for its underlying morphism.

**Output.**
$$
 x_tI_n(k\otimes\bar l)=\sum_{r,\;v:r\to pq}\sqrt{\frac{d_q}{d_r}}\;I_n\big(T_{q,v}k\otimes\overline{T_{q,v}l}\big).
$$
For $q=1$ this is (8). By linearity it determines $x_tI_n$ on all of $\mathcal L_n$, including entangled vectors.

**⟨1⟩1.** $\big(\pi(b)J_n(k\otimes\bar l)\big)_a=\sqrt{\frac{d_ad_q}{\mathcal D}}\,(1\otimes T_q(t)k)(1\otimes e_{a,pq})\big((T_q(t)l)^\flat\otimes1_a\big)$, with $e_{a,pq}=(e_{a,p}\otimes1_{a_q})(1_{a_p}\otimes e_{a,q})$ and $(T_q(t)l)^\flat=(1\otimes(T_q(t)l)^*)R_{DD'}$.

**Proof.** Apply $b_a$ to (2). $s$ acts on $Y'$ and commutes with $e_{a,q}$ and $k$ by interchange. $(1_{\bar D'}\otimes s\otimes1_{a_q})l^\flat=(T_q(t)l)^\flat$ by the computation of AT4 ⟨1⟩2 with $l:a_q\to DD'$. The two crossings compose to the crossing of $pq$ in the order of A70.1 ⟨1⟩3.

**⟨1⟩2.** Inserting $\sum_{r,v}vv^*=1_{pq}$ gives
$$
 \sum_{r,v}\sqrt{\frac{d_ad_q}{\mathcal D}}\,(1\otimes T_{q,v}k)(1\otimes e_{a,r})\big((T_{q,v}l)^\flat\otimes1_a\big).
$$

**Proof.** $(1_a\otimes v^*)e_{a,pq}=e_{a,r}(v^*\otimes1_a)$ because $v^*$ is a morphism of the centre. Then $(1\otimes v^*)(T_q(t)l)^\flat=(T_q(t)l\,v)^\flat$ by the definition of $\flat$.

**⟨1⟩3. QED.** By (2) at $r$ each term is $\sqrt{d_q/d_r}\,J_n(T_{q,v}k\otimes\overline{T_{q,v}l})_a$. Apply $U_n$ and $x_tI_n=I_n\pi(b)$ from AT3 ⟨1⟩1. For $q=1$ only $r=p$ occurs.

## Conduct

Analytic check only. No numerics, no example or subclass, no other scratch file, no project edit, no git change and no sub-agent.

**Signed: Claude Opus 5.6, 23 December 2026.** AT1–AT4 accepted at SHA-256 `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` in the scopes of the verdict table. R1 is optional. R2 and R3 are proposed and unreviewed.
