# Periodic anyon banks through the seam

*14 December 2026. Argument by GPT-6.3 Astra as W18, refereed, repaired and written up by Opus 5.5. Lemma 0, the monodromy of item 3 and item 6 were added in that referee pass. Sonnet 5.5 then read the whole study afresh and ran a diagnostic in $\mathrm{Vec}_G$. See the [review](reviews/periodic-bank.md).*

**Question.** On a ring with a central puncture, keep $N$ of $M$ cells in an arbitrary cyclic order and treat the other $K=M-N$ as details. Is there one unital local embedding of coarse observables into fine ones that does not depend on where the ring is cut, including arcs through the seam? Which sectors mix, and is a braiding of $\mathcal C$ needed?

**Answer in brief.** Yes, for the algebra of natural families over all punctures (W18). Gather the details to the right with the half-braiding of a central lift $D$ of $Y$ and bend $E=D^{\otimes K}$ into the source. A fine sector $z$ becomes the effective puncture $z\otimes\bar E$, which resolves into coarse sectors $w$ with $z\subset w\otimes E$. Moving a retained cell across the cut is exactly the coarse rotation of A1 for $z\otimes\bar E$. Moving a detail across the cut changes the identification by a unitary automorphism of $z\otimes\bar E$ in $Z(\mathcal C)$, which commutes with every natural family. So the embedding is the same for every cut, and a proper coarse arc lands in the fine hull of its retained cells. Vectors carry a monodromy, $\omega_w/\omega_z$ on channel $w$, which observables do not see. No braiding of $\mathcal C$ is used.

## 1. Setting

$\mathcal C$ is a unitary fusion category, written strictly, with the standard solutions $R_X,\bar R_X$ and nested products of (S) in [A1](annulus-lattice.md). We use $R_{\bar X}=\bar R_X$, $\bar R_{\bar X}=R_X$, the transpose $f^\vee$ of A1 and its dagger property $(f^\vee)^*=(f^*)^\vee$ [Penneys, Prop. 3.9 (1)]. The centre $Z(\mathcal C)$ has objects $(a,e)$ with unitary half-braidings $e_B\colon aB\to Ba$, tensor product $e^{ab}_B=(e^a_B\otimes1_b)(1_a\otimes e^b_B)$, forgetful functor $F$ and braiding $c_{z,w}=e^z_{F(w)}$.

$Y$ is a site with an isometry $i\colon\mathbb 1\to Y$. $D=(Y,e^D)$ is a lift of $Y$ to $Z(\mathcal C)$ with unitary half-braiding. It has *central vacancy* if $e^D_W(i\otimes1_W)=1_W\otimes i$. This is used only in item 4.

For $z\in Z(\mathcal C)$ put $K_{z,n}=\mathrm{Hom}_{\mathcal C}(F(z),Y^{\otimes n})$ with $\langle f,g\rangle=\mathrm{Tr}_{F(z)}(f^*g)$. Let
$$\mathfrak A_n=\bigoplus_{w\ \mathrm{simple},\ K_{w,n}\ne0}B(K_{w,n}).$$
Each $T\in\mathfrak A_n$ acts on $K_{z',n}$ for every $z'$ through an orthonormal resolution $v_{w,\alpha}\colon w\to z'$ in $Z(\mathcal C)$, by $T(f)\,F(v_{w,\alpha})=T_w\big(f\,F(v_{w,\alpha})\big)$. The action does not depend on the resolution and commutes with precomposition by morphisms of $Z(\mathcal C)$. We call these *natural families*. Let $L^{z}_Y$ be the rotation of A1 and $U=(L_Y)^{-1}$, both natural in $z$ by A1 (2). For an arc $I$ of $m<n$ cells starting at $j$ let $\mathcal A_n(I)=U^{j-1}(\mathrm{End}(Y^{\otimes m})\otimes1)U^{1-j}\subset\mathfrak A_n$, as in A2 (1).

*Slots.* A cyclic slot word on $\mathbb Z/M$ has retained slots $r_1<\dots<r_N$ in $[0,M)$ and $K=M-N\ge0$ detail slots, with $N\ge1$ and otherwise arbitrary. Coarse site $k$ is slot $r_k$. A *cut* $p\in\mathbb Z/M$ is the gap before slot $p$. Reading from $p$ gives a linear word $w^{(p)}\in\{c,d\}^M$, and $k(p)$ is the number of retained slots in $[0,p)$. Fine cells are read from the reference cut $0$, and $w=w^{(0)}$.

*Gathering.* For a linear word $u$, $\beta_u\colon Y^{\otimes M}\to Y^{\otimes N}\otimes F(E)$ is the map of [W10](anyon-bank.md) (3), in which details pass to the right over retained cells by $e^D$ and never cross one another. Here $E=D^{\otimes K}$ in $Z(\mathcal C)$. Bending is
$$b_E(k)=(1\otimes\bar R_E^*)(k\otimes1_{\bar E})\colon\ \mathrm{Hom}(F(z),X\otimes F(E))\to\mathrm{Hom}(F(z)\otimes\overline{F(E)},X).$$
Put $\Psi^{u}_z=b_E\circ\beta_u$ and, for each cut,
$$\Psi^{(p)}_z=(L_Y)^{-k(p)}\,\Psi^{w^{(p)}}_z\,(L^{z}_Y)^p\colon K_{z,M}\to K_{z\otimes\bar E,N},$$
where the outer rotation is the coarse one, for the puncture $z\otimes\bar E$. Define $\iota(T)_z=\Psi^{(0)*}_z\,T\,\Psi^{(0)}_z$ for simple $z$.

## 2. Results

**Lemma 0.** Let $(E,e)$ have unitary $e$. Then $e'_X=(e_{\bar X})^\vee\colon\bar EX\to X\bar E$ is a unitary half-braiding on $\bar E$, and $R_E$ and $\bar R_E$ are morphisms of $Z(\mathcal C)$. It is the dual of $(E,e)$ in $Z(\mathcal C)$, and below $\bar E$ carries it.

**Theorem W18.** Let $D$ be a lift of $Y$ with unitary half-braiding and fix a cyclic slot word.

1. *Analysis and sector mixing.* $\Psi^{(p)}_z$ is unitary and natural in $z$. With an orthonormal basis $v_{w,\alpha}$ of $\mathrm{Hom}_{Z(\mathcal C)}(w,z\otimes\bar E)$, the map $f\mapsto\big(\Psi^{(0)}_z(f)F(v_{w,\alpha})\big)_{w,\alpha}$ is a unitary
$$K_{z,M}\cong\bigoplus_{w}K_{w,N}\otimes\mathbb C^{N_{w}},\qquad N_w=\dim\mathrm{Hom}_{Z(\mathcal C)}(w\otimes E,z).$$
No dimension weights enter.
2. *Embedding.* $\iota\colon\mathfrak A_N\to\mathfrak A_M$ is a unital injective $*$-homomorphism, and $\iota(T)_z=\bigoplus_{w,\alpha}T_w$ in the basis of item 1. So fine sector $z$ sees exactly the coarse sectors $w$ with $z\subset w\otimes E$. Injectivity needs only $K\ge0$.
3. *Cut independence.* For every cut $p$ and $f\in K_{z,M}$, $\Psi^{(p)}_z(f)=\Psi^{(0)}_z(f)\circ F(\chi_p)$, where $\chi_p$ is a unitary automorphism of $z\otimes\bar E$ in $Z(\mathcal C)$. So $\Psi^{(p)}$ transports states and depends on the cut through $\chi_p$, while $\Psi^{(p)*}T\Psi^{(p)}=\iota(T)$ for all $p$ does not. One cut move is one of the following.
   - (a) Retained cell first. If $w^{(p)}=cu$, then $\Psi^{uc}_zL^{z}_Y=L^{z\bar E}_Y\Psi^{cu}_z$ exactly, so $\chi_{p+1}=\chi_p$.
   - (b) Detail cell first. If $w^{(p)}=du$, then $\Psi^{ud}_z(L^{z}_Yf)=\Psi^{du}_z(f)\circ F(\chi)$ for a unitary $\chi\in\mathrm{Aut}_{Z(\mathcal C)}(z\otimes\bar E)$.

   The unnormalised map at cut $p$ is $T\mapsto\iota(U^{k(p)}TU^{-k(p)})$, a coarse relabelling by a global inner automorphism of $\mathfrak A_N$. After a full turn, $\chi_M=(\theta_z^{-1}\otimes1_{\bar E})\theta_{z\bar E}$. On channel $w$ of a simple $z$ this is the scalar $\omega_w/\omega_z$ in the convention $(L^z_Y)^M=\theta_z^{-1}$ of A1. The opposite convention inverts it.
4. *Empty detail.* Let $v\colon Y^{\otimes N}\to Y^{\otimes M}$ place $i$ at the detail slots of $w$. If $D$ has central vacancy then $\iota(T)_z(v\circ g)=v\circ T_z(g)$ for all $g\in K_{z,N}$. The vacancy channel is $w=z$ with isometry $1_z\otimes\varepsilon^*$, $\varepsilon=\bar R_E^*(i^{\otimes K}\otimes1_{\bar E})$.
5. *Locality.* Let $I$ be a coarse arc of $m<N$ consecutive sites $k_1,\dots,k_m$, read cyclically, and $\tilde I$ the fine arc from $r_{k_1}$ to $r_{k_m}$, including the details between them. Then
$$\iota(\mathcal A_N(I))\subset\mathcal A_M(\tilde I).$$
Explicitly, for $T=U^{k_1-1}(T_0\otimes1)U^{1-k_1}$ and $v$ the subword of $w^{(p)}$ on $\tilde I$ at the cut $p=r_{k_m}+1$, $\iota(T)$ is $\beta_v^*(T_0\otimes1_{Y^{K_v}})\beta_v$ on $\tilde I$, transported by $U^{p}$. Powers of $U$ are read mod $N$ on coarse and mod $M$ on fine rings, so arcs through the coarse seam or the reference cut are included. Images of disjoint coarse arcs commute.
6. *Periodic words*. If the slot word is invariant under rotation by $s$ slots, which contain $t$ retained slots, then $\iota(U^{t}TU^{-t})=U^{s}\iota(T)U^{-s}$ for all $T\in\mathfrak A_N$. A coarse Hamiltonian $\sum_jB_j$ of A2 maps to a fine operator invariant under rotation by $s$, with terms in the hulls of item 5.
7. *Circuits.* Let $G$ be a product of $\ell$ layers of unitaries, each layer a product of elements of $\mathcal A_M(J)$ on disjoint arcs of at most $g$ cells. This includes the block layers of W10 (6), pair creation and gates straddling the seam. Then $\iota_G=\mathrm{Ad}\,G\circ\iota$ is a unital injective $*$-homomorphism, $\iota_G(\mathcal A_N(I))\subset\mathcal A_M(\tilde I^{+})$ when the enlargement $\tilde I^{+}$ of $\tilde I$ by $\ell(g-1)$ cells on each side is a proper arc, and $\iota_G(T)\,Gv=Gv\,T$ under the hypothesis of item 4.

## 3. Proofs

**Lemma 0.** Naturality of $e$ at $R_X\colon\mathbb 1\to\bar XX$, with $e_{\mathbb 1}=1$ and multiplicativity, gives $(e_{\bar X}\otimes1_X)(1_E\otimes R_X)=(1_{\bar X}\otimes e_X^{-1})(R_X\otimes1_E)$. Capping the left $X$ with $\bar R_X^*$ and the zigzag give
$$e_X^{-1}=(\bar R_X^*\otimes1_{EX})(1_X\otimes e_{\bar X}\otimes1_X)(1_{XE}\otimes R_X).$$
Put this into $e'_X=(R_E^*\otimes1_{X\bar E})(1_{\bar E}\otimes e_X^{-1}\otimes1_{\bar E})(1_{\bar EX}\otimes\bar R_E)$, the half-braiding that makes $\bar R_E$ central. With the nested $R_{\bar XE}=(1_{\bar E}\otimes\bar R_X\otimes1_E)R_E$ and $\bar R_{E\bar X}=(1_E\otimes R_X\otimes1_{\bar E})\bar R_E$, interchange shows that the result is the transpose $(e_{\bar X})^\vee$ in the formula of A1 (T). So $e'_X$ is unitary by the dagger property and functoriality of $\vee$. Naturality and multiplicativity of $e'$ follow from those of $e^{-1}$, because only the $E$-strand is transposed. Centrality of $\bar R_E$ is a zigzag. The adjoint is $(e'_X)^*=(1_{\bar EX}\otimes\bar R_E^*)(1_{\bar E}\otimes e_X\otimes1_{\bar E})(R_E\otimes1_{X\bar E})$, and it equals $e'^{-1}_X$ by unitarity. Composing it with $1_X\otimes R_E$ and using the zigzag gives $(e'^{-1}_X\otimes1_E)(1_X\otimes R_E)=(1_{\bar E}\otimes e_X)(R_E\otimes1_X)$, that is $(e'_X\otimes1_E)(1_{\bar E}\otimes e_X)(R_E\otimes1_X)=1_X\otimes R_E$. So $R_E$ is central. Adjoints of centre morphisms are centre morphisms, because all half-braidings involved are unitary. $\square$

**Item 1.** $\beta_u$ is a composite of unitaries. $b_E$ is the inverse of the map $\gamma$ of A1 Step 1, which is isometric for trace forms on sources. Rotations are unitary by A1 (1), and the coarse puncture $z\otimes\bar E$ has a unitary half-braiding by Lemma 0. For the resolution, $\mathrm{Tr}_{F(z\bar E)}(f^*g)=\sum_{w,\alpha}\mathrm{Tr}_{F(w)}\big(F(v_{w,\alpha})^*f^*g\,F(v_{w,\alpha})\big)$ by $\sum v v^*=1$ and cyclicity. Surjectivity follows from $\sum vv^*=1$. Naturality in $z$ holds because each step is a postcomposition, the bend commutes with precomposition by interchange, and rotations are natural by A1 (2). Frobenius reciprocity in $Z(\mathcal C)$, available by Lemma 0, gives $N_w$.

**Item 2.** Each component of $\iota$ is conjugation by a unitary, and $T$ acts on $K_{z\bar E,N}$ as $\bigoplus T_w$, so $\iota$ is a unital $*$-homomorphism with the stated form. If $T_w\ne0$ choose a simple $z\subset w\otimes E$, which exists since $F(E)=Y^{\otimes K}\ne0$. Then $N_w\ge1$ for this $z$ and $K_{z,M}\ne0$ by item 1, so $\iota(T)_z\ne0$.

**Item 3 (a).** Let $V=Y^{\otimes(N-1)}$ and $f\in K_{z,M}$. The slide lemma of W10 (3) gives $\beta_{cu}=1_Y\otimes\beta_u$ and $\beta_{uc}=(1_{V}\otimes e^E_Y)(\beta_u\otimes1_Y)$, and A1 (2) moves $\beta_u$ through $L^z_Y$. With $h=(1_Y\otimes\beta_u)f\colon F(z)\to YVF(E)$ it suffices to prove
$$b_E\big((1_V\otimes e^E_Y)L^{z}_Yh\big)=L^{z\bar E}_Y\,b_E(h).$$
Write $a=F(z)$ and $\varphi=\big((\mathrm{ev}_Y\otimes1)(1_{\bar Y}\otimes h)\big)e^z_{\bar Y}\colon a\bar Y\to VE$. By the definition of $L$ and $e^{z\bar E}_{\bar Y}=(e^z_{\bar Y}\otimes1)(1_a\otimes e'_{\bar Y})$, the right side is $(1_V\otimes\bar R_E^*\otimes1_Y)(\varphi\otimes1_{\bar EY})(1_a\otimes P)$ with $P=(e'_{\bar Y}\otimes1_Y)(1_{\bar E}\otimes R_Y)$. The left side is $(1_V\otimes\Theta)(\varphi\otimes1_{Y\bar E})(1_a\otimes R_Y\otimes1_{\bar E})$ with $\Theta=(1_Y\otimes\bar R_E^*)(e^E_Y\otimes1_{\bar E})$. Centrality of $\bar R_E^*$ (Lemma 0) gives $\Theta=(\bar R_E^*\otimes1_Y)(1_E\otimes e'^{-1}_Y)$. Moving $e'^{-1}_Y$ past $\varphi$ by interchange, the left side becomes the right side with $P$ replaced by $(1_{\bar Y}\otimes e'^{-1}_Y)(R_Y\otimes1_{\bar E})$. These agree by naturality of $e'$ at $R_Y$ and multiplicativity. Since $k(p+1)=k(p)+1$, the normalising rotation absorbs $L^{z\bar E}_Y$.

**Item 3 (b).** The slide lemma gives $\beta_{du}=(e^D_{Y^{N}}\otimes1)(1_D\otimes\beta_u)$ and $\beta_{ud}=\beta_u\otimes1_Y$, and A1 (2) moves $1_D\otimes\beta_u$ through $L^z_Y$. Both $E=D\otimes D^{\otimes(K-1)}$ and $E'=D^{\otimes(K-1)}\otimes D$ equal $D^{\otimes K}$. For an arbitrary object $X$ of $\mathcal C$ define
$$\Phi_X=b_{E'}\circ L^{z}_Y\circ\big((e^D_X)^{-1}\otimes1\big)\circ b_E^{-1}\colon\mathrm{Hom}(A,X)\to\mathrm{Hom}(A,X),\qquad A=F(z\otimes\bar E).$$
It is unitary for trace forms on the source, and natural in $X$ by interchange, A1 (2) and naturality of $e^D$. By Yoneda $\Phi_X(h)=h\circ\chi_0$ with $\chi_0=\Phi_A(1_A)$. Unitarity of every $\Phi_X$ and faithfulness of the trace give $\chi_0\chi_0^*=1$, and $\chi_0$ is invertible, so it is unitary. At $X=A=F(z\bar E)$ every ingredient of $\Phi_A(1_A)$ is the image of a centre morphism. These are $1_A$, the cups $R_E$ and $R_D$ and the caps $\bar R_{E'}^*$ and $R_D^*$ of Lemma 0, whose images are $R_{Y^{\otimes K}}$, $R_Y$, $\bar R_{Y^{\otimes K}}^*$ and $\mathrm{ev}_Y$, $e^z_{\bar Y}=F(c_{z,\bar D})$ and $e^D_A=F(c_{D,z\bar E})$. So $\chi_0=F(\chi)$ with $\chi$ unitary in $Z(\mathcal C)$, by faithfulness of $F$. As $k(p+1)=k(p)$, and the coarse rotation commutes with precomposition by $F(\chi)$ by A1 (2), $\chi_{p+1}=\chi_p\chi$.

**Conclusion of item 3.** A natural family commutes with precomposition by $F(\chi_p)$, which is unitary. The relabelling formula follows from $\Psi^{w^{(p)}}(L^z_Y)^p=(L_Y)^{k(p)}\Psi^{(p)}$. For the monodromy, $w^{(M)}=w$, $k(M)=N$, $(L^z_Y)^M=\theta_z^{-1}$ and $(L_Y)^{-N}=\theta_{z\bar E}$ act on sources by A1 (4), and $\Psi$ is natural in $z$. So $\chi_M=(\theta_z^{-1}\otimes1)\theta_{z\bar E}$. Naturality of $\theta$ gives $\theta_{z\bar E}v_{w,\alpha}=v_{w,\alpha}\theta_w$.

**Item 4.** By W10 (4), $\beta_wv=1\otimes i^{\otimes K}$, so $\Psi^{(0)}_z(v\circ g)=g\circ(1_a\otimes\varepsilon)$. Central vacancy makes $i^{\otimes K}\colon\mathbb 1\to E$ central, and $\bar R_E^*$ is central by Lemma 0, so $\varepsilon$ is a centre morphism. $\varepsilon\varepsilon^*=\mathrm{Tr}_{Y^K}(i^{\otimes K}i^{\otimes K*})=1$, so $j_z=1_z\otimes\varepsilon^*$ is an isometry $z\to z\bar E$. Naturality gives $T(g\circ F(j_z)^*)=T_z(g)\circ F(j_z)^*$, which is $\Psi^{(0)}_z(v\circ T_zg)$.

**Item 5.** Since $I$ is proper, a retained slot lies outside $\tilde I$, and the cut $p=r_{k_m}+1$ is not inside $\tilde I$. By item 3, $\iota(T)=(L^z_Y)^{-p}\Psi^{w^{(p)}*}\big(U^{-k(p)}TU^{k(p)}\big)\Psi^{w^{(p)}}(L^z_Y)^p$ with $k(p)=k_m$. Here $k(p)\equiv k_m$ mod $N$, because $U^N$ acts by precomposition with $\theta$ and commutes with every natural family. Since $L_Y^m=L_{Y^{\otimes m}}$ by A1 (3), A1 (2) with $X=Y^{\otimes m}$ moves any $T_0\in\mathrm{End}(Y^{\otimes m})$, product form or not, from the front to the back. So $U^{-k_m}TU^{k_m}=1_{Y^{N-m}}\otimes T_0$, plain postcomposition on all punctures. The bend commutes with postcomposition, so the middle factor is $\beta_{w^{(p)}}^*(1\otimes T_0\otimes1_{F(E)})\beta_{w^{(p)}}$. With $w^{(p)}=u'v$ the padding formula of W10 (5) gives $1\otimes\beta_v^*(T_0\otimes1)\beta_v$, supported on the last $|v|=|\tilde I|$ cells. Conjugation by $(L^z_Y)^{-p}=U^p$ places it in $\mathcal A_M(\tilde I)$, since $U^{|v|}(1\otimes X)U^{-|v|}=X\otimes1$ by the same two items of A1 and $|v|<M$.

**Item 6.** Invariance gives $w^{(s)}=w$, so item 3 reads $(L_Y)^{-t}\Psi^{w}_z\big((L^z_Y)^sf\big)=\Psi^w_z(f)\circ F(\chi_s)$. Insert this into $\iota(T)=\Psi^{w*}T\Psi^w$ and use that $T$ commutes with precomposition by $F(\chi_s)$.

**Item 7.** Conjugation by a unitary is a unital $*$-automorphism. For a gate $W\in\mathcal A_M(J')$ and $A\in\mathcal A_M(J)$, $WAW^*=A$ if the arcs are disjoint, by A2 (1). Otherwise $WAW^*\in\mathcal A_M(J\cup J')$ whenever this arc is proper, since a rotation moves it off the seam, where both algebras act by postcomposition on its cells. One layer therefore enlarges the arc by at most $g-1$ cells on each side. Intertwining is item 4 conjugated by $G$. $\square$

## 4. Scope and what fails

- **Natural families only.** $\iota(T)_z$ uses $T_w$ for every $w$ with $z\subset w\otimes E$. Nothing maps $B(K_{z,N})$ alone into $B(K_{z,M})$, and no single-puncture statement is made. Elements of $\mathfrak A_N$ outside arc algebras, such as sector projections, have no locality claim.
- **State transport versus observables.** $\Psi^{(p)}$ changes by precomposition with $F(\chi_p)$, and the monodromy $\omega_w/\omega_z$ is nontrivial in general. Transported states depend on the cut. Only the observable map is single valued, because natural families commute with $F(\chi_p)$.
- **Sector algebra.** $\iota$ sends $B(K_{w,N})$ into $B(K_{z,M})$ as $T_w\otimes1_{\mathbb C^{N_w}}$, so it is an inclusion of direct sums of matrix algebras with matrix $N_w=\dim\mathrm{Hom}_{Z(\mathcal C)}(w,z\otimes\bar E)$. It does not preserve the sector label. A coarse sector projection goes to the projection onto the channel $w$ in each fine sector, which is in general not a sum of fine sector projections. It is one when $z\otimes\bar E$ is simple for every $z$.
- **Conventions.** A1 fixes $L_Y$ by the bend on the left and $e_{\bar Y}$, and $U=L_Y^{-1}$. Details are gathered to the right by $e^D$ and bent on the right through $\bar R_E$. Reading the cuts in the opposite direction only inverts the relations $\chi_{p+1}=\chi_p\chi$ and changes nothing. A mirror convention, with $e^{-1}$ at the puncture or details gathered to the left, was not examined.
- **$\bar E$, not $E$.** The bend through $\bar R_E$ gives $z\otimes\bar E$ with the dual half-braiding of Lemma 0, and only then is (a) exact with no correction. The other bend is not examined.
- **No braiding of $\mathcal C$.** Only the puncture, the lift $D$ and its dual enter, and the braiding of $Z(\mathcal C)$ appears only inside the Yoneda step. Details never cross one another, so no relation among detail crossings is needed. By [W13](crossing.md), within the one-crossing form a lift $D$ is forced. Central vacancy is used only in items 4 and 7.
- **Choices.** $\iota$ depends on $D$. It does not depend on the cut, the orthonormal resolution or the phase of $i$.
- **Rotations.** For an aperiodic word no relation between $\iota$ and the rotations is claimed. Even for periodic words $\iota(U^t)\ne U^s$ in general, and only $\mathrm{Ad}$ covariance holds.
- **Scalar kernels.** Banks enter only as local circuits as in item 7. No claim is made that a scalar kernel on the circle, rotated, gives an exactly rotated many-body map, and dense kernels give no locality.
- **Trees.** Composites of banks are not shown to be path independent, as in W10 and [W2](wavelets.md).
- **No dynamics.** No Hamiltonian, gap, vacuum, scaling limit or CFT is claimed.

## 5. Examples

**Order-preserving arbitrary slots.** Any subset of retained slots is allowed, including runs of details across the reference cut. Retained cells keep their cyclic order, and details keep theirs up to the cyclic relabelling of $E$ absorbed in (b). For $K=0$, $\Psi^{(p)}$ is a rotation, $\chi_p=1$ and $\iota$ is the identity.

**Half-$E_8$.** For $Y=1\oplus x$ the lift $D=\mathbb 1\oplus(2,1)$ is unique and has central vacancy by [H10](generator.md) (2), so W18 involves no choice of crossing. Since $x=\bar x$ and $(2,1)$ is the only central simple over $x$, $\bar D\cong D$, and the coarse channels of fine sector $z$ are the $w$ with $z\subset w\otimes D^{\otimes K}$. They include $w=z$. The repeating word $cdc$, with $M=3q$ and $N=2q$, is covariant under rotation by three fine and two coarse cells by item 6. Fusion rules of $(2,1)$ in the centre and its crossing matrices are not computed here.

## Open

- An explicit formula for $\chi$ in (b) in terms of braidings and twists of $Z(\mathcal C)$.
- Whether a refinement through a different bend, or with details crossing one another, gives a different $\iota$.
- Dynamics. Whether a periodic bank with gates carries a coarse vacuum to a fine one. For the negative cup vacuum with an empty detail and a bounded circuit, [W17](faithful.md) bounds the overlap away from one under its own hypotheses.

## Diagnostics

Hand checks in the study. The case $K=0$ was checked, and the monodromy is trivial on the vacancy channel $w=z$, as item 4 requires. The second reader ran an uncommitted test in $\mathrm{Vec}_G$ for $G=\mathbb Z_n$ and $S_3$ with non-simple underlying objects. It tests the stated formulas and does not prove them. See the review for the cases and what it does not cover.

## References

- [A1, A2] [annulus-lattice.md](annulus-lattice.md), rotation, full turn, (S), (T) and arc algebras.
- [W10] [anyon-bank.md](anyon-bank.md), slide lemma (3), vacuum slice (4) and padding (5).
- [W13] [crossing.md](crossing.md). [H10] [generator.md](generator.md).
- [Penneys] D. Penneys, *Unitary dual functors for unitary multitensor categories*, [arXiv:1808.00323](https://arxiv.org/pdf/1808.00323#page=12), Prop. 3.9 (1), $f^{\vee\dagger}=f^{\dagger\vee}$, and Def. 3.11 on p. 12.
