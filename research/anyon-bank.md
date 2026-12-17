# Rectangular anyon banks

*Study, 14 December 2026. The argument for **W10** was supplied by the coordinator's GPT-6.3 Astra prover. Opus 5.5 refereed it, rederived every step and wrote this note. The one-slot projections of item 4 and the detail-mixing remark of §3 were added in that review and re-derived in the [audit by Sonnet 5.5](reviews/anyon-bank.md#audit-by-sonnet-55). The locality item W10 (6) uses Theorem W9 and Corollary W9.2 of [rectangular.md](rectangular.md).*

**Question.** Given a unitary fusion category, a site $Y=1\oplus B$ and an arbitrary isometry $S\colon\mathbb C^N\to\mathbb C^M$ that sends $N$ coarse cells to $M$ fine cells, is there a uniform many-body map $Y^{\otimes N}\to Y^{\otimes M}$, and does a completed bank give an exact unitary anyon wavelet transform with local unital refinement of observables? Is a braiding needed?

**Answer in brief.** The ordered map $V_S$ exists for every $N\le M$ and every $S$, is a morphism of $\mathcal C$, and is a dagger functor by Cauchy–Binet. It needs no crossing data. A completed unitary bank with interleaved coarse and detail slots gives an exact unitary analysis into coarse and detail sectors and fusion channels. The unital refinement of observables needs the charged details to cross coarse strands, and a unitary half-braiding with central vacancy suffices for this. For a local bank the image of a coarse arc $[l,j]$ lies in $[a_l-9r,a_j+9r]$.

## 1. Setting

$\mathcal C$ is a unitary fusion category, written strictly. $Y\in\mathcal C$ with isometries $i\colon 1\to Y$ and $j\colon B\to Y$, $ii^*+jj^*=1_Y$. Here $B$ is arbitrary. It may have several labels, multiplicities and unit summands, which are occupied neutral species and not vacancies. $B$ is never decomposed into simples. Cells are numbered $1,\dots,n$ and $Y^n=Y^{\otimes n}$ in increasing order.

For $J=\{j_1<\dots<j_p\}\subset[n]$ let $\iota_J\colon B^{p}\to Y^n$ place $j$ at the cells of $J$ and $i$ elsewhere. Then $\iota_J^*\iota_{J'}=\delta_{JJ'}1$, because $j^*i=0$, and $\sum_J\iota_J\iota_J^*=(ii^*+jj^*)^{\otimes n}=1$. For simple $z$, with $\langle f,g\rangle 1_z=f^*g$ on $\mathrm{Hom}(z,Y^n)$ the map
$$\Phi_n\colon\bigoplus_{p}\Lambda^p\mathbb C^n\otimes\mathrm{Hom}(z,B^p)\to\mathrm{Hom}(z,Y^n),\qquad e_{j_1}\wedge\dots\wedge e_{j_p}\otimes g\mapsto\iota_Jg,$$
is unitary. Labels are kept in rank order. The wedge records ordered positions only.

For a complex $M\times N$ matrix $S$ put
$$V_S=\sum_{p\ge0}\ \sum_{\substack{J\subset[N],\,J'\subset[M]\\|J|=|J'|=p}}\det(S_{J'J})\ \iota_{J'}\iota_J^*\colon Y^N\to Y^M .$$

## 2. Results

**Theorem W10.** Let $\mathcal C$, $Y$, $i$, $j$ be as above. Take $N,M\ge1$ in items 1–2 and $1\le N\le M$ in items 3–6.

1. *Ordered map.* $V_S$ is a morphism of $\mathcal C$ and $\Phi_M^{-1}V_S\Phi_N=\bigoplus_p\Lambda^pS\otimes1$ in every sector $z$. It is the unique morphism with this property. It is unchanged under $j\mapsto ju$ for unitary $u\in\mathrm{End}(B)$, so it depends only on $(Y,i)$ and $S$, and $i\mapsto\lambda i$ with $|\lambda|=1$ multiplies it by $\lambda^{M-N}$. No crossing data is used.
2. *Functor.* $V_{S'S}=V_{S'}V_S$, $V_{S^*}=V_S^*$, $V_{1_n}=1_{Y^n}$ and $V_{S_1\oplus S_2}=V_{S_1}\otimes V_{S_2}$ for block-diagonal $S_1\oplus S_2$ with blocks in order. Hence $V_S$ is an isometry when $S$ is, unitary when $S$ is, a contraction when $\|S\|\le1$, and it preserves particle number $p$. For $M<N$ there is no isometry $S$. For a coisometry $S$, the analysis map $V_S=V_{S^*}^*$ is coisometric. It fails to be injective as a morphism exactly when $M<N$ and $B\ne0$.
3. *Bank.* Let $U$ be unitary on $\mathbb C^M$, $b_1<\dots<b_N$ the coarse slots, $d_1<\dots<d_K$ the detail slots, $K=M-N$, $i_b e_k=e_{b_k}$, $i_de_k=e_{d_k}$, and $S=Ui_b$. The $K$ detail columns $Ui_d$ are part of the data. Let $w\in\{c,d\}^M$ be the slot word. Assume a unitary half-braiding $e_W\colon Y\otimes W\to W\otimes Y$ with $e_W(i\otimes1_W)=1_W\otimes i$. Define $\beta_w\colon Y^M\to Y^N\otimes Y^K$ by $\beta_\emptyset=1$,
$$\beta_{ud}=\beta_u\otimes1_Y,\qquad \beta_{uc}=\big(1_{Y^{N_u}}\otimes e^{(K_u)}_Y\big)(\beta_u\otimes1_Y),$$
where $N_u,K_u$ count the letters of $u$ and $e^{(k)}$ is the half-braiding of $(Y,e)^{\otimes k}$. Put $\mathcal W=\beta_wV_U^*\colon Y^M\to Y^N\otimes Y^K$. Then $\mathcal W$ is a unitary morphism, and composing with the unitary fusion decomposition
$$\mathrm{Hom}(z,Y^N\otimes Y^K)\cong\bigoplus_{x,y\in\mathrm{Irr}}\mathrm{Hom}(x,Y^N)\otimes\mathrm{Hom}(y,Y^K)\otimes\mathrm{Hom}(z,x\otimes y)$$
gives an exact unitary analysis of $\mathrm{Hom}(z,Y^M)$ into coarse sector $x$, detail sector $y$ and fusion channel. Synthesis is $\mathcal W^*$, and Parseval holds.
4. *Vacuum slice and detail projections.* $\mathcal W V_S=1_{Y^N}\otimes i^{\otimes K}$. So the low pass is synthesis on the empty-detail slice, and $V_SV_S^*=\mathcal W^*(1\otimes(ii^*)^{\otimes K})\mathcal W$. For each $k$, $\mathcal W^*(1\otimes q_k)\mathcal W=V_U\,(ii^*)_{d_k}V_U^*$, where $q_k$ is $ii^*$ on the $k$th detail strand and $(ii^*)_{d_k}$ is $ii^*$ at slot $d_k$.
5. *Observables.* $\alpha(T)=V_U\,\beta_w^*(T\otimes1_{Y^K})\beta_w\,V_U^*$ is a unital injective $*$-homomorphism $\mathrm{End}(Y^N)\to\mathrm{End}(Y^M)$ with $\alpha(T)V_S=V_ST$. Write $w=uvx$ and $T=1\otimes T_v\otimes1$ with $T_v\in\mathrm{End}(Y^{N_v})$. Then
$$\beta_w^*(T\otimes1)\beta_w=1_{Y^{|u|}}\otimes\beta_v^*(T_v\otimes1_{Y^{K_v}})\beta_v\otimes1_{Y^{|x|}} .$$
This holds for every split, including $u$, $v$, $x$ that begin or end with detail slots. Images of coarse operators on disjoint arcs commute exactly. Every $\alpha(T)$ commutes with every $V_U(ii^*)_{d_k}V_U^*$ and with $V_SV_S^*$.
6. *Locality.* Let each column $Se_k$ be supported in $[a_k-r,a_k+r]$ for increasing anchors $a_1<\dots<a_N$, with $r\ge1$. Take the slots $b_k$ and the completion $U$ of [Theorem W9 and Corollary W9.2](rectangular.md#2-results). So $|b_k-a_k|\le r$, and $U=L_2L_1$ is a product of two layers of unitary blocks on disjoint intervals of width at most $4r$, with detail columns $w_p$ at the pivots. Then for $T$ on the coarse arc $[l,j]$,
$$\alpha(T)\in\mathrm{End}\big(Y^{[a_l-9r,\,a_j+9r]\cap[1,M]}\big)\otimes1 .$$
Since $V_U$ is the block lift of Proposition W9.3 for $Y$ ([K11](generator.md)), that proposition sharpens $9r$ to $7r-1$.

### Proofs

**(1)** $V_S$ is a finite sum of scalar multiples of composites of tensor products of $i,j,i^*,j^*$, hence a morphism. By the unitary $\Phi$, $\iota_{J'}^*V_S\iota_J=\det S_{J'J}$, and $\langle e_{J'},\Lambda^pS\,e_J\rangle=\det S_{J'J}$ for ordered wedges. A morphism $Y^N\to Y^M$ is determined by its action on $\mathrm{Hom}(z,Y^N)$ for all simple $z$, by semisimplicity, which gives uniqueness. Under $j\mapsto ju$ each $\iota_J$ becomes $\iota_Ju^{\otimes p}$ and $u^{\otimes p}(u^{\otimes p})^*=1$. Under $i\mapsto\lambda i$ the term with $p$ particles gains $\lambda^{M-p}\bar\lambda^{N-p}=\lambda^{M-N}$.

**(2)** $\iota_{J'}^*\iota_{K'}=\delta$ and Cauchy–Binet $\sum_{|J'|=p}\det S'_{J''J'}\det S_{J'J}=\det(S'S)_{J''J}$ give $V_{S'}V_S=V_{S'S}$. Also $\det(S^*)_{JJ'}=\overline{\det S_{J'J}}$ gives $V_{S^*}=V_S^*$, and $V_1=\sum_J\iota_J\iota_J^*=1$. For $S_1\oplus S_2$ a minor vanishes unless $J$ and $J'$ split with equal sizes over the two blocks, and then it is the product of the two minors by Laplace. Since the blocks are in order, $\iota_{J_1\cup J_2}=\iota_{J_1}\otimes\iota_{J_2}$ with no reordering of labels. Isometry follows from $V_S^*V_S=V_{S^*S}$. The contraction bound is $\|\Lambda^pS\|\le\|S\|^p$.

**W10(2) — coisometries.** Corrected 17 December 2026 after the formalisation review. The criterion concerns the morphism on the whole object. A particular simple sector need not see its kernel.

**Inputs.** Let $S:\mathbb C^N\to\mathbb C^M$ satisfy $SS^*=1_M$ for $N,M\ge1$. Use the site and the minor formula of §1.

**Output.** $V_SV_S^*=1_{Y^M}$, and $V_S$ is non-monic if and only if $M<N$ and $B\ne0$.

**⟨1⟩1.** $M\le N$ and $V_SV_S^*=1_{Y^M}$.

**Proof.** The adjoint $S^*$ is an isometry, giving the dimension bound. The composition, adjoint and identity formulas of (2) give $V_SV_S^*=V_{SS^*}=V_{1_M}$.

**⟨1⟩2.** If $M=N$ or $B=0$, then $V_S$ is unitary.

**Proof.** In equal dimensions $S^*$ is onto, so $S^*S=1_N$ and (2) gives the other unitary identity. For $B=0$ the only surviving summand on either side is the tensor unit at particle number zero. Its empty minor is one.

**⟨1⟩3.** If $M<N$ and $B\ne0$, then $V_S\iota_{[N]}=0$ with $\iota_{[N]}\ne0$.

**Proof.** In §1 there is no $N$-element subset of $[M]$. The input $B^{\otimes N}$ has positive categorical dimension $d_B^N$ by positivity and multiplicativity in a unitary fusion category, so its isometric inclusion is nonzero.

**⟨1⟩QED.** Step ⟨1⟩3 gives two distinct maps, the inclusion and zero, with the same composite. Step ⟨1⟩2 gives injectivity in all other cases allowed by ⟨1⟩1.

**(3)** *Slide lemma.* For words $u,v$,
$$\beta_{uv}=\big(1_{Y^{N_u}}\otimes e^{(K_u)}_{Y^{N_v}}\otimes1_{Y^{K_v}}\big)(\beta_u\otimes\beta_v).$$
Induct on $|v|$. For $v=\emptyset$ use $e^{(k)}_1=1$. For $v=v'd$ both sides gain $\otimes1_Y$. For $v=v'c$ put $k=K_u$ and $k'=K_{v'}$. The recursion gives first $e^{(k)}_{Y^{N_{v'}}}$ on the strands $Y^kY^{N_{v'}}$, then $e^{(k+k')}_Y=(e^{(k)}_Y\otimes1)(1\otimes e^{(k')}_Y)$ on $Y^kY^{k'}Y$. The right side gives first $e^{(k')}_Y$ on $Y^{k'}Y$ from $\beta_{v'c}$, then $e^{(k)}_{Y^{N_{v'}}Y}=(1\otimes e^{(k)}_Y)(e^{(k)}_{Y^{N_{v'}}}\otimes1)$ by multiplicativity in the passed object. The two first factors act on disjoint strands and commute, and the remaining factor is the same. So no coherence theorem for braid words is used, only multiplicativity in both variables and the interchange law.

$\beta_w$ is a composite of unitaries, so $\mathcal W$ is a unitary morphism. The fusion decomposition $g\otimes h\otimes\varphi\mapsto(g\otimes h)\varphi$ is isometric, since $\varphi^*(g^*g'\otimes h^*h')\varphi'=\langle g,g'\rangle\langle h,h'\rangle\varphi^*\varphi'$ and $g^*g'\in\mathrm{Hom}(x,x')=0$ for $x\ne x'$. It is onto by counting dimensions. Each factor is again ordered, $\mathrm{Hom}(y,Y^K)\cong\bigoplus_q\Lambda^q\mathbb C^K\otimes\mathrm{Hom}(y,B^q)$.

**(4)** $\det(i_b)_{J'J}=1$ if $J'=b(J)$ and $0$ otherwise, so $V_{i_b}=v_w$, the map that places $i$ at the detail slots. By the recursion and $e^{(k)}_Y(i^{\otimes k}\otimes1)=1\otimes i^{\otimes k}$, which follows from centrality and multiplicativity, $\beta_wv_w=1\otimes i^{\otimes K}$. Then $\mathcal WV_S=\beta_wV_U^*V_Uv_w=1\otimes i^{\otimes K}$, and the projection identity follows.
Taking adjoints of $e_W(i\otimes1)=1\otimes i$ with $e_W^*=e_W^{-1}$ gives $(1\otimes i^*)e_W=i^*\otimes1$. So $ii^*$ and $jj^*$ are endomorphisms of $(Y,e)$ in $Z(\mathcal C)$, and they commute with every crossing in which the detail strand passes. Each crossing in $\beta_w$ has detail strands in the first variable, so $\beta_w^*(1\otimes q_k)\beta_w=(ii^*)_{d_k}$.

**(5)** $\alpha$ is conjugation of $T\otimes1$ by a unitary. *Intertwining.* $\beta_w^*(T\otimes1)\beta_wv_w=\beta_w^*(T\otimes1)(1\otimes i^{\otimes K})=v_wT$, and conjugating by $V_U$ with $V_Uv_w=V_S$ gives $\alpha(T)V_S=V_ST$.
*Padding.* Apply the slide lemma to $w=(uv)x$. Its crossing factor acts on the strands $Y^{K_u+K_v}Y^{N_x}$, disjoint from $T_v$, and $\beta_x^*\beta_x=1$. Apply it again to $uv$. The factor $e^{(K_u)}_{Y^{N_v}}$ carries $T_v$ across by naturality in the passed object, $e^*(T_v\otimes1)e=1\otimes T_v$, and $\beta_u^*\beta_u=1$. What remains is the displayed formula. No assumption on the first or last letter of $u,v,x$ is made.
*Commutation.* Disjoint arcs give commuting $T$, and $\alpha$ is a homomorphism. By (4), $V_U(ii^*)_{d_k}V_U^*=V_U\beta_w^*(1\otimes q_k)\beta_wV_U^*$, which commutes with $\alpha(T)=V_U\beta_w^*(T\otimes1)\beta_wV_U^*$ by interchange.

**(6)** By (5), $\beta_w^*(T\otimes1)\beta_w$ acts on the slots from $b_l$ to $b_j$ inside $[a_l-r,a_j+r]$, with the identity elsewhere. By (2), $V_{L_m}$ is the tensor product of the block maps in slot order. Conjugating an operator on an interval $I$ by it involves only the blocks meeting $I$, since the others cancel against their adjoints, so the support grows by at most $4r-1$ on each side. Two layers give $r+2(4r-1)\le9r$. $\square$

## 3. Scope and what fails

- **No braid for $V$.** Items 1 and 2 use only $Y=1\oplus B$. Particles never pass one another in $V_S$, and the determinant is the sign of ordered positions under Cauchy–Binet. It is not an exchange statistics for the labels. Permanents do not compose for hard-core ordered occupancy.
- **Half-braiding for $\alpha$.** It is used only where a charged detail strand crosses a coarse strand. A unitary half-braiding with central vacancy is sufficient. For one local crossing of one detail past one site, [W13](crossing.md) shows that it is also necessary in the sense stated there. [K12](central-vacuum.md) shows that centrality is forced *within* the two-cell form built from a given half-braiding. It does not show that every unital local intertwining refinement needs a half-braiding, and none is claimed. As in [fock.md](fock.md) §5, unitality alone needs no crossing data.
- **Completion matters.** $\alpha$ depends on $U$, not only on $S$. Replacing the detail columns by $Ui_dw$ for a unitary $w$ on $\mathbb C^K$ changes $V_U$ by a map that can carry a detail particle past an occupied coarse slot without a crossing, so $\alpha$ changes in general. No example is computed. If $w$ is block diagonal on runs of consecutive detail slots with no coarse slot between them, then $\alpha$ is unchanged. Indeed $ii^*$ is an idempotent of $Z(\mathcal C)$, so $(B,e)\subset(Y,e)$ and $i,j$ are morphisms of $Z(\mathcal C)$. Hence $V_w$ on a run is an endomorphism of $(Y,e)^{\otimes{\rm run}}$ in $Z(\mathcal C)$. A later coarse strand passes the whole run, so $\beta_wV_{\hat w}=(1\otimes V_w)\beta_w$ by the definition of a morphism of $Z(\mathcal C)$, and $V_w$ acts on a factor disjoint from $T$.
- **Trees.** For banks $U_1,U_2$, $V_{S_2}V_{S_1}=V_{S_2S_1}$ and $\alpha_2\alpha_1(T)V_{S_2S_1}=V_{S_2S_1}T$. Different factorisations of the same $S$ may give different composite $\alpha$. No path independence is claimed. [W2](wavelets.md) already shows tree dependence in the occupancy-preserving class.
- **Dense banks.** Items 1 to 5 hold for every unitary $U$. Without the anchored support of item 6 the image of a one-site coarse observable is in general supported on the whole chain, and nothing local is claimed.
- **Vacua.** $V_S$ preserves particle number. So by [A7](annulus-vacuum.md) the bare bank cannot carry the uniform cup vacua to one another in norm. Hopping and vacuum dressing are not treated here.
- **Finite chains only.** The line is not written out. It should follow as in [W7](lift.md), but this is not checked.

## 4. Examples

**Half-$E_8$.** $Y=1\oplus x$ has the unique central lift $\mathbb 1\oplus(2,1)$ and a unique half-braiding ([H10](generator.md)). So items 3 to 5 hold with no choice of crossing. The explicit crossing matrices of $(2,1)$ remain open.

**A non-integral step, $N=2$, $M=3$.** Take $S=\big(\tfrac1{\sqrt2}(1,1,0)^{\mathsf T},\tfrac1{\sqrt6}(-1,1,2)^{\mathsf T}\big)$. All three $2\times2$ minors equal $1/\sqrt3$. For total charge $z=x$, with $\dim\mathrm{Hom}(x,Y^2)=3$ and $\dim\mathrm{Hom}(x,Y^3)=9$, $V_S$ is $S\otimes1$ on one particle and $\tfrac1{\sqrt3}(1,1,1)^{\mathsf T}\otimes1_{\mathrm{Hom}(x,x\otimes x)}$ on two. Complete with the detail column $\tfrac1{\sqrt3}(1,-1,1)^{\mathsf T}$ at slot $2$, so $w=cdc$ and $\beta_w=1_Y\otimes e_Y$. Then $\alpha(T)=V_U(1\otimes e_Y)^*(T\otimes1)(1\otimes e_Y)V_U^*$. The charge $t$ is absent from $Y^2$ and present in $Y^3$, so on $t$ the fine chain has states with no coarse counterpart, all in the detail sectors.

## 5. Diagnostics

Hand checks only. The minors $1/\sqrt3$, the orthonormality of the columns, the completing column and the sector dimensions $3$ and $9$ of §4 were computed by hand from the fusion ring. No numerics are used.
