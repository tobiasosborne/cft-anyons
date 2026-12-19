# Can one vacuum keep charged order between two distant windows?

*19 December 2026. PR51, by Opus 5.5. The [Sol review](../reviews/reconstruction/charged-order.md), signed on the version with SHA-256 `5352d010…9bdf`, passed the numbered claims and asked for the repairs made here. This version is proposed and awaits an independent recheck.*

Take two windows of a fusion ring. Besides the operations inside each window there are operations that pass a central charge from one to the other. Their vacuum expectation, compared with the state that forgets them, is one number $f$. At finite size it obeys an exact sum rule, takes the value $\log\mathcal D$ on four equal arcs in every vector state invariant under the quarter shift, and grows with the windows. An invariant mixed state obeys only the upper bound $\log\mathcal D$ there. These facts hold for any dynamics and test nothing. The dynamics enters when the windows shrink. The first two tests of [PR1](principle.md#2-a-criterion-for-any-unitary-input) force $f\to0$. A product vacuum passes the other three tests and keeps $f=\log\mathcal D$ at every window size.

**What is new here.** The sum rule (1) is an instance of the entropic certainty principle of Magán and Pontello for global pure states. Their [Theorem 2, eq. (20), p. 3](https://arxiv.org/pdf/2005.01760#page=3) assumes a connected inclusion, meaning that the two centres meet in the scalars. The inclusion $N\subset M$ below can be disconnected, for example for pointed $\mathcal C$. That case is their [Appendix B, Corollary 5, eq. (83), p. 9](https://arxiv.org/pdf/2005.01760#page=9), whose right side averages the logarithms of the indices of the connected components. The finite proof below is self-contained, allows disconnected incidence $L_{ij}$ and gives one constant for all components. The categorical formula (2), the calibration, the commuting square and the vanishing theorem are proved here. No claim of priority is made for them.

## 1. Two windows and the charge between them

**Inputs.** Let $\mathcal C$ be a unitary fusion category in the conventions (S), (T), (P) of [A1 §1](../annulus-lattice.md#1-setting). Put $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$. Logarithms are natural. Work on the unit puncture $K=\operatorname{Hom}(1,Y^n)$. Cut the ring into four consecutive nonempty arcs $I_1,J_1,I_2,J_2$ with words $X_1,Z_1,X_2,Z_2$. Assume

- **(F)** each of the four words contains every simple object of $\mathcal C$.

When $Y$ contains the unit and generates, (F) holds for all sufficiently long arcs. Write $\mathcal A(I)$ for the word algebra of an arc on $K$ and
$$
 N=\mathcal A(I_1)\vee\mathcal A(I_2),\quad M=(\mathcal A(J_1)\vee\mathcal A(J_2))',\quad N\subset M,\quad M'\subset N' .
$$
For $i=(i_1,i_2)$ and $j=(j_1,j_2)$ in $\operatorname{Irr}(\mathcal C)^2$ put $d_i=d_{i_1}d_{i_2}$, $d_j=d_{j_1}d_{j_2}$ and $L_{ij}=\dim\operatorname{Hom}(1,i_1j_1i_2j_2)$. Entropies of states on finite matrix-block algebras use densities with respect to the ordinary block traces, and $S(w\|s)=\operatorname{Tr}w(\log w-\log s)$.

**Output PR51.1.** There are trace-preserving conditional expectations $E:M\to N$ and $E':N'\to M'$ for the traces $\tau_M=\sum_jd_j\operatorname{Tr}_j$ and $\tau_{N'}=\sum_id_i\operatorname{Tr}_i$ on the respective simple blocks. For a state $\omega$ on $B(K)$ set
$$
 f_\omega(I)=S_M(\omega\,\|\,\omega\circ E),\qquad f'_\omega(J)=S_{N'}(\omega\,\|\,\omega\circ E').
$$
For every unit vector $\Omega\in K$, with $\omega=\langle\Omega,\cdot\,\Omega\rangle$,
$$
 f_\omega(I)+f'_\omega(J)=2\log\mathcal D,                             \tag{1}
$$
$$
 f_\omega(I)=\log\mathcal D+\widehat S(I_1I_2)-\widehat S(J_1J_2),\qquad
 \widehat S(I_1I_2)=S(\omega|_N)+\sum_i p_i\log d_i .                 \tag{2}
$$
Here $p_i$ is the probability of the charges $i$ in the two windows, and $\widehat S(J_1J_2)$ is defined in the same way from $M'$. Thus $0\le f_\omega\le2\log\mathcal D$. For a mixed state, (1) becomes the inequality $f_\omega(I)+f'_\omega(J)\le2\log\mathcal D$.

The number $\widehat S$ is the entropy relative to the categorical trace. The density with respect to $\sum_id_i\operatorname{Tr}_i$ is $\sigma_i/d_i$.

**⟨1⟩1.** With $H_i=\bigotimes_r\operatorname{Hom}(i_r,X_r)$, $G_j=\bigotimes_r\operatorname{Hom}(j_r,Z_r)$ and $L_{ij}$ as a multiplicity space of that dimension,
$$
 K\cong\bigoplus_{i,j}H_i\otimes G_j\otimes\mathbb C^{L_{ij}},\quad
 N=\bigoplus_iB(H_i),\quad M'=\bigoplus_jB(G_j),
$$
$$
 M=\bigoplus_jB(V_j),\quad V_j=\bigoplus_iH_i\otimes\mathbb C^{L_{ij}},\qquad
 N'=\bigoplus_iB(W_i),\quad W_i=\bigoplus_jG_j\otimes\mathbb C^{L_{ij}} .
$$
All listed blocks are nonzero.

**Proof.** Resolve the four words into simples by isometries. Morphisms of a word act on its multiplicity factor, through the seam by A1.2. By (F) every $H_i,G_j$ is nonzero. The identities of ⟨1⟩2 show that for each $i$ some $L_{ij}$ is nonzero, and conversely.

**⟨1⟩2.** $\sum_jL_{ij}d_j=\mathcal Dd_i$ and $\sum_iL_{ij}d_i=\mathcal Dd_j$.

**Proof.** By duality and additivity of dimension $\sum_{j_2}d_{j_2}L_{ij}=d_{i_1}d_{j_1}d_{i_2}$. Multiply by $d_{j_1}$ and sum over $j_1$. The other identity is the same after a cyclic recut.

**⟨1⟩3.** The expectation $E$ exists, and on $x=(x_j)\in M$ it is
$$
 E(x)_i=\frac1{\mathcal Dd_i}\sum_jd_j\operatorname{Tr}_{\mathbb C^{L_{ij}}}\big((x_j)_{ii}\big).   \tag{3}
$$
If $\sigma=(\sigma_i)$ is the density of $\omega|_N$, the density of $\omega\circ E$ on $V_j$ is $s_j=\bigoplus_i\frac{d_j}{\mathcal Dd_i}\sigma_i\otimes1$. The formulas for $E'$ exchange $i$ with $j$.

**Proof.** Formula (3) defines a positive $N$-bimodule map. It is unital on $N$ by ⟨1⟩2. The trace $\tau_M$ restricts on block $i$ of $N$ to $\sum_jd_jL_{ij}\operatorname{Tr}=\mathcal Dd_i\operatorname{Tr}$, so (3) preserves $\tau_M$. Pair (3) with $\sigma$ to read off $s_j$.

**⟨1⟩4.** For every state $\omega$, with joint charge probabilities $p_{ij}$,
$$
 f_\omega(I)=S(\omega|_N)-S(\omega|_M)+\sum p_{ij}\log\frac{\mathcal Dd_i}{d_j},\quad
 f'_\omega(J)=S(\omega|_{M'})-S(\omega|_{N'})+\sum p_{ij}\log\frac{\mathcal Dd_j}{d_i}.
$$

**Proof.** The support projection $q$ of $\sigma$ in $N$ has $\omega(1-q)=0$, so the density of $\omega|_M$ is supported under that of $s$ and the relative entropy is finite. Insert $\log s_j=\bigoplus_i(\log\frac{d_j}{\mathcal Dd_i}+\log\sigma_i\otimes1)$ on the support. The terms with $\log\sigma_i$ add to $-S(\omega|_N)$. Exchange $i$ and $j$ for $f'$.

**⟨1⟩5.** For a vector state, $S(\omega|_M)=S(\omega|_{M'})$ and $S(\omega|_N)=S(\omega|_{N'})$.

**Proof.** On $K=\bigoplus_jV_j\otimes G_j$ write $\Omega=\sum_j\Omega_j$. The densities of $\omega$ on $B(V_j)$ and $B(G_j)$ are the two reductions of $|\Omega_j\rangle\langle\Omega_j|$. They have the same nonzero spectrum. Use $K=\bigoplus_iH_i\otimes W_i$ for the second equality.

**⟨1⟩6.** For every state $f_\omega(I)+f'_\omega(J)\le2\log\mathcal D$.

**Proof.** Purify $\omega$ by a vector $\Psi\in K\otimes R$ with $R$ finite-dimensional. Apply ⟨1⟩4–5 to $N\otimes1\subset M\otimes1$ and $M'\otimes B(R)\subset N'\otimes B(R)$, replacing each $G_j$ by $G_j\otimes R$. The multiplicities $L_{ij}$ and weights are unchanged, and the second expectation is $E'\otimes\mathrm{id}$. This gives equality to $2\log\mathcal D$ for the pair of purified relative entropies. The first is $f_\omega(I)$. Restriction from $N'\otimes B(R)$ to $N'$ does not increase relative entropy and carries $\psi\circ(E'\otimes\mathrm{id})$ to $\omega\circ E'$.

**⟨1⟩QED.** Adding ⟨1⟩4 and using ⟨1⟩5 gives (1). Replacing $S(\omega|_M)$ by $S(\omega|_{M'})$ in ⟨1⟩4 gives (2). Relative entropy is nonnegative, so (1) gives the bounds, and ⟨1⟩6 is the mixed statement.

**Why (F) appears.** If a simple is missing from a word of $J$, the sum in ⟨1⟩2 omits a positive term and the constant $\mathcal D$ is wrong. One-cell windows of a small site are outside the statement.

**Output PR51.2.** For every state $\omega$ let $\delta=\|\omega|_M-\omega\circ E\|$ be the norm distance on $M$. Then
$$
 \tfrac12\delta^2\le f_\omega(I)\le\big(\log\mathcal D+\tfrac12\big)\delta .                     \tag{4}
$$

**⟨1⟩1.** $x\le\mathcal D^2E(x)$ for every positive $x\in M$.

**Proof.** It suffices to take $x=|v\rangle\langle v|$ with $v=\sum_iv_i\in V_j$. Let $\rho_i$ be the reduction of $|v_i\rangle\langle v_i|$ to $H_i$. By (3), $E(x)$ acts on $V_j$ as $T=\bigoplus_i\frac{d_j}{\mathcal Dd_i}\rho_i\otimes1$, and $v$ is in its range. For a vector in the range of $T\ge0$ one has $|v\rangle\langle v|\le\langle v,T^{-1}v\rangle T$. Here
$$
 \langle v,T^{-1}v\rangle=\sum_i\frac{\mathcal Dd_i}{d_j}\operatorname{rank}\rho_i
 \le\sum_i\frac{\mathcal Dd_i}{d_j}L_{ij}=\mathcal D^2
$$
by ⟨1⟩2 of PR51.1.

**⟨1⟩2.** The lower bound holds.

**Proof.** Let $P\in M$ be the positive spectral projection of the difference of the densities $w-s$ of $\omega$ and $\omega\circ E$. With $a=\omega(P)$ and $b=\omega(E(P))$ one has $a-b=\delta/2$. Monotonicity under the measurement $\{P,1-P\}$ gives $f\ge a\log\frac ab+(1-a)\log\frac{1-a}{1-b}$. As a function of $b$ this minus $2(a-b)^2$ vanishes at $b=a$ and has derivative $(b-a)\big(\frac1{b(1-b)}-4\big)$, so it is nonnegative.

**⟨1⟩3.** The upper bound holds.

**Proof.** Put $e_r(w,s)=\operatorname{Tr}(w-rs)_+$. [Hirche and Tomamichel, Corollary 2.3, eq. (2.22), p. 7](https://arxiv.org/pdf/2306.12343#page=7) states
$$
 S(w\|s)=\int_1^\infty\Big(\frac{e_r(w,s)}r+\frac{e_r(s,w)}{r^2}\Big)dr .
$$
For $r\ge1$ both $e_r(w,s)$ and $e_r(s,w)$ are at most $\delta/2$. By ⟨1⟩1 applied under $\omega$, $w\le\mathcal D^2s$, so $e_r(w,s)=0$ for $r\ge\mathcal D^2$. Integrate.

**⟨1⟩QED.** Combine ⟨1⟩2 and ⟨1⟩3.

## 2. What is fixed before any dynamics is chosen

**Output PR51.3.** (a) Let $n$ be divisible by four, let the four arcs have equal length and satisfy (F), and let $\Omega$ be an eigenvector of the shift by $n/4$ cells. Then $f_\omega(I)=\log\mathcal D$ exactly.

(b) Let $\widetilde I_r\supseteq I_r$, $r=1,2$, be obtained by moving any of the four cuts into $J$. Assume (F) for both partitions. For every state $\omega$ on $B(K)$ one has $f_\omega(\widetilde I)\ge f_\omega(I)$.

**Proof of (a).**

**⟨1⟩1.** $\widehat S(I_1I_2)=\widehat S(J_1J_2)$.

**Proof.** The shift carries a word operator on an arc to the same word on the shifted arc, by A2.1. It therefore carries $N$ onto $M'$ and sends the pair of charges $(i_1,i_2)$ to the same pair on $(J_1,J_2)$, or to the exchanged pair on a cyclic relabelling. The weight $d_{i_1}d_{i_2}$ is symmetric. The state is invariant.

**⟨1⟩QED.** Insert ⟨1⟩1 in (2).

**Proof of (b).**

**⟨1⟩1.** It suffices to move the right end of $I_1$. Write $Z_1=QZ'$ with $\widetilde X_1=X_1Q$ and $\widetilde Z_1=Z'$, and denote the new objects by $\widetilde N,\widetilde M,\widetilde E$.

**Proof.** The set $(N,M,E)$ is determined by the arcs, the word operators and the weights $d_i,d_j$. These are unchanged by the recutting unitaries of A1.1–2, so either window can be put first with its right end exposed. A left end becomes a right end in the category with the reversed tensor product, which has the same morphisms and dimensions. On the unit puncture no half-braiding enters. Each intermediate partition satisfies (F), because its windows contain the original windows and its complementary words contain the final ones. Here a word $VQ$ contains every simple $a$ as soon as $V$ does. Take a simple $c\subset Q$ and a simple $b\subset a\bar c$, so that $a\subset b\,c\subset VQ$.

**⟨1⟩2.** There is an isomorphism $M\cong\bigoplus_{a\in\operatorname{Irr}\mathcal C}\operatorname{End}(X_1aX_2)$, $x\mapsto(y_a)$. Extend $y$ to a family $y_B\in\operatorname{End}(X_1BX_2)$ natural in $B\in\mathcal C$. Then $n_1\otimes n_2\in N$ is $y_B=n_1\otimes1_B\otimes n_2$, and
$$
 \tau_M(x)=\sum_ad_a\operatorname{Tr}_{X_1aX_2}(y_a).                   \tag{5}
$$

> **⟨2⟩1.** The block $V_{(a,b)}$ is $\operatorname{Hom}(1,X_1aX_2b)\cong\operatorname{Hom}(\bar b,X_1aX_2)$, and $\bigoplus_bB(V_{(a,b)})=\operatorname{End}(X_1aX_2)$.
>
> **Proof.** Use ⟨1⟩1 of PR51.1 and bending of $b$. An endomorphism is the list of its matrices on the multiplicity spaces of the simples $\bar b$.
>
> **⟨2⟩2.** Put $y_B=\sum_{a,\gamma}(1\otimes\gamma\otimes1)\,y_a\,(1\otimes\gamma^*\otimes1)$ over an orthonormal basis of isometries $\gamma:a\to B$. The result is independent of the basis and $y_{B'}(1\otimes\phi\otimes1)=(1\otimes\phi\otimes1)y_B$ for $\phi:B\to B'$. The action of $x$ on $f\in K$ is $(y_{Z_1}\otimes1_{Z_2})f$.
>
> **Proof.** For bases $\gamma,\gamma'$ of $B,B'$ the maps $\gamma'^*\phi\gamma$ are scalars on equal simples and zero otherwise. The last assertion is the definition of the block action.
>
> **⟨2⟩QED.** The categorical trace on $\operatorname{End}(X_1aX_2)$ weights the block of $\bar b$ by $d_b$. Multiply by $d_a$ and compare with $\tau_M$.

**⟨1⟩3.** Under $M\subset\widetilde M$ the element $x$ becomes the family $\widetilde y_c=y_{Qc}\in\operatorname{End}(X_1QcX_2)$.

**Proof.** Both act on $K$ by $y_{QZ'}\otimes1_{Z_2}$. Resolve $Z'$ by isometries $c\to Z'$ and use ⟨2⟩2 of ⟨1⟩2.

**⟨1⟩4.** For $x\in M$ and $m=m_1\otimes m_2$ with $m_1\in\operatorname{End}(X_1Q)$, $m_2\in\operatorname{End}(X_2)$,
$$
 \tau_{\widetilde M}(xm)=\tau_M\big(x\,(\operatorname{ptr}^R_Q(m_1)\otimes m_2)\big).            \tag{6}
$$

**Proof.** By (5) on $\widetilde M$, ⟨1⟩3 and ⟨2⟩2, then cyclicity of the trace, the left side is
$$
 \sum_{a}\operatorname{Tr}_{X_1aX_2}\Big(y_a\sum_{c,\gamma:a\to Qc}d_c\,(1\otimes\gamma^*\otimes1)(m_1\otimes1_c\otimes m_2)(1\otimes\gamma\otimes1)\Big).
$$
The mirror form of the fusion-trace lemma in [L3 §3](../tube-paths.md#3-proofs), with $W=W'=X_1$ and the traced object $Q$, evaluates the inner sum as $d_a\operatorname{ptr}^R_Q(m_1)\otimes1_a\otimes m_2$. Use (5).

**⟨1⟩5.** $\widetilde E(x)=E(x)$ for $x\in M$.

**Proof.** By (F), $\widetilde N\cong\operatorname{End}(X_1Q)\otimes\operatorname{End}(X_2)$, so $m\mapsto\operatorname{ptr}^R_Q(m_1)\otimes m_2$ extends to a linear map $\mathcal R:\widetilde N\to N$. For $m\in\widetilde N$, (6) and the defining property of $E$ give $\tau_{\widetilde M}(xm)=\tau_M(x\mathcal R(m))=\tau_M(E(x)\mathcal R(m))=\tau_{\widetilde M}(E(x)m)$. The element $E(x)$ lies in $N\subset\widetilde N$. The trace is faithful on $\widetilde N$, so $E(x)$ is the $\tau_{\widetilde M}$-preserving expectation of $x$.

**⟨1⟩QED.** By ⟨1⟩5 the restriction of $\omega\circ\widetilde E$ to $M$ is $\omega\circ E$. Relative entropy does not increase on restriction from $\widetilde M$ to $M$. Repeat for each cut by ⟨1⟩1.

**Consequence.** Let $n$ be divisible by four, let $I^{\rm q}$ be the pair of first and third quarters of the ring and let $U_{\rm q}$ be the shift by $n/4$ cells. Assume (F) for the four quarters and for the partition with windows $I$.

- (i) If $\omega$ is any state on $B(K)$ with $\omega\circ\operatorname{Ad}U_{\rm q}=\omega$, pure or mixed, and $I_1,I_2$ lie inside the first and third quarters, then $f_\omega(I)\le\log\mathcal D$.
- (ii) If $\omega$ is the **vector** state of an eigenvector of $U_{\rm q}$, then $f_\omega(I^{\rm q})=\log\mathcal D$, and $f_\omega(I)\ge\log\mathcal D$ when $I_1,I_2$ contain the first and third quarters.

**⟨1⟩1.** Assertion (ii) holds.

**Proof.** The equality is PR51.3(a). Apply PR51.3(b) with $I^{\rm q}$ as the smaller pair and $I$ as the larger pair.

**⟨1⟩2.** For $\omega$ as in (i) and the partition into quarters, $f_\omega(I^{\rm q})=f'_\omega$, with $f'_\omega$ taken on the two complementary quarters.

**Proof.** By A2.1, $\operatorname{Ad}U_{\rm q}$ exchanges $N$ with $M'$, hence $M$ with $N'$. It preserves ordinary block traces and carries the pair of charges of a block to the same pair, up to order. So it carries $\tau_M$ to $\tau_{N'}$, and $\operatorname{Ad}U_{\rm q}\circ E=E'\circ\operatorname{Ad}U_{\rm q}$ by uniqueness of the trace-preserving expectations of PR51.1 ⟨1⟩3. Relative entropy is invariant under this isomorphism and $\omega$ is invariant.

**⟨1⟩3.** Assertion (i) holds.

**Proof.** By ⟨1⟩2 and PR51.1 ⟨1⟩6, $2f_\omega(I^{\rm q})\le2\log\mathcal D$. Apply PR51.3(b) with $I$ as the smaller pair and $I^{\rm q}$ as the larger pair.

**⟨1⟩QED.** Steps 1 and 3 are the two assertions.

Assertion (ii) does not extend to invariant mixed states. The [referee's example](../reviews/reconstruction/charged-order.md#proposed-check-for-the-mixed-state-wording) is the normalised ordinary trace of the unit space for $\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$, $Y=1\oplus g$ and $n=8$, which has $f=0$ on every partition. The value on equal arcs calibrates the scale and is no evidence for a critical point.

## 3. The charges carried by an operation

Use the coupon maps $B_p(t)$ and the crossing conventions of [G1](puncture.md#1-cutting-the-commutant-at-two-gaps), with allowed segments $I_1,I_2$ and gaps $J_1,J_2$.

**Output PR51.4.** Every $x\in M$ is $\sum_{p\in\operatorname{Irr}Z(\mathcal C)}x_{(p)}$ with $x_{(p)}=\sum_iB_p(t_i)^*B_p(u_i)$, the coupons $t_i$ on $I_1$ and $u_i$ on $I_2$. The tensors $X_p^\pm$ of G1 have norms at most $C_{\mathcal C}\|x\|$, and the presentation cost is at most $e^{cn}\|x\|$. For any such presentation, $E(x)=x_{(1)}$.

**⟨1⟩1.** The presentation and bounds hold.

**Proof.** $M$ is the joint commutant of the two gap algebras. Apply G1 to $x/\|x\|$. Its constant does not depend on the four words.

**⟨1⟩2.** $x_{(1)}\in N$.

**Proof.** The crossing of the unit is trivial, so $B_1(t)^*B_1(u)=t^*u$ with $t\in\operatorname{End}(X_1)$ and $u\in\operatorname{End}(X_2)$.

**⟨1⟩3.** $\tau_M(x_{(p)}m)=0$ for $p\ne1$ and $m\in N$.

> **⟨2⟩1.** It suffices to prove $\sum_ad_a\operatorname{Tr}_{X_1aX_2}(y_a)=0$ for
> $$
>  y_a=(1_{X_1a}\otimes u)(e^p_{X_1a}\otimes1_{X_2})(t^*\otimes1_{aX_2}),\quad t^*:X_1\to Fp\,X_1,\quad u:Fp\,X_2\to X_2 .
> $$
>
> **Proof.** This is G1 (2) up to a phase, together with (5). Multiplication by $m_1\otimes m_2$ replaces $t^*$ by $t^*m_1$ and $u$ by $u(1\otimes m_2)$.
>
> **⟨2⟩2.** With $\alpha=\operatorname{ptr}^L_{X_1}(e^p_{X_1}t^*)\in\operatorname{Hom}(1,Fp)$ and $\beta=\operatorname{ptr}^R_{X_2}(u)\in\operatorname{Hom}(Fp,1)$,
> $$
>  \operatorname{Tr}_{X_1aX_2}(y_a)=\operatorname{Tr}_a\big((1_a\otimes\beta)e^p_a(\alpha\otimes1_a)\big).
> $$
>
> **Proof.** Expand $e^p_{X_1a}=(1_{X_1}\otimes e^p_a)(e^p_{X_1}\otimes1_a)$. Take the partial trace over $X_1$ on the left and over $X_2$ on the right by (P). The remaining maps do not touch those legs.
>
> **⟨2⟩QED.** In [L3.1](../tube-paths.md#2-results) take the seam and the word equal to the unit. The vectors $\big(\sqrt{d_a/\mathcal D}\,(1_a\otimes\beta)e^p_a(\alpha\otimes1_a)\big)_a$ for distinct simple $p$ are orthogonal in $\bigoplus_a\operatorname{End}(a)$. For $p=1$, $\alpha=\beta=1$ this is $(\sqrt{d_a/\mathcal D}\,1_a)_a$. Its inner product with the vector for $p\ne1$ is $\mathcal D^{-1}$ times the sum in ⟨2⟩1.

**⟨1⟩QED.** By ⟨1⟩2 and ⟨1⟩3, $\tau_M(xm)=\tau_M(x_{(1)}m)$ for all $m\in N$. Hence $E(x)=x_{(1)}$.

So $f$ measures exactly the vacuum visibility of exchanging a nontrivial central charge between the two windows.

## 4. Tests 1 and 2 remove charged order

**Inputs.** Use the rings, the common subtraction $D_n$ and the unit ground $\Omega_n$ of [PR1 §1](principle.md#1-the-underlying-data) on an unbounded size schedule. Assume the following parts of PR1 §2.

- From test 1, the uniform gap $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ on the **joint** space $K_n=\bigoplus_pK_{p,n}$ and the heat bound $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le Cs^{-p_0}$ for $0<s\le1$.
- Test 2, condition (I) on every fixed proper arc.

The energy bounds on generators, (II) and (III) are not used. No charged sector is assumed to survive the limit, so $H_p=0$ is allowed below for $p\ne1$. The imported statements are [M2](overlap.md#2-a-test-on-finite-chains), [V3 ⟨1⟩4](vacuum.md#3-what-to-measure-in-a-fusion-chain), [V4](vacuum.md#4-the-intrinsic-local-net), [A58.2](../spatial-lift.md#2-a-lift-to-the-real-line), [A54.2](../arc-fields.md#2-a-local-coupon-and-its-conjugate), [A57.1](../endpoint-exchange.md), [G1–G2](puncture.md) and [P1–P2](separation.md). V5 is not used. Write $f_n(I)$ for $f$ in the vector state $\Omega_n$.

**Output PR51.5.** For every $\ell,\eta>0$ there are $\epsilon>0$ and $n_0$ such that
$$
 f_n(I)\le\eta                                                          \tag{7}
$$
for all allowed $n\ge n_0$ and all partitions satisfying (F) whose windows have angular lengths at most $\epsilon$ and separation at least $\ell$ on both sides. By (1) for the vector state $\Omega_n$, $f_n(I)\ge2\log\mathcal D-\eta$ when instead the two gaps satisfy these bounds.

**⟨1⟩1.** If (7) fails there are $\ell,\eta>0$, points $o_1\ne o_2$ and sizes $n\to\infty$ with the following property. Let $W^k_r$ be the arc of radius $1/k$ about $o_r$, rounded outward to cells. For every sufficiently large fixed $k$, eventually $f_n(W^k)\ge\eta$ along these sizes.

Moreover there are a cut point $o_*$, closed arcs $Q_1,Q_2$ about $o_1,o_2$ and a closed arc $Q_2^+$ containing $Q_2$ in its interior, all **independent of $k$ and $n$**, with the following property. In the chart cut at $o_*$ the order is $Q_1$, then $Q_2^+$, with positive distances between $o_*$, $Q_1$ and $Q_2^+$. For all $k\ge k_0$ and $n\ge n_1$, with $k_0,n_1$ fixed, $W^k_r\subset Q_r$ for $r=1,2$.

**Proof.** For each $j$ choose a counterexample of size $n_j\ge j$ with windows of length at most $1/j$. Pass to a subsequence on which the windows converge to points $o_1,o_2$ at distance at least $\ell$. For fixed large $k$ they lie in $W^k_1,W^k_2$ eventually. The arcs of the larger partition have positive angular length, so they satisfy (F) at late sizes. Apply PR51.3(b). For the second assertion put $\rho=\ell/16$. Both arcs between $o_1$ and $o_2$ have length at least $16\rho$. Let $o_*$ be the midpoint of the one that precedes $o_1$, let $Q_r$ have radius $\rho$ about $o_r$ and let $Q_2^+$ have radius $2\rho$ about $o_2$. The distances from $o_*$ to $Q_1$ and $Q_2^+$ are at least $6\rho$ and that from $Q_1$ to $Q_2^+$ is at least $13\rho$. The rounded arc $W^k_r$ has radius at most $1/k+1/n\le\rho/2$ once $k,n\ge4/\rho$.

**⟨1⟩2.** Set $\delta_0=\eta/(\log\mathcal D+\frac12)$. For each such $k$ and late $n$ there is $x=x_{n,k}\in M_n(W^k)$ with $\|x\|\le2$, $E(x)=0$ and $\langle\Omega_n,x\Omega_n\rangle\ge\delta_0$.

**Proof.** By (4) the norm distance is at least $\delta_0$. Take a self-adjoint contraction $y\in M$ attaining it and put $x=y-E(y)$.

**⟨1⟩3.** On one further subsequence of sizes the following hold for all large integers $k$.

- The ordered comparison of V4 exists with the spatial motion of A58.2 used in [G2](puncture.md#2-operators-localised-at-a-point). Write $H_p$, $f_{p,l}$, $E_{p,l}$ for the limiting spaces, eigenbases and energies.
- For $p\ne1$ the compressed tensors $X_p^+$ of $x_{n,k}$, formed in the one chart cut at the cell boundary nearest $o_*$, converge weakly to bounded maps $Z_{p,k}:H_p\otimes H_1\to H_1\otimes H_p$ with $\|Z_{p,k}\|\le2C_{\mathcal C}$.

**Proof.** By M2, (I) at its fixed $b$ and the heat bound give the domination test (V) at $b$ on every proper arc. V4 gives the ordered comparison with finite multiplicities at every finite energy. A58.2 needs only this comparison and the A1–A2 shifts, and selects a further subsequence. The joint gap makes the line of $\Omega_n$ shift invariant. The second item uses PR51.4 and weak compactness, diagonally over $k$ and the finitely many $p$. The inner algebras are unchanged under further selections by V4 ⟨1⟩5, ⟨2⟩1. For every $s>0$ the heat bound at $\min(s/2,1)$ gives uniform tails of the heat at $s$ by the estimate in V4 ⟨1⟩1, including for $s<b$.

**⟨1⟩4.** For $p\ne1$, $Z_{p,k}\to0$ weakly as $k\to\infty$.

> **⟨2⟩1.** Every slice of $Z_{p,k}$ on its first leg is a bounded map $H_1\to H_p$ that intertwines $\mathcal A(K)$ for every arc $K$ whose closure is disjoint from $W^k_2$ and its limit.
>
> **Proof.** Before the limit such a slice is a combination of the maps $B_p(u_i)$, all with coupons on $W^k_2$, with norm bounded by that of the tensor times the slicing vectors. This bound does not involve the norms of the individual coupons. The slice intertwines the finite word algebra of $K$ exactly by A54.2 ⟨1⟩3–4, after recutting to the support $W^k_2$ of the coupons. Inner elements of $\mathcal A(K)$ have representatives converging strongly with adjoints on the physical inputs by V4 ⟨1⟩2. Pass to the weak limit of the slices with finite ordered slicing vectors, extend to all slicing vectors by boundedness, and use weak closure.
>
> **⟨2⟩2.** Every weak cluster point $Z$ of $Z_{p,k}$ as $k\to\infty$ has all first-leg slices in $\mathcal L_{o_2}(1,p)$.
>
> **Proof.** An arc whose closure avoids $o_2$ is disjoint from $W^k_2$ with clearance for large $k$. Apply ⟨2⟩1 and take limits of bounded slices.
>
> **⟨2⟩QED.** G2 gives $\mathcal L_{o_2}(1,p)=0$, by the following check of its inputs. Vanishing of every slice gives $Z=0$. The maps are uniformly bounded on separable spaces, so the whole sequence tends to zero weakly.
>
>> **⟨3⟩1.** G2 ⟨1⟩1 applies. A map in $\mathcal L_{o_2}(1,p)$ has endpoint representatives in arbitrarily small neighbourhoods of $o_2$ with one common conjugate.
>>
>> **Proof.** It uses V4 ⟨1⟩3 for the representatives and V4 ⟨1⟩5 for the simultaneous families, their conjugates and their uniqueness. Both are part of ⟨1⟩3.
>>
>> **⟨3⟩2.** G2 ⟨1⟩2, the exchange identity under small displacements in space and time, applies.
>>
>> **Proof.** It uses the spatial motion of A58.2 from ⟨1⟩3, normalised to fix $\Omega$, propagation by V3 ⟨1⟩4 for the fixed finite-range interaction, the conjugate extension in A54.2 ⟨1⟩4 and the exchange A57.1. The calculation it takes from [A82.1 ⟨1⟩2](../line-arrows.md#1-no-bounded-vacuum-transitions-at-a-point) is applied on the whole joint comparison, so the component projection of A82.1 and the hypotheses attached to it do not enter.
>>
>> **⟨3⟩3.** G2 ⟨1⟩3 and its QED apply.
>>
>> **Proof.** Step 3 there uses the list of joint energy and spatial modes with finite energy multiplicities, positivity of the energy and a Fourier test on the identity of ⟨3⟩2. Its QED uses the joint gap of test 1, which leaves $\mathbb C\Omega$ as the only zero-energy line, and separation of the vacuum for the local square, which is V4 ⟨1⟩2.
>>
>> **⟨3⟩QED.** These are all the steps of G2. The header of G2 cites V3–V5, because the gap is introduced with V5. No conclusion of V5 is used here. In particular no step needs $H_p\ne0$, a unitary endpoint, fusion of the surviving labels or an upper bound on lowest energies.

**⟨1⟩5.** There are $s_0,\kappa>0$ independent of $k$ such that for $0<s<s_0$ and every large $k$
$$
 \limsup_n\langle\Omega_n,x_{n,k}\Omega_n\rangle
 \le\kappa s+\sum_{p\ne1}\Big|\sum_le^{-sE_{p,l}}\langle\Omega\otimes f_{p,l},Z_{p,k}(f_{p,l}\otimes\Omega)\rangle\Big| .                                             \tag{8}
$$

> **⟨2⟩1.** $x_{n,k}=\sum_{p\ne1}x_{(p)}$.
>
> **Proof.** PR51.4 gives $x_{(1)}=E(x_{n,k})=0$.
>
> **⟨2⟩2.** For each $p\ne1$ the function $F_n(z)=\sum_i\langle\Omega_n,B_p(t_i)^*e^{izD_{p,n}}B_p(u_i)\Omega_n\rangle$ satisfies $\limsup_n|F_n(0)-F_n(is)|\le\kappa_ps$ for $0<s<s_0$, uniformly in $k$.
>
> **Proof.** Apply P1–P2 in the charged case of P2 (3), with both exterior eigenvectors equal to $\Omega_n$ at energy zero.
>
>> **⟨3⟩1.** The geometric data of P2 can be fixed independently of $k\ge k_0$. These are the chart, the propagation collar and the propagation distance.
>>
>> **Proof.** Use the chart of ⟨1⟩3 cut next to $o_*$ and the collar $Q_2^+$ of ⟨1⟩1. The left operations lie in $Q_1$ and the right operations in $Q_2$, for every such $k$. At late sizes the right supports, enlarged by one interaction on either side, stay at distance at least $\rho$ from the complement of $Q_2^+$. The collar stays at positive distance from the cut and from $Q_1$. The arcs $Q_1,Q_2$ are at distance at least $\ell/2$. Shrinking the windows only shrinks the supports inside these fixed arcs.
>>
>> **⟨3⟩2.** There is $r>0$ independent of $k$ such that the $C^1$ hypothesis of P1 holds on $[-r,r]$ for each fixed $k\ge k_0$.
>>
>> **Proof.** The cost of the presentation is at most $2e^{cn}$ by PR51.4, and the constant $c$ does not depend on the four words. Fix $a>c$. The cost is at most $e^{an}$ at late sizes. In P2 ⟨1⟩1 the exponential weight is chosen first and then $r$, using only $a$, the distance of ⟨3⟩1 and the norm, range and overlap bounds of the fixed interaction. P2 ⟨1⟩3 gives the first derivative on the same interval. The size from which the errors are small may depend on $k$.
>>
>> **⟨3⟩QED.** The tensors $X_p^\pm$ have norm at most $2C_{\mathcal C}$ by PR51.4 and $\|x_{n,k}\|\le2$. No bound on individual coupons is needed. The heat bound of test 1 on the joint space gives (H) on the intermediate spaces $p,\bar p$. P1 then gives the estimate with $s_0\le r/8$ and a constant $\kappa_p$ depending only on $r$, $C_{\mathcal C}$ and the heat constants, for the upper limit in $n$ at each fixed $k$.
>
> **⟨2⟩QED.** At $z=0$ the functions add to $\langle\Omega_n,x_{n,k}\Omega_n\rangle$. At $z=is$ with $s$ fixed, $F_n(is)$ is the heat-weighted sum of entries of $X_p^+$. The heat tails at $s$ are uniform by ⟨1⟩3, so it converges to the inner sum in (8), as in P1 ⟨1⟩QED. An absent label contributes zero. Sum over the finitely many $p$.

**⟨1⟩6.** The right side of (8) tends to zero when first $k\to\infty$ and then $s\downarrow0$.

**Proof.** For fixed $s$ the inner terms are bounded by $2C_{\mathcal C}e^{-sE_{p,l}}$, which is summable, and tend to zero by ⟨1⟩4. This leaves $\kappa s$.

**⟨1⟩QED.** By ⟨1⟩2 the left side of (8) is at least $\delta_0>0$ for every large $k$, contradicting ⟨1⟩6. This proves (7). For the last sentence, $f'(J)$ is the number $f$ for the partition with windows $J_1,J_2$ after recutting, since $N'$ and $M'$ are the algebras $M$ and $N$ of that partition. Use (1).

**Order of limits.** The size tends to infinity at fixed windows, then the windows shrink, then the intermediate heat is removed from an estimate. The uniform form (7) follows from monotonicity and does not require a rate. No rate is claimed.

## 5. What this number sees and what it misses

**Output PR51.6 (a product vacuum).** Let $\mathcal C$ be nontrivial, let $Y$ contain the unit and generate, let $e\in\operatorname{End}(Y)$ project onto one unit summand with isometry $\iota:1\to Y$, and take $h=1-e$. Then

- test 2 holds on every proper arc, test 3 holds, test 4 holds for every speed, and so does the heat bound of test 1;
- $f_n(I)=\log\mathcal D$ for **every** partition satisfying (F);
- the joint gap of test 1 fails, because some puncture $p\ne1$ has energy exactly zero.

**⟨1⟩1.** $K_{p,n}$ is the orthogonal sum over subsets $S$ of cells of $\operatorname{Hom}(Fp,Y_0^{|S|})$, where $Y=1\oplus Y_0$, and $D_n=n|S|$ there. With $R=\sum_p\dim\operatorname{Hom}(Fp,1)$ there are constants $c_0,c$ with
$$
 R\le\operatorname{Tr}_{K_n}e^{-sD_n}\le R+c_0\sum_{m\ge1}\binom nm c^me^{-snm} .
$$

**Proof.** Expand each cell. The bond is diagonal, its ground energy on the unit puncture is zero, and shifts preserve the description by A1. Dimensions of $\operatorname{Hom}(Fp,Y_0^m)$ grow at most exponentially in $m$.

**⟨1⟩2.** The heat bound holds with $p_0=1$, and for fixed $b>0$ the normalised heat tends in norm to the normalised projection onto $S=\emptyset$.

**Proof.** The sum in ⟨1⟩1 is at most $c_0(\exp(cne^{-sn})-1)$, and $ne^{-sn}\le1/(es)$. For fixed $s=b$ it tends to zero.

**⟨1⟩3.** Test 2 holds.

**Proof.** A vector with $S=\emptyset$ is $\iota^{\otimes n}g$ with $g\in\operatorname{Hom}(Fp,1)$, and is fixed by the shift because the crossing with the unit is trivial. On a word algebra $\operatorname{End}(Y^m)$ every such unit vector gives the same state, whose density $S_{n,J}$ is the rank-one projection onto $\iota^{\otimes m}$ in the unit block. Call that vector $v$. By ⟨1⟩2, $\langle v,R_{n,J}v\rangle\to1$. Since $0\le R_{n,J}\le1$, $\operatorname{Tr}(R_{n,J}^{1-t}S_{n,J}^t)=\langle v,R_{n,J}^{1-t}v\rangle\ge\langle v,R_{n,J}v\rangle$.

**⟨1⟩4.** Tests 3 and 4 hold.

**Proof.** $E_{m,n}$ is diagonal with modulus at most $n|S|=D_n$, and it annihilates $\Omega_n=\iota^{\otimes n}$.

**⟨1⟩5.** $f_n(I)=\log\mathcal D$.

**Proof.** All four arcs have unit charge with probability one, and the restricted states on $N$ and $M'$ are pure. Both terms $\widehat S$ in (2) vanish.

**⟨1⟩6.** Some $p\ne1$ has $\min\operatorname{spec}D_n|_{K_{p,n}}=0$ for every $n$.

**Proof.** By L3.1 with unit seam and unit word, $\sum_p\dim\operatorname{Hom}(Fp,1)^2=|\operatorname{Irr}\mathcal C|>1$. The unit contributes one. Any other $p$ with a nonzero term has the zero vectors of ⟨1⟩3.

**⟨1⟩QED.** Steps 2–6 are the assertions.

Theorem PR51.5 therefore fails if its joint gap is dropped, even with every other part of its hypotheses and tests 3–4 in place. For Fibonacci the zero label $\tau\boxtimes\bar\tau$ generates the centre, so the upper energy bound on generators does not exclude this vacuum either. The gap against **nonunit** punctures does.

**Output PR51.7 (dependence on the vacuum alone).** Let $v:Y'\to Y$ be an isometry in $\mathcal C$, let $\Omega'\in\operatorname{Hom}(1,Y'^n)$ be a unit vector and $\Omega=v^{\otimes n}\Omega'$. For a partition satisfying (F) with both sites, $f_\Omega(I)=f_{\Omega'}(I)$.

**⟨1⟩1.** The charge probabilities and the nonzero spectra of the block densities on $N$ agree for the two vectors, and likewise on $M'$.

**Proof.** Composition with powers of $v$ embeds each multiplicity space $\operatorname{Hom}(a,Y'^m)$ isometrically in $\operatorname{Hom}(a,Y^m)$, with the same label $a$. The state of $\Omega$ on a block is the image of that of $\Omega'$ under this isometry.

**⟨1⟩QED.** Insert ⟨1⟩1 in (2).

**Output PR51.8 (the hidden component of PR15).** In the [X1 example](coexistence.md) the unit vacuum satisfies (7), although (I) fails on every proper arc.

**⟨1⟩1.** The single Fibonacci layer with $Y'=\tau\tau$ satisfies the inputs of PR51.5 on its even sizes.

**Proof.** [F-A](families.md) with one layer gives the finite sign, the two cylinder ratios and test (S), under its stated inputs. [PR1 §4, steps 1–2](principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) give test 1 and (I).

**⟨1⟩2.** At late sizes the unit ground of X1 is $v^{\otimes n}\Omega'_n$, where $\Omega'_n$ is the ground of that layer and $v:\tau\tau\to(1\oplus\tau)^{\otimes2}$ is the summand inclusion.

**Proof.** This is X1 step 4.

**⟨1⟩QED.** Apply PR51.5 to the layer and PR51.7. The failure of (I) is part of X1.

| | product vacuum, PR51.6 | hidden component, PR15 | two speeds, [PR14](families.md) |
|---|---|---|---|
| test 1, joint gap | fails | holds | holds |
| test 2, (I) on every proper arc | holds | fails | holds |
| test 4, one speed | holds | holds | fails |
| $f\to0$ on shrinking windows | fails | holds | holds |

In the last column PR51.5 applies through F-A and the same two steps of PR1 §4, on all sufficiently large even sizes. So $f\to0$ is necessary for PR1. It is not sufficient and does not replace (I) or (III).

**The comparison with thermal preparation.** Test (I) and the small-window test of [PR11](windows.md) compare two states, thermal and vacuum, on the **same** word algebra of one arc. The number $f$ uses one state. It compares that state with its average on operators in $M$ that need not belong to $N$. These operators join two arcs and carry a charge through the gap. Agreement of the thermal and vacuum states on every single arc leaves their expectation undetermined, as PR51.6 shows. Conversely a bounded-energy state that no local operation can prepare does not affect any vacuum expectation, as PR51.8 shows. The word algebra of a single arc does carry charge projections, so (I) already tests more than an energy or height expectation.

## 6. Open claims and the next test

None of the following is used above.

- **A converse.** Suppose the spaces and stress actions of [PR47.1](neutral-pair.md#1-comparing-the-unit-vacuum-with-a-charged-zero) are available and some $p\ne1$ has a limiting zero-energy vector $\xi$. That proposed result supplies, in each open arc, an isometric endpoint taking the vacuum to $\xi$. The operator $U_{(1)}^*U_{(2)}$ for two windows then has vacuum value one and $E$-image zero. By (4), $f$ would stay bounded below at all small windows. Under those inputs $f\to0$ would be **equivalent** to the absence of a charged zero. What remains is to choose representatives with norm bounds tending to one and to obtain the review of PR47.
- **The limit at fixed windows.** The limit of $f_n(I)$ should be the relative entropy of the vacuum for $\mathcal A(J)'$ and the minimal expectation onto $\mathcal A(I)$, whose index is $\mathcal D^2$ by [PR8 D3](inclusion.md). Lower semicontinuity gives one inequality once the finite expectations are shown to converge. The other needs control of the relative entropy on operators crossing the cuts. This is not proved here.
- **Discrete values.** For a vacuum with charged zeros the small-window limit may be the logarithm of the dimension of a connected commutative separable algebra in $Z(\mathcal C)$. The product vacuum gives $\log\mathcal D$, the value for the algebra induced from the unit. If the other possible values were excluded by a classification, one strict inequality $f_n(I)<\log m$ at a single fixed window, with $m$ the smallest dimension of a nontrivial algebra, would suffice. Mixtures of vacua must be excluded first. This is a conjecture.
- **Use for PR0.** A proposed bond rule should be asked for a bound $f_n(I)\le\log\mathcal D-c$ at one fixed pair of windows inside opposite quarters. The bound $\log\mathcal D$ itself is free for every state invariant under the quarter shift, by the consequence of PR51.3. Any strict uniform gain is dynamical and excludes the product vacuum. It proves neither a joint gap nor (7).

**Scope.** The finite statements hold for every unitary fusion category, site and unit vector under (F), with the shift hypotheses stated in PR51.3(a) and its consequence. The vanishing theorem inherits the imported inputs listed in §4 from PR2, PR3, PR5 and PR6 and has no rate. It uses the full joint gap. It makes no statement about PR0, the stress, the speed, or any example beyond those named. No numerics were run.
