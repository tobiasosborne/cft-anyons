# Many-body lift of one-particle wavelet banks

*Status. Lemmas A and B and Theorem W7 (a), (c) are reviewed in [reviews/lift.md](reviews/lift.md). Lemma 0, Lemma C and the proof of (b) were added in review and checked independently during integration. See §4 for what is not covered.*

## Question

A scalar orthonormal two-channel filter bank is a unitary $U$ on $\ell^2(\mathbb Z)$ of finite propagation, scaling and wavelet channels together. Does every such $U$ lift, uniformly in the unitary fusion category $\mathcal C$, to a bounded-spread automorphism of the chain algebra $\mathrm{End}_{\mathcal C}(X^I)$, and, given crossing data on $X$, to unital embeddings coarse $\to$ fine whose isometric low-pass parts compose functorially?

## 1. Setting

Let $\mathcal C$ be a unitary fusion category, strictified. Write $\mathrm{Irr}$ for its simple objects. The site object is one copy of each simple, with orthonormal inclusions $\iota_a\colon a\to X$,
$$X=\bigoplus_{a\in\mathrm{Irr}}a,\qquad \sum_a\iota_a\iota_a^*=1_X,\qquad \iota:=\iota_{\mathbf 1}\ \text{(the empty site)}.$$
For a finite interval $I\subset\mathbb Z$ put $X^I=X^{\otimes I}$, factors in increasing site order, and $\mathcal A_I=\mathrm{End}_{\mathcal C}(X^I)$. For intervals $I\subset I'$ the padding $T\mapsto 1_{X^{I'_-}}\otimes T\otimes1_{X^{I'_+}}$ is a unital injective $*$-homomorphism. Let $\mathcal A$ be the inductive limit and $I^{+s}=[\min I-s,\max I+s]$.

**Configurations.** For $J\subset I$ with $|J|=p$ and labels $a\in(\mathrm{Irr}\setminus\{\mathbf 1\})^p$ let $\iota_{J,a}\colon a_1\cdots a_p\to X^I$ place $\iota_{a_i}$ at the $i$th smallest element of $J$ and $\iota$ elsewhere. These are isometries with orthogonal ranges and $\sum_{J,a}\iota_{J,a}\iota_{J,a}^*=1_{X^I}$. For simple $z$, $\mathrm{Hom}(z,X^I)$ is a Hilbert space with $\langle f,g\rangle1_z=f^*g$, and $f\mapsto(\iota_{J,a}^*f)_{J,a}$ is unitary onto $\bigoplus_{J,a}\mathrm{Hom}(z,a_1\cdots a_p)$. Tensoring with $\iota$ at added sites gives isometric inclusions $\mathrm{Hom}(z,X^I)\to\mathrm{Hom}(z,X^{I'})$ that fix $J$ and $a$. The completion of the union is
$$K_z=\bigoplus_{p\ge0}\ell^2(\Delta_p)\otimes\mathrm{Lab}_p(z),\qquad \mathrm{Lab}_p(z)=\bigoplus_{a\in(\mathrm{Irr}\setminus\mathbf 1)^p}\mathrm{Hom}(z,a_1\cdots a_p),$$
with $\Delta_p=\{j_1<\dots<j_p\}\subset\mathbb Z$. Put $K=\bigoplus_{z\in\mathrm{Irr}}K_z$. The vacuum $\Omega=\iota^{\otimes I}\in\mathrm{Hom}(\mathbf 1,X^I)$ spans $\ell^2(\Delta_0)\otimes\mathrm{Lab}_0(\mathbf 1)$.

*Empty sites versus trivial charge.* Two different "trivial" things occur. The empty site is the summand $\iota\colon\mathbf 1\to X$, and a configuration records only non-empty sites. Trivial total charge is $z=\mathbf 1$, and if there is any nonvacuum label $a$, then $K_{\mathbf 1}$ contains a pair $a,\bar a$. Thus in a nontrivial category $\mathbb C\Omega\subsetneq K_{\mathbf 1}$.

**Representation.** $T\in\mathcal A_I$ acts on $\mathrm{Hom}(z,X^J)$, $J\supset I$, by composition with its padding. This is compatible with the inclusions and defines a $*$-representation $\pi\colon\mathcal A\to B(K)$. It is faithful on each $\mathcal A_I$, since $Tf=0$ for all $f\in\mathrm{Hom}(z,X^I)$ and all $z$ forces $T=0$. Hence $\pi$ is isometric and we identify $\mathcal A$ with $\pi(\mathcal A)$.

**Lemma 0 (full support).** The restriction of $\pi$ to $K_{\mathbf 1}=\overline{\pi(\mathcal A)\Omega}$ is already faithful.

*Proof.* $\pi(\mathcal A_I)\Omega=\mathrm{Hom}(\mathbf 1,X^I)$, so $K_{\mathbf 1}$ is the cyclic space of $\Omega$. Let $0\ne T\in\mathcal A_I$, choose simple $w$ and $f\in\mathrm{Hom}(w,X^I)$ with $Tf\ne0$, and put $\tilde f=(1_{X^I}\otimes\iota_{\bar w})(f\otimes1_{\bar w})\mathrm{coev}_w\in\mathrm{Hom}(\mathbf 1,X^{I\cup\{\max I+1\}})$. Since $g\mapsto(g\otimes1_{\bar w})\mathrm{coev}_w$ is injective (Frobenius reciprocity) and $\iota_{\bar w}$ is an isometry, $(T\otimes1_X)\tilde f\ne0$. $\square$ This uses that $\bar w$ is a summand of $X$.

**The lift.** Identify $\ell^2(\Delta_p)=\Lambda^p\ell^2(\mathbb Z)$ by $\delta_{j_1<\dots<j_p}\leftrightarrow e_{j_1}\wedge\dots\wedge e_{j_p}$. For a contraction or isometry $U$ between copies of $\ell^2(\mathbb Z)$ put
$$\Gamma^{\rm ord}(U)=\bigoplus_{z}\bigoplus_p\Lambda^pU\otimes1_{\mathrm{Lab}_p(z)}.$$
Matrix elements are minors, $\langle\delta_{J'}|\Lambda^pU|\delta_J\rangle=\det U_{J'J}$. Positions move as a free fermion and the label word $a$ is carried unchanged in rank order. Then $\Gamma^{\rm ord}(UV)=\Gamma^{\rm ord}(U)\Gamma^{\rm ord}(V)$, $\Gamma^{\rm ord}(U^*)=\Gamma^{\rm ord}(U)^*$, $\Gamma^{\rm ord}(U)\Omega=\Omega$, and $\Gamma^{\rm ord}$ is strongly continuous on unitaries, because $U_N\to U$ strongly gives $U_N^{\otimes p}\to U^{\otimes p}$ strongly on each sector and all sectors have norm $\le1$.

**Propagation.** $U$ has propagation $\le R$ if $\langle e_i,Ue_j\rangle=0$ for $|i-j|>R$. Let $Se_j=e_{j+1}$ and $L_n=\ell^2(j\le n)$. For unitary $U$ of propagation $\le R$,
$$L_{n-R}\subset UL_n\subset L_{n+R}.\tag{1}$$

## 2. References

- D. Gross, V. Nesme, H. Vogts, R. F. Werner, [Index theory of one dimensional quantum walks and cellular automata](https://arxiv.org/abs/0910.3675), Commun. Math. Phys. 310 (2012) 419–454. Definition 2, eq. (16), and eq. (18) of §6.1–6.2 define $\operatorname{ind}U=\operatorname{Tr}(U^*PU-P)$ with $P$ the projection onto $x\ge0$, so that the right shift has index $1$. Theorem 3 (§6.3): integrality and locality (items 1–2), additivity (3), $\operatorname{ind}U=0$ iff local decoupling (4) iff local implementability, then a product of two partitioned unitaries (5). Eq. (35) of §7.5 gives $\operatorname{ind}U=\operatorname{rank}(P_{MR}UP_{LM})-\dim H_M$ whenever $UH_L\perp H_R$ and $UH_R\perp H_L$.
- G. Evenbly, S. R. White, [Representation and design of wavelets using unitary circuits](https://arxiv.org/abs/1605.07312), Phys. Rev. A 97 (2018) 052314. §II defines unitary circuits, §III.B writes $D4$ as a depth-two circuit (eqs. 10–11) and §III.C treats generic dyadic orthogonal wavelets. Used only as the source of finite-propagation unitary banks.
- No priority is claimed.

## 3. Results

**Lemma A (one-particle factorisation).** Let $U$ be unitary on $\ell^2(\mathbb Z)$ with propagation $\le R$.

1. $d_n:=\dim(UL_n\ominus L_{n-R})$ is independent of $n$, and $\nu:=d_n-R\in[-R,R]$ equals the GNVW index $\operatorname{ind}U$.
2. Let $r\ge\max(1,R+|\nu|)$ be an integer, $V=S^{-\nu}U$ and $k_m=2rm$. There are unitaries $B_m$ on $\ell^2(W_m)$, $W_m=[k_m-r+1,k_m+r]$, and $C_m$ on $\ell^2((k_{m-1},k_m])$ with
$$U=S^{\nu}\Big(\bigoplus_mB_m\Big)^*\Big(\bigoplus_mC_m\Big),$$
each sum acting as the identity off its intervals. Both families of intervals tile $\mathbb Z$ with width $2r$.

*Proof of 1.* By (1) the quotient is finite with $0\le d_n\le2R$. In $L_{n-R}\subset UL_n\subset UL_{n+1}$ and $L_{n-R}\subset L_{n+1-R}\subset UL_{n+1}$ each step of length one has codimension one, so $\dim(UL_{n+1}\ominus L_{n-R})=d_n+1=1+d_{n+1}$. For the index take $H_L=L_{n-R}$, $H_M=\ell^2([n-R+1,n])$, $H_R=L_n^\perp$ in GNVW (35). By (1), $UH_L\perp H_R$ and $UH_R\perp H_L$, and $P_{MR}UL_n=UL_n\ominus L_{n-R}$ because $L_{n-R}\subset UL_n$. Hence $\operatorname{ind}U=d_n-R$. $\square$

*Proof of 2.* $V$ has propagation $\le R+|\nu|\le r$, so $L_{n-r}\subset VL_n\subset L_{n+r}$. Applying $S^{-\nu}$ to $L_{n-R}\subset UL_n$ gives $L_{n-R-\nu}\subset VL_n$ with codimension $d_n$, and $n-R-\nu\ge n-r$. Therefore
$$\dim(VL_n\ominus L_{n-r})=d_n+(r-R-\nu)=r.\tag{2}$$
Fix $k=k_m$. By (2), $VL_k=L_{k-r}\oplus M$ with $M\subset\ell^2(W_m)$, $\dim M=r$, and $N:=\ell^2([k-r+1,k])\subset\ell^2(W_m)$ has $\dim N=r$. Choose $B_m$ unitary on $\ell^2(W_m)$ with $B_mM=N$. Then $B_mVL_k=L_k$. For $m'\ne m$ the window $W_{m'}$ lies in $L_k$ or in $L_k^\perp$, so $B_{m'}$ preserves $L_k$. With $B=\bigoplus_mB_m$ this gives $BVL_k=L_k$ for every $k=k_m$. So the unitary $BV$ commutes with each $P_{L_{k_m}}$ and is $\bigoplus_mC_m$ on the intervals $(k_{m-1},k_m]$. Finally $U=S^\nu B^*(BV)$. $\square$

**Lemma B (block lift).** Let $D$ be a finite interval and $u$ unitary on $\ell^2(D)$. Set
$$T_u=\sum_{q\ge0}\ \sum_{\substack{J,J'\subset D\\|J|=|J'|=q}}\ \sum_{b\in(\mathrm{Irr}\setminus\mathbf 1)^q}\det(u_{J'J})\ \iota_{J',b}\,\iota_{J,b}^* .$$
Then $T_u\in\mathcal A_D$ is unitary and $\pi(T_u)=\Gamma^{\rm ord}(u\oplus1)$. Hence $T_{uv}=T_uT_v$, and $T_{u_1\oplus u_2}=T_{u_1}\otimes T_{u_2}$ for adjacent intervals $D_1<D_2$.

*Proof.* $T_u$ is a morphism, being built from the $\iota_{J,b}$, and in the decomposition $X^D\cong\bigoplus_{J,b}b_1\cdots b_q$ it is $\bigoplus_{q,b}\Lambda^qu\otimes1$, hence unitary. Pad to $X^{D_-}X^DX^{D_+}$. From $\iota_{J_-\cup J\cup J_+,\,a_-ba_+}=\iota_{J_-,a_-}\otimes\iota_{J,b}\otimes\iota_{J_+,a_+}$,
$$\big((1\otimes T_u\otimes1)f\big)_{J_-\cup J'\cup J_+,\,a}=\sum_{J\subset D}\det(u_{J'J})\,f_{J_-\cup J\cup J_+,\,a}.$$
For $U=u\oplus1$ and $J_-<D<J_+$,
$$\Lambda^pU\,(e_{J_-}\wedge e_{J_D}\wedge e_{J_+})=\sum_{J'\subset D}\det(u_{J'J_D})\,e_{J_-}\wedge e_{J'}\wedge e_{J_+},$$
and $e_{J_-}\wedge e_{J'}\wedge e_{J_+}=e_{J_-\cup J'\cup J_+}$ with no sign because $D$ is an interval. The label word is untouched on both sides, so the two operators agree on the dense union. Multiplicativity follows from that of $\Gamma^{\rm ord}$ and faithfulness of $\pi$, and the tensor rule from $\Gamma^{\rm ord}(u_1\oplus u_2)=\pi(T_{u_1}\otimes1)\pi(1\otimes T_{u_2})$. $\square$

**Crossing data.** A *unitary half-braiding* on $X$ is a family of unitaries $e_Y\colon X\otimes Y\to Y\otimes X$, natural in $Y\in\mathcal C$, with $e_{\mathbf 1}=1_X$ and $e_{Y\otimes Y'}=(1_Y\otimes e_{Y'})(e_Y\otimes1_{Y'})$, that is, a unitary lift $(X,e)\in Z(\mathcal C)$. The vacuum is *central* if $\iota$ is a morphism $(\mathbf 1,1)\to(X,e)$ of $Z(\mathcal C)$, i.e. $e_Y(\iota\otimes1_Y)=1_Y\otimes\iota$. By naturality and the hexagon this holds for all $Y$ once it holds for $Y=X$, since $X$ has full support. If $\mathcal C$ is braided, $e_Y=c_{X,Y}$ is such data and the vacuum is automatically central. Put
$$e^{(n)}_Y=(e_Y\otimes1_{X^{n-1}})(1_X\otimes e_Y\otimes1_{X^{n-2}})\cdots(1_{X^{n-1}}\otimes e_Y)\colon X^n\otimes Y\to Y\otimes X^n,$$
which is unitary and natural in $Y$, and satisfies $e^{(n+1)}_Y=(e_Y\otimes1_{X^n})(1_X\otimes e^{(n)}_Y)=(e^{(n)}_Y\otimes1_X)(1_{X^n}\otimes e_Y)$.

**Lemma C (shuffle).** For a finite fine interval $Z$ write $E_Z=X^{Z_{\rm ev}}$ and $O_Z=X^{Z_{\rm odd}}$, in increasing order. Define $\beta_Z\colon X^Z\to E_Z\otimes O_Z$ by $\beta_\emptyset=1$ and, for $Z=Z'\cup\{z\}$ with $z=\max Z$,
$$\beta_Z=\beta_{Z'}\otimes1_X\ \ (z\text{ odd}),\qquad \beta_Z=\big(1_{E_{Z'}}\otimes e^{(|Z'_{\rm odd}|)}_X\big)(\beta_{Z'}\otimes1_X)\ \ (z\text{ even}).$$
Then $\beta_Z$ is unitary, and for $w=\min Z-1$ and $Z^+=\{w\}\cup Z$,
$$\beta_{Z^+}=1_X\otimes\beta_Z\ \ (w\text{ even}),\qquad \beta_{Z^+}=(e_{E_Z}\otimes1_{O_Z})(1_X\otimes\beta_Z)\ \ (w\text{ odd}).$$
If the vacuum is central, then $\beta_Zv_Z=1_{E_Z}\otimes\iota^{\otimes|Z_{\rm odd}|}$, where $v_Z\colon E_Z\to X^Z$ places $\iota$ at the odd sites.

*Proof.* Induction on $|Z|$. For $Z=\emptyset$ both sides are $1_X$, using $e_{\mathbf 1}=1$. Let $z=\max Z$, $Z_0=Z\setminus\{z\}$, $E=E_{Z_0}$, $O=O_{Z_0}$, $m=|Z_{0,\rm odd}|$, and assume the claim for $Z_0$. If $z$ is odd both sides equal the claim for $Z_0$ tensored with $1_X$. If $z$ and $w$ are even, both sides are $(1_{XE}\otimes e^{(m)}_X)(1_X\otimes\beta_{Z_0}\otimes1_X)$. If $z$ is even and $w$ odd, then $E_Z=E\otimes X$ and $O_{Z_0^+}=X\otimes O$. Both sides end in $1_X\otimes\beta_{Z_0}\otimes1_X$, before which the right recursion and the induction hypothesis give
$$(1_E\otimes e^{(m+1)}_X)(e_E\otimes1_{OX})=(1_E\otimes e_X\otimes1_O)(1_{EX}\otimes e^{(m)}_X)(e_E\otimes1_{OX}),$$
and the left formula gives
$$(e_{EX}\otimes1_O)(1_{XE}\otimes e^{(m)}_X)=(1_E\otimes e_X\otimes1_O)(e_E\otimes1_{XO})(1_{XE}\otimes e^{(m)}_X).$$
By interchange, in both expressions the two rightmost factors compose to $e_E\otimes e^{(m)}_X$ (interchange law). The vacuum identity follows from the right recursion and $e^{(m)}_X(\iota^{\otimes m}\otimes1_X)=1_X\otimes\iota^{\otimes m}$. $\square$

No coherence theorem for braid words is used, and the recursion needs only the crossings $e$, with an odd strand moving right past even strands.

**Theorem W7.** Let $\mathcal C$ be a unitary fusion category and $X$ as in §1.

**(a) Spread.** Let $U$ be unitary on $\ell^2(\mathbb Z)$ with propagation $\le R$, not necessarily translation invariant. Then $\gamma_U=\mathrm{Ad}\,\Gamma^{\rm ord}(U)$ is a $*$-automorphism of $\mathcal A$ with $\gamma_U(\mathcal A_I)\subset\mathcal A_{I^{+s}}$, $s\le9R$. Moreover $\gamma_{UV}=\gamma_U\gamma_V$, $\gamma_S$ is translation by one site and $\gamma_{u\oplus1}=\mathrm{Ad}\,T_u$.

**(b) Banks.** Let $(X,e)$ be a unitary half-braiding with central vacuum, for instance $e=c_{X,-}$ if $\mathcal C$ is braided. Let $U$ be as in (a) on the fine lattice, $i_{\rm ev}e_k=e_{2k}$, $G=Ui_{\rm ev}$ the low-pass isometry and $J_G=\Gamma^{\rm ord}(G)$. There is a unital injective $*$-homomorphism $\alpha_U\colon\mathcal A^{\rm c}\to\mathcal A^{\rm f}$ with
$$\alpha_U(\mathcal A_{[a,b]})\subset\mathcal A_{[2a-s,\,2b+s]},\qquad \alpha_U(T)\,J_G=J_G\,T,\qquad J_G\Omega=\Omega,$$
so $\langle\Omega,\alpha_U(T)\Omega\rangle=\langle\Omega,T\Omega\rangle$. Both identities hold on all of $K=\bigoplus_zK_z$, not only on the vacuum sector.

**(c) Towers.** Let $U_n$ have propagation $\le R_n$ and $G_n=U_ni_{\rm ev}$. Then $J_{G_{n+1}}J_{G_n}=\Gamma^{\rm ord}(G_{n+1}G_n)$, and the $\alpha_{U_n}$ compose to unital embeddings $\alpha_{m,n}$ with $\alpha_{m,n}(T)J_{m,n}=J_{m,n}T$, $J_{m,n}=J_{G_{m-1}}\cdots J_{G_n}$. Assume the scalar approximation property (MRA): isometries $\Phi_n\colon\ell^2(\mathbb Z)\to L^2(\mathbb R)$ with $\Phi_{n+1}G_n=\Phi_n$ and dense union of ranges. Then the $\Gamma^{\rm ord}(\Phi_n)$ give, in every sector $z$ at once,
$$\varinjlim K^{(n)}\ \cong\ \bigoplus_{z}\bigoplus_{p\ge0}\Lambda^pL^2(\mathbb R)\otimes\mathrm{Lab}_p(z)\ \cong\ \bigoplus_{z,p}L^2\big(\{x_1<\dots<x_p\};\mathrm{Lab}_p(z)\big),$$
with $\Omega$ in the summand $z=\mathbf 1$, $p=0$.

### Proof of W7

**(a)** Write $U=S^\nu B^*C$ by Lemma A with $r=\max(1,R+|\nu|)$. If $R=0$ then $U$ is diagonal and Lemma B on one-site blocks gives $s=0$. By multiplicativity $\gamma_U=\gamma_S^\nu\gamma_{B^*}\gamma_C$. *Shift.* $\Lambda^pS\,e_J=e_{J+1}$ with no sign, and every site carries the same object, so $\Gamma^{\rm ord}(S)\pi(T)\Gamma^{\rm ord}(S)^*=\pi(\tau T)$ with $\tau T\in\mathcal A_{I+1}$ the same morphism. *Layers.* Let $T\in\mathcal A_I$ and $F$ the finite set of $m$ whose tile meets $I$. By strong continuity $\Gamma^{\rm ord}(C)=\Gamma_F\Gamma'$, where $\Gamma_F=\pi\big(\bigotimes_{m\in F}T_{C_m}\big)$ and $\Gamma'$ is a strong limit of products of $\pi(T_{C_m})$ with tiles disjoint from $I$. Each of these commutes with $\pi(T)$, hence so does $\Gamma'$. So $\gamma_C(T)=\mathrm{Ad}\big(\bigotimes_FT_{C_m}\big)(T)\in\mathcal A_H$ with $H$ the hull of $I$ and the tiles in $F$, and $H\subset I^{+(2r-1)}$. The same holds for $B^*$. So $s\le|\nu|+2(2r-1)$, and for $R\ge1$, $|\nu|\le R$ and $r\le2R$ give $s\le9R$. The same bound holds for $U^*$. Thus $\gamma_U$ and $\gamma_U^{-1}=\gamma_{U^*}$ preserve $\mathcal A_{\rm loc}$, and being spatial they extend to $\mathcal A$.

*Independence of choices.* $\Gamma^{\rm ord}(U)$ is defined from $U$ alone, so $\gamma_U$ does not depend on $r$, $B_m$ or $C_m$. Replacing $\iota_a$ by $\lambda_a\iota_a$, $|\lambda_a|=1$, conjugates $K$ by a label-diagonal unitary, which commutes with $\Gamma^{\rm ord}(U)$.

**(b)** *Embedding.* For a fine interval $Z$ and $T\in\mathrm{End}(E_Z)$ put $E_Z(T)=\beta_Z^*(T\otimes1_{O_Z})\beta_Z\in\mathcal A_Z$, a unital injective $*$-homomorphism. It is compatible with one-site padding on either side, and hence with all padding. On the right, an odd site gives $\beta_Z\otimes1_X$ and an even one $(1_{E_Z}\otimes e^{(m)}_X)(\beta_Z\otimes1_X)$. The first factor is the identity on $E_Z$, where $T$ sits, so $E_{Z\cup\{z\}}(T\otimes1)=E_Z(T)\otimes1_X$, with $T\otimes1=T$ if $z$ is odd. On the left use Lemma C. For even $w$ the claim is immediate. For odd $w$, naturality of $e$ in the whole block $E_Z$ gives
$$e_{E_Z}^*(T\otimes1_X)e_{E_Z}=1_X\otimes T\qquad(T\in\mathrm{End}(E_Z)),$$
so $E_{Z^+}(T)=1_X\otimes E_Z(T)$. This is where an arbitrary multi-site $T$ is handled: a single odd strand crosses the whole even cable at once, and no factorisation of $T$ into one-site pieces is needed. Identifying the coarse interval $[a,b]$ with $[2a,2b]_{\rm ev}$, the maps $E_Z$ define a unital injective $*$-homomorphism $E\colon\mathcal A^{\rm c}\to\mathcal A^{\rm f}$ with $E(\mathcal A_{[a,b]})\subset\mathcal A_{[2a,2b]}$. Put $\alpha_U=\gamma_U\circ E$. Its spread follows from (a).

*Intertwining.* With $Z=[2a,2b]$, Lemma C gives $E_Z(T)v_Z=\beta_Z^*(T\otimes1)(1\otimes\iota^{\otimes})=\beta_Z^*(1\otimes\iota^{\otimes})T=v_ZT$. Since $\iota_a^*\iota=0$ for $a\ne\mathbf 1$ and $\iota^*\iota=1$, composing with $v_Z$ on $\mathrm{Hom}(z,X^{[a,b]})$ is $\Gamma^{\rm ord}(i_{\rm ev})$, as $\Lambda^pi_{\rm ev}\,e_J=e_{2J}$ preserves order. With padding compatibility this gives $\Gamma^{\rm ord}(i_{\rm ev})T=E(T)\Gamma^{\rm ord}(i_{\rm ev})$ on the dense union in each $K_z$, and so on $K$. Conjugating by $\Gamma^{\rm ord}(U)$ gives $\alpha_U(T)J_G=J_GT$. Finally $\Lambda^0=1$ gives $J_G\Omega=\Omega$.

**(c)** Functoriality of $\Lambda^p$ gives $J_{G_{n+1}}J_{G_n}=\Gamma^{\rm ord}(G_{n+1}G_n)$, and the intertwining relations compose. Under (MRA) the ranges $V_n=\Phi_n\ell^2(\mathbb Z)$ increase with dense union. The $\Lambda^p\Phi_n$ are isometries with $\Lambda^p\Phi_{n+1}\Lambda^pG_n=\Lambda^p\Phi_n$, and $\bigcup_n\Lambda^pV_n$ contains every wedge of vectors in $\bigcup_nV_n$, hence is dense in $\Lambda^pL^2(\mathbb R)$. Each $J_G$ preserves $z$ and $p$, and each $\mathrm{Lab}_p(z)$ is finite-dimensional, so the limit is the closed sum of the sectorwise limits. Antisymmetric functions on $\mathbb R^p$ correspond to $L^2$ functions on the chamber $x_1<\dots<x_p$. $\square$

**Running example.** For the even half of E8, which is not braided, (a) holds as stated, and (b)–(c) hold verbatim with $e$ the half-braiding of any unitary lift of $X=\mathbf 1\oplus x\oplus y\oplus t$ to $Z(\mathcal C)$ for which $\iota$ is a morphism of $Z(\mathcal C)$. The [central lift count](half-e8-lifts.md) provides ten such classes. The [empty strand test](central-vacuum.md) explains the assumption on the unit.

**Remarks.** (i) By Theorem 3(5) of GNVW, $\nu\ne0$ means $U$ is not locally implementable on $\ell^2(\mathbb Z)$, so the shift cannot be absorbed into the layers. Whether $\gamma_U$ is then outer is not examined. (ii) For $\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$, $\mathcal A$ is the parity-even part of a qubit chain and $\Gamma^{\rm ord}(U)$ is the Jordan–Wigner image of the Gaussian unitary $\bigoplus_p\Lambda^pU$. Contiguity in Lemma B is the absence of a Jordan–Wigner string across a block. (iii) The Haar bank $Ue_{2k}=(e_{2k}+e_{2k+1})/\sqrt2$, $Ue_{2k+1}=(e_{2k}-e_{2k+1})/\sqrt2$ is one layer of $2\times2$ blocks with $\det u=-1$. Its block lift is $1$ on the empty pair, $u$ on one particle with its label, and $-1$ on the doubly occupied pair with labels $(a,b)$ in order. (iv) Different lifts $(X,e)$ give different embeddings in general. For braided $\mathcal C$, $c_{X,-}$ and $c_{-,X}^{-1}$ are two such choices.

## 4. Open claims and limitations

- **Complete unitary bank.** The input is the whole unitary $U$. The low-pass isometry $G$ alone does not determine $\alpha_U$, and nothing is claimed for non-orthogonal or biorthogonal filters.
- **(MRA) is assumed.** It is a scalar wavelet statement, standard for Haar and for Daubechies filters under the usual conditions, and is not proved here. Parts (a) and (b) hold for every finite-propagation unitary bank, while the Fock identification in (c) needs (MRA).
- **Crossing data.** Part (b) needs a unitary half-braiding on $X$ with central vacuum. Part (a) needs none.
- **Site object.** $X$ is one copy of each simple. The proofs appear to use only an orthogonal decomposition of $X$ into simple summands with one distinguished unit summand $\iota$, together with full support in Lemma 0. That generalisation is not written out.
- **Dyadic interleaving only.** Dilation $m\ge3$ needs $m-1$ detail classes and a shuffle of $m$ residue classes. It is not checked.
- **Full line only.** Lemma A uses the whole of $\mathbb Z$. Half lines, intervals and boundary wavelets are not treated.
- **No label statistics.** Labels stay in rank order and particles never pass one another. Fermionic labels, as in super fusion categories, are not treated.
- **Kinematics only.** No Hamiltonian, no limits of operators and no Koo–Saleur approximants. The link to [strips.md](strips.md#1-setting-and-hypotheses) is formal: $V_{m,n}=J_{m,n}$ restricted to $K_{\mathbf 1}$, the GNS space of $\Omega$, which is faithful by Lemma 0, and $\rho_n=\rho_m\circ\alpha_{m,n}$ by (b).
- **The bound $s\le9R$** is crude.

## 5. Diagnostics

None in the repository. Earlier private numerical checks of Lemmas A, B and of padding for $\mathrm{Vec}_{\mathbb Z_3}$ were removed because they are not reproducible from this repository.
