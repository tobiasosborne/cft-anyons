# Collisions in the synthesis step

*Working study, 14 December 2026. The results **W5** and **W6** are due to Astra and the coordinator, written up by Sonnet. Both are **accepted** after independent review by Opus 5.5, see [reviews/collisions.md](reviews/collisions.md). Their proofs use nothing from the companion note [four-tap.md](four-tap.md). Only the identification of the limits with $\mathcal F$ in Lemma 0 does, and was verified in the [four-tap review](reviews/four-tap.md). **(D)** marks diagnostics.*

**Question.** Does the unitary placed on the colliding block of the second layer change the scaling limit of the kinematics, or of the kinematical local algebras?

## 1. Setting

Let $\mathcal C$ be a unitary braided fusion category with unitary braiding, $X=1\oplus H$, $H=\bigoplus_{a\neq1}a$, and fix a total charge $z$. At mesh $2^{-n}$ the sites are $\mathbb Z$ and
$$\mathcal H_n=\bigoplus_{p\ge0}\ \bigoplus_{a_1,\dots,a_p\ne1}\ \ell^2\{j_1<\dots<j_p\}\otimes\mathrm{Hom}(z,a_1\cdots a_p),$$
completed over finite particle number with unit padding. An operator $T\in\mathrm{End}_{\mathcal C}(X^{\otimes[i,j]})$ acts as $T\otimes1$.

**Gates.** $G_\theta\in\mathrm{End}_{\mathcal C}(X\otimes X)$ fixes $1\otimes1$ and $H\otimes H$ and rotates $H\otimes1\oplus1\otimes H$ by $\theta$. It conserves particle number. On a lone particle it moves it within the pair with amplitudes $\cos\theta$ and $\pm\sin\theta$, leaving label and fusion vector fixed. Since it fixes $1\otimes1$, products of disjoint gates act on $\mathcal H_n$. Put $c=\cos\frac\pi{12}$ and $s=\sin\frac\pi{12}$, so $cs=\frac12\sin\frac\pi6=\frac14$ and $c^2s^2=\frac1{16}$.

**Synthesis.** Let $U=(U_{n,k})$ with each $U_{n,k}\in\mathrm{End}_{\mathcal C}(H\otimes H)$ unitary, the braiding being allowed. Let $P$ place coarse site $j$ on fine site $2j$ with vacuum on odd sites. Let $W_1=\prod_jG_{\pi/12}^{(2j,2j+1)}$ and $W_2=\prod_kG'^{(2k-1,2k)}_{n,k}$, where $G'$ is $G_{-\pi/6}$ with its $HH$ block replaced by $U_{n,k}$. Then $\mathcal W=W_2W_1$ is unitary and
$$V_U=\mathcal W P\colon\mathcal H_n\to\mathcal H_{n+1}$$
is an isometry. Write $V_0$ for $U=\mathrm{id}$, $V_{m,n}$ for composites, and $I^U_n\colon\mathcal H_n\to\mathcal H^U_\infty$ for the maps into the inductive limit, so $I^U_{n+1}V_U=I^U_n$.

**Lemma 0 (baseline, W3–W4).** On each sector $V_0$ acts as $\Lambda^pS\otimes\mathrm{id}$, where $S$ is the one-particle four-tap synthesis of [four-tap.md §3](four-tap.md) and labels and fusion vectors are inert ([four-tap.md](four-tap.md), Lemma 1 and Theorem 3). Its limit $\mathcal H^0_\infty$ is the ordered $L^2$ Fock space $\mathcal F=\bigoplus_{p,\vec a}L^2(\Delta_p)\otimes\mathrm{Hom}(z,a_1\cdots a_p)$ (ibid., Corollary 7). Nothing else from the companion note is used, and W5 and W6 do not use Lemma 0 at all.

**Local embedding.** For $T\in\mathrm{End}_{\mathcal C}(X^{\otimes[i,j]})$ let $\iota(T)=\beta^{-1}(T\otimes1_{\rm odd})\beta$ on $X^{\otimes[2i,2j]}$, where $\beta$ is the positive unitary braid gathering the even-site factors to the left. Braiding with the unit is trivial, so $\iota(T)P=PT$. The map $\iota$ is compatible with enlarging $[i,j]$. On the right the new even strand crosses only odd strands, so its crossings cancel by interchange. On the left the new odd strand crosses the even cable carrying $T$, and the crossings cancel by naturality, $c^{-1}(T\otimes1)c=1\otimes T$. The composite is again the positive permutation braid. This is the argument of [four-tap.md](four-tap.md), Proposition 4(a). Put
$$\alpha_U(T)=\mathcal W\,\iota(T)\,\mathcal W^*.$$
This is a unital $*$-homomorphism with $\alpha_U(T)V_U=V_UT$. Layer 1 gates touching $[2i,2j]$ lie in $[2i,2j+1]$ and layer 2 gates touching that lie in $[2i-1,2j+2]$, so $\alpha_U(T)$ is supported in cells $[2i-1,2j+2]$ by interchange. Iterating gives $\alpha^U_{m,n}$ with support $[i_m,j_m]$, $i_{m+1}=2i_m-1$, $j_{m+1}=2j_m+2$. The intertwining relation makes
$$\pi^U_n(T)\,I^U_m=I^U_m\,\alpha^U_{m,n}(T)\qquad(m\ge n)$$
a consistent definition of a contractive $*$-homomorphism into $B(\mathcal H^U_\infty)$. The physical hull of the cells $[i2^{-m},(j+1)2^{-m}]$ grows by $2^{-m-1}$ on each side at step $m$, a summable collar.

## 2. Collisions cost a fixed fraction (W5)

At each level let $Q_i$ be the position-diagonal projection onto configurations with $p>i$ and $j_{i+1}-j_i\le2$, measured in sites of that level. The $Q_i$ commute. Let $Q=\bigvee_iQ_i$ and $\mathcal G_n=\ker Q$, the configurations with all neighbouring gaps at least $3$.

**Lemma 1.** For every $U$ and $\psi\in\mathcal H_n$, $\ \|Q_iV_U\psi\|^2\le\frac{15}{16}\|Q_i\psi\|^2$.

*Proof.* Let $k(s)=\lceil s/2\rceil$ be the pair index of a fine site and let $R_i$ project onto $k(s_{i+1})-k(s_i)\le1$.

1. A pair-index gap of at least $2$ forces a fine gap of at least $3$, since the sites lie at most at $2k$ and at least at $2k+3$. So $Q_i\le R_i$.
2. $W_2$ preserves the occupation number of every pair, whatever $U$ is. A lone particle stays in its pair, and $U_{n,k}$ moves no position even when it mixes or exchanges labels, so the spatial order index of each particle is kept. $R_i$ is a function of the occupation numbers, so $R_iW_2=W_2R_i$. Hence $\|Q_iV_U\psi\|\le\|R_iW_1P\psi\|$.
3. In $W_1P$ every pair $(2j,2j+1)$ holds at most one particle, so
$$W_1P(\delta_{\mathbf j}\otimes v)=\sum_{\epsilon\in\{0,1\}^p}\prod_l c_{\epsilon_l}\ \delta_{2\mathbf j+\epsilon}\otimes v,\qquad |c_0|=c,\ |c_1|=s.$$
Distinct $(\mathbf j,\epsilon)$ give distinct, hence orthogonal, outputs, so there is no interference. The pair index of particle $l$ is $j_l+\epsilon_l$, so
$$\|R_iW_1P\psi\|^2=\sum_{\mathbf j}\|\psi_{\mathbf j}\|^2\,\varpi(j_{i+1}-j_i),$$
where $\varpi(g)$ is the probability, over independent $\epsilon$ with weights $c^2,s^2$, that $g+\epsilon_{i+1}-\epsilon_i\le1$. Then $\varpi(1)=1-c^2s^2=\frac{15}{16}$, because only $(\epsilon_i,\epsilon_{i+1})=(0,1)$ fails. Next $\varpi(2)=c^2s^2=\frac1{16}$ and $\varpi(g)=0$ for $g\ge3$. So the sum is at most $\frac{15}{16}\sum_{j_{i+1}-j_i\le2}\|\psi_{\mathbf j}\|^2=\frac{15}{16}\|Q_i\psi\|^2$. $\square$

**Theorem W5 (accepted).** Let $\rho=\sqrt{15}/4$.

1. $V_U\mathcal G_n\subset\mathcal G_{n+1}$ and $V_U=V_0$ on $\mathcal G_n$.
2. If $\xi\in\mathcal H_k$ has at most $P$ particles, then $\|QV_{k+r,k}\xi\|\le\rho^r\big(\sum_i\|Q_i\xi\|^2\big)^{1/2}\le\rho^r\sqrt P\,\|\xi\|$.
3. $\bigcup_nI^U_n\mathcal G_n$ is dense in $\mathcal H^U_\infty$, and $I^U_ng\mapsto I^{U'}_ng$ for $g\in\mathcal G_n$ extends to a unitary $\Phi_{U',U}\colon\mathcal H^U_\infty\to\mathcal H^{U'}_\infty$.
4. $\|(\Phi_{U',U}I^U_n-I^{U'}_n)\psi\|\le2\|Q\psi\|$ for $\psi\in\mathcal H_n$.

*Proof.* (1) Lemma 1 gives $Q_iV_U\psi=0$ for $\psi\in\ker Q_i$, so $V_U\mathcal G_n\subset\mathcal G_{n+1}$. If all gaps are at least $3$, every branch has $k$-index gap $g+\epsilon_{i+1}-\epsilon_i\ge2$, so no pair holds two particles, the $HH$ block is never used and $W_2$ is independent of $U$.

(2) Since the $Q_i$ are commuting diagonal projections, $\|Q\psi\|^2\le\sum_i\|Q_i\psi\|^2$. Iterating Lemma 1 over $r$ levels gives $\|Q_iV_{k+r,k}\xi\|^2\le\rho^{2r}\|Q_i\xi\|^2$.

(3) By (1) the spaces $I^U_n\mathcal G_n$ increase, and the transition maps coincide for $U$ and $U'$, so $\Phi$ is well defined and isometric on the union. For $\xi$ as in (2), $\operatorname{dist}(I^U_k\xi,I^U_{k+r}\mathcal G_{k+r})=\|QV_{k+r,k}\xi\|\to0$. Finite-particle vectors are dense, so both unions are dense and $\Phi$ extends to a unitary.

(4) Write $\psi=g+q$ with $g=(1-Q)\psi\in\mathcal G_n$. Then $\Phi I^U_ng=I^{U'}_ng$, and the remaining term has norm at most $2\|q\|$. $\square$

Granted Lemma 0, every limit $\mathcal H^U_\infty$ is canonically $\mathcal F$ via $\Phi_{\mathrm{id},U}$, and no continuum estimate beyond the baseline one is needed. The $\Phi$ obey $\Phi_{U'',U'}\Phi_{U',U}=\Phi_{U'',U}$ by uniqueness on the dense union.

**Remark.** An adjacent pair at $j,j+1$ contributes to sites $2j+1,2j+2$ with coefficient $cs\,U=\frac14U$. So $V_U\ne V_0$ on $\mathcal H_n$ and the equivalence concerns the limits, not the maps. Item (4) says nothing about operators weighted by inverse powers of the mesh.

## 3. Local algebras agree (W6)

For an open $O\subset\mathbb R$ let $M_U(O)$ be the von Neumann algebra generated by the $\pi^U_n(T)$ over all $n$ and all $T$ on cells $[i,j]$ with hull
$$h_n[i,j]=[(i-1)2^{-n},(j+2)2^{-n}]\subset O.$$
The collar is exactly accounted for, since $h_{n+1}[2i-1,2j+2]=[(2i-2)2^{-n-1},(2j+4)2^{-n-1}]=h_n[i,j]$.

**Theorem W6 (accepted).** For all $U,U'$ and open $O$, $\Phi_{U',U}M_U(O)\Phi_{U',U}^*=M_{U'}(O)$. More precisely, with $T_m=\alpha^U_{m,n}(T)$, the operators $\pi^{U'}_m(T_m)\Phi$ converge strongly to $\Phi\pi^U_n(T)$, and likewise for adjoints.

*Proof.* Write $\Phi=\Phi_{U',U}$ and fix $T$ at level $n$ with $h_n[i,j]\subset O$. By the hull identity, $h_m$ of the support of $T_m$ equals $h_n[i,j]$, so $S_m:=\pi^{U'}_m(T_m)\in M_{U'}(O)$ and $\|S_m\|\le\|T\|$. It suffices to test on the dense vectors $x=I^U_k\xi$ with $k\ge n$ and $\xi$ in finitely many particle sectors. For $m\ge k$ put $x_m=V^U_{m,k}\xi$ and $\eta=\alpha^U_{k,n}(T)\xi$. Then $x=I^U_mx_m$ and
$$T_mx_m=V^U_{m,k}\,\eta,\qquad \pi^U_n(T)x=I^U_mT_mx_m.$$
A local $T$ changes particle number by at most $j-i+1$, because $\mathcal W$ conserves it and $\iota$ does not enlarge the change. So $\eta$ also lies in finitely many sectors. By W5(2) both $\|Qx_m\|$ and $\|QT_mx_m\|$ tend to $0$. By W5(4), $I^{U'}_mx_m-\Phi x\to0$ and $I^{U'}_mT_mx_m-\Phi\pi^U_n(T)x\to0$. Since $S_mI^{U'}_m=I^{U'}_mT_m$,
$$\|S_m\Phi x-\Phi\pi^U_n(T)x\|\le\|T\|\,2\|Qx_m\|+2\|QT_mx_m\|\to0.$$
For $T^*$ the same holds, and $(T^*)_m=T_m^*$, which gives the adjoints. Bounded sequences converge strongly everywhere once they do on a dense set. So $\Phi\pi^U_n(T)\Phi^*$ is a strong limit of elements of $M_{U'}(O)$ and lies in it. Thus $\Phi M_U(O)\Phi^*\subset M_{U'}(O)$. The statement is symmetric in $U,U'$, and $U'=\mathrm{id}$ gives the comparison with the baseline histories, so equality follows. $\square$

Braiding enters W6 only through $\iota$, which is what lets $T$ act on even strands past the interleaved odd ones. Without a braiding this recipe does not define $\iota$.

**Scope.** W6 concerns the kinematic von Neumann algebras of the inductive-limit net defined above. It uses no dynamics, no Hamiltonian and no assumption on the net such as Haag duality or outer regularity. It says that the net does not depend on $U$ up to the canonical unitary $\Phi$. It does not identify $M_{\rm id}(O)$ on $\mathcal F$ with any known net, nor show that it is proper, local in a continuum sense or a factor.

## 4. Diagnostics (D)

The only kept checks are the exact-arithmetic tests in `tests/test_wavelets.py`, which are limited to $U=\mathrm{id}$, two particles, no labels and no fusion vectors. `test_first_rotation_pair_index_gap` confirms $\varpi(g)=\frac{15}{16},\frac1{16},0,0,0$ for $g=1,\dots,5$, and `test_contact_amplitude` confirms the contact coefficient $cs=\frac14$ of the Remark. They test no case of W5 or W6 with $U\ne\mathrm{id}$ and prove nothing.

## 5. Not claimed

- The constant $\frac{15}{16}$ is not claimed sharp. A pair-index gap $1$ can still be a fine gap $3$.
- Nothing identifies a fixed bare operator or ground state, or gives norm convergence of observables, a scaling-limit state, translations or dynamics.
- Fusion vectors and label-mixing $U$ are covered by the proof but by no test.
- **Open.** Whether the contraction constant improves to the continuum rate, presumably about $2^{-r/2}$ in norm.
