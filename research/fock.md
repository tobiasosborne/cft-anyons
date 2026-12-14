# A Fock-like kinematics for every unitary fusion category

*Working study, 14 December 2026. Drafted by Opus 5.5 from an argument of the coordinator and the Astra prover. Refereed independently by Sonnet 5.5, see [reviews/fock.md](reviews/fock.md). **K6**, **K7** and **K7′** are accepted under the stated hypotheses. Statements marked **(open)** are not claimed.*

**Question.** What is the simplest natural UV kinematics that a unitary fusion category $\mathcal C$ gives on an interval, and does it admit unital local refinement maps on the observables, which [kinematics.md](kinematics.md) (Theorem B) rules out for non-integral $\mathcal C$ under its charge condition (Q)?

**Answer in brief.** One copy of each simple per cell gives, for every $\mathcal C$, Hilbert spaces whose refinement isometries are exactly coherent for arbitrary partitions, with limit an ordered labelled $L^2$ space (K6). If the site object carries a unitary half-braiding that is trivial on the empty slot, the isometries extend to unital local embeddings of the block algebras along a binary tree, independent of the order of splits (K7). The limit algebras are simple AF (K7′). Interval charge is not preserved, so (Q) fails. The embeddings depend on the tree (§5).

## 1. Setting and the site object

Let $\mathcal C$ be a unitary fusion category with finite set $\mathrm{Irr}$ of chosen simple representatives, unit $1\in\mathrm{Irr}$ and fusion numbers $N_{xy}^w$. We take $\mathcal C$ strict, so associators and unitors are suppressed. This is the unitary strictification used in [coherence.md](coherence.md), not located to a page there. The site object is
$$X=\bigoplus_{a\in\mathrm{Irr}}a,\qquad i_a\colon a\to X\ \text{isometries},\qquad \textstyle\sum_a i_ai_a^*=1_X,\qquad i_0:=i_1 .$$
*Choice of object.* Full support means that every simple, the unit included, occurs in $X$. Among full-support objects $\bigoplus_am_aa$ the Frobenius–Perron dimension $\sum_am_ad_a$ is minimal exactly when all $m_a=1$. Then each $\mathrm{Hom}(a,X)$ is one-dimensional. This is a modelling choice. It does not single out a Hamiltonian.

## 2. Cells, charges and refinement

Fix $[0,L]$, a finite partition $P$ into intervals (cells) and a total charge $z\in\mathrm{Irr}$. Put
$$\mathcal H_{P,z}=\mathrm{Hom}\Big(z,\bigotimes_{I\in P}X\Big),\qquad \langle f,g\rangle 1_z=f^*g,$$
with the cells in increasing order. Decomposing each factor gives the orthogonal sum $\mathcal H_{P,z}=\bigoplus_{(a_I)}\mathrm{Hom}(z,\bigotimes_Ia_I)$. Let $I_1<\dots<I_p$ be the cells with $a_{I_i}\neq1$ and $a_i=a_{I_i}$. The unitors identify the summand with $\mathrm{Hom}(z,a_1\otimes\dots\otimes a_p)$.

**Refinement isometry.** If $P'$ refines $P$, let $V_I\colon X\to\bigotimes_{J\in P',\,J\subset I}X$ be the morphism of $\mathcal C$ with
$$V_Ii_0=i_0^{\otimes},\qquad V_Ii_a=\sum_{J\subset I}\sqrt{|J|/|I|}\;\big(i_0\otimes\cdots\otimes\underset{J}{i_a}\otimes\cdots\otimes i_0\big)\quad(a\ne1),$$
and put $V_{P'P}=\bigotimes_{I\in P}V_I$, acting by $f\mapsto V_{P'P}f$. Distinct terms land in orthogonal summands because $i_0^*i_a=0$ for $a\ne1$, and $\sum_{J\subset I}|J|/|I|=1$. Hence $V_I^*V_I=1_X$. The map sends vacuum to vacuum and preserves the number of non-empty cells. A label $a$ in $I$ lands in $J\subset I$ with probability $|J|/|I|$, independently for distinct anyons.

**Lemma 1 (amplitudes).** Suppose a label $a\ne1$ in $I$ is sent to $J\subset I$ with amplitude $c(J,I)\ge0$ that depends only on $(|J|,|I|)$, and that $\sum_{J\in Q}c(J,I)^2=1$ for every finite subdivision $Q$ of $I$. Then $c(J,I)=\sqrt{|J|/|I|}$ for every label.

*Proof.* Fix $|I|=\ell$ and put $g(t)=c(J,I)^2$ for $|J|=t$. The subdivisions $\{s,t,\ell-s-t\}$ and $\{s+t,\ell-s-t\}$ give $g(s+t)=g(s)+g(t)$ whenever $s,t>0$ and $s+t<\ell$. A non-negative additive function on $(0,\ell)$ is monotone, and a monotone additive function is linear, as one sees by comparing with rational multiples. So $g(t)=\kappa t$. The subdivision $\{t,\ell-t\}$ gives $\kappa\ell=1$. $\square$

This is a normalisation inside an ansatz and not a classification of coherent systems. Positivity removes phases. Coherence is then automatic, since $\sqrt{|K|/|J|}\sqrt{|J|/|I|}=\sqrt{|K|/|I|}$.

## 3. K6: the kinematical limit

Let $\Delta_p=\{0<x_1<\dots<x_p<L\}$ and
$$\mathcal H_z=\bigoplus_{p\ge0}\ \bigoplus_{a_1,\dots,a_p\ne1}L^2(\Delta_p)\otimes\mathrm{Hom}(z,a_1\otimes\cdots\otimes a_p),$$
where $p=0$ contributes $\mathrm{Hom}(z,1)$, nonzero only for $z=1$. On the summand of $\mathcal H_{P,z}$ with occupied cells $I_1<\dots<I_p$, labels $a_i$ and $v\in\mathrm{Hom}(z,a_1\cdots a_p)$ define
$$J_P(v)=\prod_{i=1}^p|I_i|^{-1/2}\,\mathbf 1_{I_1\times\cdots\times I_p}\otimes v .$$

**Theorem K6.** For every unitary fusion category $\mathcal C$ and every $z$ the following hold.

1. $J_P$ is an isometry.
2. $J_{P'}V_{P'P}=J_P$ whenever $P'$ refines $P$. Hence $V_{P''P'}V_{P'P}=V_{P''P}$ for arbitrary partitions.
3. $\bigcup_PJ_P\mathcal H_{P,z}$ is dense in $\mathcal H_z$.

So the inductive limit of $(\mathcal H_{P,z},V)$ over all finite interval partitions is unitarily $\mathcal H_z$.

*Proof.* (1) Two summands of $\mathcal H_{P,z}$ differ in $p$, in the ordered label sequence, or in the tuple of occupied cells. In the first two cases the images lie in different summands. In the last case some $I_i\ne I_i'$ are disjoint, so the rectangles are disjoint. Each image vector has norm $\|v\|$, since $\prod|I_i|^{-1}\cdot\prod|I_i|=1$. No factorial appears because positions are ordered and never symmetrised.

(2) $V_{P'P}$ sends the summand $(I_i,a_i,v)$ to $\sum_{J_i\subset I_i}\prod_i\sqrt{|J_i|/|I_i|}\,(J_i,a_i,v)$ with the same $v$, since inserting $i_0$ slots does not change the unitor identification. Applying $J_{P'}$ gives $\prod_i|I_i|^{-1/2}\sum\mathbf 1_{J_1\times\cdots\times J_p}\otimes v=J_P(v)$. The composition law follows because $J_{P''}$ is injective.

(3) The union is a subspace, since the system is directed. Take $f\in C_c(\Delta_p)$ and let $\delta>0$ bound from below the gaps $x_{i+1}-x_i$ on its support. For a partition of mesh $h<\delta$ let $E_Pf$ be the average of $f$ over the boxes $I_{j_1}\times\cdots\times I_{j_p}$. A box with $j_i=j_{i+1}$ has $x_{i+1}-x_i<h<\delta$ throughout, so $f$ vanishes there, and a box with $j_i>j_{i+1}$ lies outside $\Delta_p$. So $E_Pf$ is supported on boxes with distinct increasing cells and lies in the range of $J_P$. By uniform continuity $E_Pf\to f$ in $L^2$ as $h\to0$, and the same holds along any sequence of partitions with mesh tending to zero. Finally $C_c(\Delta_p)\otimes\mathrm{Hom}$ is dense. $\square$

**Remarks.**

- *Labels and multiplicities.* The proof uses only the orthogonal splitting $X=1\oplus X'$ with $X'=\bigoplus_{a\ne1}a$. For any object $1\oplus X'$ the same statement holds with $\mathrm{Hom}(z,X'^{\otimes p})$ in place of the sum over labels.
- *Number sectors.* All $p$ are kept and $V$ preserves $p$. The algebra $\mathrm{End}(X^{\otimes2})$ contains operators that change $p$, for instance $(i_a\otimes i_{\bar a})\,\mathrm{coev}_a\,(i_0\otimes i_0)^*$, which creates a pair, and morphisms $a\otimes b\to c\otimes1$ for $N_{ab}^c>0$.
- *Charge sectors $z\ne1$.* The algebra $\mathrm{End}(X^{\otimes N})$ of the whole chain acts on $\mathcal H_{P,z}$ only through its block $w=z$, so the faithful action needs all $z$. A proper sub-block already acts faithfully on $\mathcal H_{P,1}$, because the complement contains $\bar w$ for every $w$. Whether $z\ne1$ is physical is **(open)**.
- *Reference vector.* The all-empty vector $\Omega_P$ satisfies $V\Omega_P=\Omega_{P'}$ and maps to $1\in\mathrm{Hom}(1,1)$. It is a product reference vector. It is **not** proposed as a CFT vacuum and nothing is claimed about a GNS representation.
- *Covariance.* Nothing is claimed about translation covariance or continuum locality.

## 4. K7: unital local refinement maps

The corner map $T\mapsto VTV^*$ is not unital. To obtain a unital map the second factor of a split cell is treated as a **detail** site, and the coarse operator acts on the coarse charges with the details pushed aside.

**(H) Half-braiding.** A unitary natural isomorphism $e_Y\colon X\otimes Y\to Y\otimes X$ for $Y\in\mathcal C$ with
$$e_{Y\otimes Y'}=(1_Y\otimes e_{Y'})(e_Y\otimes 1_{Y'}),\qquad e_Y(i_0\otimes1_Y)=1_Y\otimes i_0 .$$
Equivalently $(X,e)$ lies in the Drinfeld centre $Z(\mathcal C)$ and $i_0$ is a morphism from the unit of $Z(\mathcal C)$. If $\mathcal C$ is unitarily braided, then $e=c_{X,-}$ and $e=c_{-,X}^{-1}$ both satisfy (H). A braiding is **not** required. The proofs below use only multiplicativity, naturality in the passed-over object $Y$ for arbitrary morphisms of $\mathcal C$, and the unit condition for item 5 alone. No symmetry of $e$, no relation to a braiding of other objects and no centrality of $W$ is used. For non-braided $\mathcal C$ the existence of such a lift is not asserted. It asks that $X'$ lift to $Z(\mathcal C)$.

**Rotation.** Fix a binary tree of subdivisions of $[0,L]$. When a cell of length $\ell$ splits into children of lengths $\ell_L,\ell_R$ put $\lambda=\sqrt{\ell_L/\ell}$ and $\mu=\sqrt{\ell_R/\ell}$. With $\iota_{a1}=i_a\otimes i_0$ and $\iota_{1a}=i_0\otimes i_a$ define a unitary $W\in\mathrm{End}(X\otimes X)$ by
$$W\iota_{a1}=\lambda\,\iota_{a1}+\mu\,\iota_{1a},\qquad W\iota_{1a}=-\mu\,\iota_{a1}+\lambda\,\iota_{1a}\qquad(a\ne1),$$
and by the identity on $1\otimes1$ and on every $b\otimes c$ with $b,c\ne1$. Then $W(1_X\otimes i_0)=V$. The first factor is the scaling site and the second is the detail $D\cong X$.

**Splits.** A *block* is a contiguous word $B$ of cells of a tree partition, with $X^B=\bigotimes_{x\in B}X_x$. For $S=\{s_1<\dots<s_r\}\subset B$ let $B_S$ be the block with each $s\in S$ replaced by its two children. Put $D_s=X$ for $s\in S$ and $D_x=1$ otherwise. Let $U_S\colon\bigotimes_{x\in B}(X_x\otimes D_x)\to X^B\otimes D_{s_1}\otimes\cdots\otimes D_{s_r}$ move $D_{s_r}$ to the right end by $e$, then $D_{s_{r-1}}$ to its left, and so on, so each detail crosses only the scaling sites to its right. Let $W_S=\bigotimes_{s\in S}W_s$ with $W=1$ on unsplit sites. Define
$$\alpha_S(T)=W_S\,U_S^*\,(T\otimes1_D)\,U_S\,W_S^*,\qquad T\in\mathrm{End}(X^B).$$
For $S=\{s\}$ write $\alpha_s$, so $\alpha_s(T)=W_s(1\otimes e_R)^*(T\otimes1_D)(1\otimes e_R)W_s^*$ with $R=\bigotimes_{x>s}X_x$.

**Theorem K7.** Assume (H).

1. $\alpha_S\colon\mathrm{End}(X^B)\to\mathrm{End}(X^{B_S})$ is a unital injective $*$-homomorphism.
2. *Locality.* If $B=B_1B_2B_3$ and $T\in\mathrm{End}(X^{B_2})$ then $\alpha_S(1\otimes T\otimes1)=1\otimes\alpha_{S\cap B_2}(T)\otimes1$. In particular $\alpha_S(T_1\otimes T_2)=\alpha_{S\cap B_1}(T_1)\otimes\alpha_{S\cap B_2}(T_2)$ for $B=B_1B_2$, so all tensorators of the family are identities, and images of disjoint sub-blocks commute.
3. *Left-to-right form.* $\alpha_S=\alpha_{s_r}\circ\cdots\circ\alpha_{s_1}$, where $\alpha_{s_j}$ acts on the block already split at $s_1,\dots,s_{j-1}$.
4. *Order independence.* For distinct cells $c,c'$ of a block, $\alpha_{c'}\alpha_c=\alpha_c\alpha_{c'}$. Hence every enumeration of $S$ gives $\alpha_S$. For tree partitions $P\le P'\le P''$ the composite $\alpha_{P'P}$ along any chain of single splits is the same, $\alpha_{PP}=\mathrm{id}$ and $\alpha_{P''P'}\alpha_{P'P}=\alpha_{P''P}$.
5. *Intertwining.* $\alpha_S(T)V_S=V_ST$, with $V_S$ the isometry of §2 for the splits $S$. Hence $V_S^*\alpha_S(T)V_S=T$, so the corner map is the compression of $\alpha_S$. By item 4 and K6 (2), $\alpha_{P'P}(T)V_{P'P}=V_{P'P}T$ for tree partitions $P\le P'$.

*Proof.* (1) $\alpha_S$ is conjugation of $T\otimes1$ by a unitary of $\mathcal C$.

(3) Put $S''=S\setminus\{s_r\}$ and $R$ the sites right of $s_r$, which carry no split. By definition $U_S=(U_{S''}\otimes1_{D_{s_r}})(1\otimes e_R)$, since $D_{s_r}$ is moved first and the other details never cross it. The map $W_{S''}$ acts to the left of $e_R$ and commutes with it. Substituting $\alpha_{S''}(T)\otimes1_{D_{s_r}}$ into $\alpha_{s_r}$ gives $\alpha_S(T)$. Induct on $r$.

(2) By (3) it suffices to take $S=\{s\}$, and three cases arise. If $s\in B_3$ then $T$ lies to the left of $e_R$ and $W_s$, so $\alpha_s(1\otimes T\otimes1)=1\otimes T\otimes1$. If $s\in B_1$ put $T'=1\otimes T\otimes1$. It acts on $R$ as a morphism of $\mathcal C$, so naturality of $e$ in $Y=R$ gives $(1\otimes e_R)^*(T'\otimes1_D)(1\otimes e_R)=T'$ on $X_sD_sR$, and $W_s$ commutes with it. If $s\in B_2$ write $R=R_2R_3$ with $R_3$ the part in $B_3$. By multiplicativity $e_R=(1_{R_2}\otimes e_{R_3})(e_{R_2}\otimes1_{R_3})$. The factor $e_{R_3}$ commutes with $T\otimes1$ by interchange, and what remains is $\alpha_s$ on $B_2$. For several splits compose by (3). The multiplicativity statement follows from $T_1\otimes T_2=(T_1\otimes1)(1\otimes T_2)$, and commutation of disjoint images is the interchange law.

(5) By (H), $U_S\bigotimes_x(1\otimes i_0)=1\otimes i_0^{\otimes r}$, since each detail is carried across $Y$ by $e_Y(i_0\otimes1_Y)=1_Y\otimes i_0$. Also $W_S\bigotimes_x(1\otimes i_0)=V_S$. Hence
$$\alpha_S(T)V_S=W_SU_S^*(T\otimes1)(1\otimes i_0^{\otimes r})=W_SU_S^*(1\otimes i_0^{\otimes r})T=V_ST.$$

(4) Let $c<c'$ be cells, $P$ the block between them and $Q$ the block to the right of $c'$. Left spectators play no role. Write $e^{(c)}_Y$ for $e_Y$ with $D_c$ as the passing strand. By (3) the composite $\alpha_{c'}\alpha_c$ is $\alpha_{\{c,c'\}}$, so
$$\alpha_{c'}\alpha_c(T)=W_cW_{c'}\,U^*(T\otimes1)U\,W_{c'}^*W_c^*,\qquad U=e^{(c)}_{PX_{c'}Q}\,e^{(c')}_Q.$$
In the other order the cell $c'$ is split first, and then $c$ crosses the block $Y=P\,X_{c'}D_{c'}\,Q$. Since $1_P\otimes W_{c'}\otimes1_Q$ is a morphism $Y\to Y$ of $\mathcal C$, naturality of $e_Y$ in $Y$ moves it outside the crossing. This gives
$$\alpha_c\alpha_{c'}(T)=W_cW_{c'}\,\tilde U^*(T\otimes1)\tilde U\,W_{c'}^*W_c^*,\qquad \tilde U=e^{(c')}_Q\,e^{(c)}_Q\,e^{(c)}_{D_{c'}}\,e^{(c)}_{PX_{c'}},$$
where $e^{(c)}_{D_{c'}}\colon D_cD_{c'}\to D_{c'}D_c$ and multiplicativity of $e^{(c)}$ has been used on $PX_{c'}D_{c'}Q$. Naturality of $e^{(c)}$ in the second variable applied to the morphism $g=e^{(c')}_Q\colon D_{c'}Q\to QD_{c'}$ reads $e_{QD_{c'}}(1_{D_c}\otimes g)=(g\otimes1_{D_c})\,e_{D_{c'}Q}$. Expanding both sides by multiplicativity gives
$$e^{(c')}_Q\,e^{(c)}_Q\,e^{(c)}_{D_{c'}}=(1_Q\otimes e_{D_{c'}})\,e^{(c)}_Q\,e^{(c')}_Q .$$
The maps $e^{(c')}_Q$ and $e^{(c)}_{PX_{c'}}$ act on disjoint factors and commute. Hence $\tilde U=(1\otimes e_{D_{c'}})\,U$. Since $e_{D_{c'}}$ acts on the details alone, $(T\otimes1_{D_{c'}D_c})(1\otimes e_{D_{c'}})=(1\otimes e_{D_{c'}})(T\otimes1_{D_cD_{c'}})$, and the two orders agree. For $S$ with $|S|>2$ any enumeration is reached from the left-to-right one by adjacent swaps, and each swap is the computation above inside the intermediate block. For tree partitions $P\le P'$ the chains of single splits correspond to linear extensions of the poset of internal tree nodes between them. Any two linear extensions are joined by adjacent swaps of incomparable nodes, which are splits of two distinct cells of the intermediate block. Functoriality follows by concatenating chains. $\square$

**Corollary K7′ (simplicity).** Let $I$ be an interval that is a union of cells of a tree partition $P_0$. Let $P_0<P_1<\cdots$ be tree partitions such that $P_{k+1}$ splits $r_k\ge1$ cells of $I$, and put $\mathfrak A_k=\mathrm{End}(X^{\otimes n_k})$ with $n_k$ the number of cells of $P_k$ in $I$. Let $\mathfrak A(I)=\varinjlim(\mathfrak A_k,\alpha_{P_{k+1}P_k})$. Then $\mathfrak A(I)$ is a simple unital AF algebra. If $I=[0,L]$ and $\max_{J\in P_k}|J|\to0$, then $\mathfrak A(I)$ acts unitally and faithfully on every $\mathcal H_z$.

*Proof.* Every simple $w$ occurs in $X^{\otimes n}$ because $1\subset X$ and $w\subset X$. So $\mathfrak A_k=\bigoplus_wM_{m_w}$ with all $m_w\ge1$ and central projections $z_w$.

*Step 1, every block reaches every block.* A minimal projection $q$ of block $w$ has range $\cong w$. Since $U_S$ and $W_S$ are isomorphisms in $\mathcal C$, $\alpha(q)$ has range $\cong w\otimes X^{\otimes r_k}$. So $\alpha(q)$ has rank $\dim\mathrm{Hom}(w',w\otimes X^{\otimes r_k})$ in block $w'$. This is positive, since $w'\subset w\otimes a$ for some simple $a$, namely any $a\subset\bar w\otimes w'$, and $a\subset X$ and $1\subset X$.

*Step 2, an ideal contains a minimal projection.* Let $\mathfrak J\ne0$ be a closed ideal and $0\ne x\in\mathfrak J$ with $\|x^*x\|=1$. Put $y=x^*x\in\mathfrak J$ and choose a self-adjoint $b\in\mathfrak A_k$ with $\|y-b\|<\tfrac14$. Then $\|b\|>\tfrac34$, so some block $w$ has $\|z_wbz_w\|>\tfrac34$ and $z_wbz_w$ has an eigenvector $\xi$ in block $w$ with eigenvalue $|\lambda|>\tfrac34$. Let $p=|\xi\rangle\langle\xi|$, a minimal projection of block $w$. Then $pbp=\lambda p$, so $\|pyp-\lambda p\|<\tfrac14<|\lambda|$. Hence $pyp\in\mathfrak J$ is invertible in the corner $p\mathfrak Ap$, and $p\in\mathfrak J$.

*Step 3, simplicity.* By Step 1, $\alpha(p)\in\mathfrak J$ has a nonzero component in every block $w'$ of $\mathfrak A_{k+1}$. A nonzero projection in $M_m$ generates $M_m$ as an ideal, so $z_{w'}\in\mathfrak J$ for every $w'$. Hence $1=\sum_{w'}z_{w'}\in\mathfrak J$.

*Step 4, representation.* For $T\in\mathfrak A_k$ and tree partitions $Q\ge P_k$ put $\rho(T)J_Qv=J_Q\,\alpha_{QP_k}(T)v$. This is well defined on $\mathcal D=\bigcup_{Q\ge P_k}J_Q\mathcal H_{Q,z}$. If $J_Qv=J_{Q'}v'$ choose a common tree refinement $Q''$, so that $V_{Q''Q}v=V_{Q''Q'}v'$ by K6, and use K7 items 4 and 5. The operator $\rho(T)$ is multiplicative, $*$-preserving and bounded by $\|T\|$ on $\mathcal D$, which is dense by the proof of K6 (3) and the mesh condition. It extends to a unital representation of $\mathfrak A(I)$ on $\mathcal H_z$, which is nonzero because $\mathrm{Hom}(z,z)\ne0$ gives a summand of $\mathcal H_z$ with $p\le1$. Simplicity makes it faithful. $\square$

The Bratteli multiplicities are $\dim\mathrm{Hom}(w',w\otimes X^{\otimes r})$. For Fibonacci with $r=1$ and $n=1$ the step $\mathrm{End}(X)=\mathbb C^2\to\mathrm{End}(X^{\otimes2})\cong M_2\oplus M_3$ has matrix $\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$, since $X^{\otimes2}=2\cdot1\oplus3\tau$, $1\otimes X=1\oplus\tau$ and $\tau\otimes X=1\oplus2\tau$. Simplicity says nothing about von Neumann algebras in a given representation. No factor property, irreducibility or Haag duality is claimed. Simplicity uses neither (H) nor order independence.

## 5. Consequences, limits and diagnostics

**Why (Q) fails.** Let $|\mathrm{Irr}|\ge2$. By Step 1 the range of $\alpha(z_w)$ meets every block $w'$ of the fine algebra, in rank $m_w\dim\mathrm{Hom}(w',w\otimes X^{\otimes r})$. The full rank of block $w'$ is $\sum_{w''}m_{w''}\dim\mathrm{Hom}(w',w''\otimes X^{\otimes r})$, which is strictly larger. So $\alpha(z_w)$ is a proper non-central subprojection in every fine block, and $\alpha(z_w)\ne z_w^F$. By K7′ the limit $\mathfrak A(I)$ has no nontrivial central projection, so no interval charge is exactly conserved in this sense. On the range of $V$ the charges agree, because $\alpha(z_w)V=Vz_w$. Whether superselection emerges from a limiting state is **(open)**.

**Role of (H).** Any unitary $U$ on $X^{\otimes2n}$ with $U\bigotimes(1\otimes i_0)=1\otimes i_0^{\otimes n}$ gives a unital intertwining map on one fixed block, and such $U$ exists by semisimplicity. Multiplicativity and naturality are what make the maps local and coherent between blocks and orders. So (H) pays for locality and coherence and not for unitality.

**The isometry is not enough.** $V$ alone gives a corner. The unital map needs the dilation $W$, which off the range of $V$ is a choice. The rotation above is the one supported on $\mathrm{span}\{\iota_{a1},\iota_{1a}\}$. For braided $\mathcal C$ the half-braidings $c_{X,-}$ and $c_{-,X}^{-1}$ both give maps $\alpha$. Whether they give inequivalent nets is **(open)**.

**Tree dependence.** Independently splitting two disjoint cells is harmless. Changing the parenthesisation of three cells is different. For the occupancy-preserving class, [W2](wavelets.md) detects the difference on a single observable, the projection onto an empty coarse cell. Allowing fusion in the analysis gate changes the question.

## 6. Open and not checked

- Existence of a half-braiding lift $(X,e)$ with $i_0$ central for non-braided $\mathcal C$.
- Tree dependence of $\alpha$, aligned intervals only, no net on all intervals.
- Physical role of $z\ne1$ and of non-conserved interval charge.
- No state beyond the product reference vector. No dynamics, translation covariance, continuum locality, factoriality or Haag duality.
- Unitary strictification not located to a page.

## References

- [kinematics.md](kinematics.md), Proposition A and Theorem B, for condition (Q) and the integrality obstruction.
- [coherence.md](coherence.md), for the strictification convention.
- [wavelets.md](wavelets.md), W2, for a related tree question. Not used.
