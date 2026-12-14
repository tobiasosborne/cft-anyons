# A four-tap wavelet for anyon chains

**Status.** Lemma 1, Proposition 2, Theorem 3 (W3), Proposition 4, Lemma 5, Theorem 6 and Corollary 7 (W4) were refereed in [reviews/four-tap.md](reviews/four-tap.md) and are accepted on the hypotheses stated here. They are kinematic. No Hamiltonian, dynamics, scaling state, continuum net or covariance is claimed (§7). Nothing is claimed as new for wavelets. The classical two-gate factorisation of the Daubechies filter lifts to anyon chains.

## 0. Summary

A two-site gate, a rotation of one particle between the two sites and the identity otherwise, acts on any number of anyons by the exterior power of its one-particle matrix. Two layers of such gates at angles $\pi/12$ and $-\pi/6$ give the four-tap Daubechies filter. In a braided category one shuffle braid that gathers even sites to the left of odd sites turns the circuit into an exact coarse and detail decomposition by total charge. The same data give a unital embedding of the observable algebra of $\mathbb Z$. Iterating the coarse map, the Hilbert inductive limit is $L^2$ of the ordered configuration space of $\mathbb R$ tensored with fusion spaces, sector by sector.

See [the interactive two-particle calculation](../notes/wavelets.html) for the simplest overlapping packets.

## 1. Setting

Let $\mathcal C$ be a unitary fusion category with simple objects $\mathrm{Irr}$ and unit $1$. When a braiding $c$ is used it is unitary. Associators and unitors are suppressed, which loses nothing by coherence [Ka95, Ch. XI, XIII], since only $\mathrm{Hom}$ and $\mathrm{End}$ of tensor powers of one object occur. The unitary refinement of strictification is not rechecked here. Put $\mathrm{Irr}_*=\mathrm{Irr}\setminus\{1\}$ and
$$H=\bigoplus_{a\in\mathrm{Irr}_*}a,\qquad X=1\oplus H .$$
The summand $1$ of a site is the vacancy. Hom spaces carry $\langle f,g\rangle\,\mathrm{id}_z=f^*g$ for simple $z$.

For $N$ sites and simple $z$, expanding $X^{\otimes N}$ gives the unitary identification
$$\mathrm{Hom}(z,X^{\otimes N})\;\cong\;\bigoplus_{p\ge0}\ \bigoplus_{\vec a\in\mathrm{Irr}_*^{\,p}}\ \ell^2(\Delta_p^N)\otimes\mathrm{Hom}(z,a_1\otimes\cdots\otimes a_p),$$
where $\Delta_p^N=\{n_1<\dots<n_p\}\subset\{1,\dots,N\}$ and $\vec a$ lists the labels in spatial order. The vector $\delta_{\vec n}\otimes f$ is sent to $\iota_{\vec n,\vec a}\circ f$, with $\iota_{\vec n,\vec a}$ the isometric inclusion of $a_1\otimes\cdots\otimes a_p$ at the sites $\vec n$ and of $1$ elsewhere. Labels may repeat and the multiplicity spaces may have any dimension. Identify $\ell^2(\Delta^N_p)=\Lambda^p\ell^2(\{1,\dots,N\})$ by $\delta_{\vec n}\mapsto e_{n_1}\wedge\cdots\wedge e_{n_p}$, with $\langle\wedge u,\wedge v\rangle=\det\langle u_i,v_j\rangle$. This is an encoding of ordered configurations. Labels are never exchanged and no statistics is attached to them.

On $\mathbb Z$ with finitely many excitations the sector space is
$$\mathcal H_z=\bigoplus_{p\ge0}\ \bigoplus_{\vec a\in\mathrm{Irr}_*^{\,p}}\Lambda^p\ell^2(\mathbb Z)\otimes\mathrm{Hom}(z,a_1\otimes\cdots\otimes a_p).$$
It is the closure of the union of the spaces $\mathrm{Hom}(z,X^{\otimes K})$ over finite intervals $K$, embedded by vacuum padding, which is compatible with the identification above.

## 2. One gate, all particle numbers

For $\theta\in\mathbb R$ let $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ and define $G_\theta\in\mathrm{End}_{\mathcal C}(X\otimes X)$ by
$$G_\theta=\mathrm{id}_{00}\ \oplus\ (R_\theta\otimes\mathrm{id}_H)\big|_{H0\,\oplus\,0H}\ \oplus\ \mathrm{id}_{HH},$$
using $H\otimes1=H=1\otimes H$ and the basis $(H0,0H)$. It is unitary.

**Lemma 1.** *Let $W$ be a finite product of gates $G_\theta$ on adjacent pairs of sites and $w$ the same product of the matrices $R_\theta$ on $\ell^2$ of the sites. On every sector $(p,\vec a)$ and for every $z$, $W$ acts as $\Lambda^p(w)\otimes\mathrm{id}_{\mathrm{Hom}(z,\vec a)}$. In particular $W$ changes only the sites it touches and is the identity on excitations elsewhere.*

*Proof.* Both sides are multiplicative, so one gate on the sites $(k,k+1)$ suffices. If neither site is occupied the configuration is fixed. If exactly one is, the particle moves into the adjacent vacancy and passes no other particle, so $\vec a$ and $f$ are untouched and the amplitudes are those of $R_\theta$ on the one wedge factor $e_k$ or $e_{k+1}$, which keeps the wedge ordered. If both are occupied they are adjacent in the wedge, $G_\theta$ is the identity and $\Lambda^2(R_\theta)\,e_k\wedge e_{k+1}=\det R_\theta\;e_k\wedge e_{k+1}=e_k\wedge e_{k+1}$. $\square$

Collisions need no separate rule because $\det R_\theta=1$ is exactly the identity on $HH$. A symmetrised version, giving permanents, would change the amplitudes, for example $\tfrac18$ in place of $\tfrac14$ in §3, and is not what the circuit computes.

## 3. The four-tap bank

Fix $\theta=\pi/12$ and $\varphi=-\pi/6$ and write $c_\bullet,s_\bullet$ for cosine and sine. Let $u=u_\varphi u_\theta$ on $\ell^2(\mathbb Z)$, where $u_\theta$ applies $R_\theta$ to every pair $(2j,2j+1)$ and $u_\varphi$ applies $R_\varphi$ to every pair $(2j-1,2j)$. Put
$$h=(h_0,h_1,h_2,h_3)=\tfrac1{4\sqrt2}\big(1+\sqrt3,\ 3+\sqrt3,\ 3-\sqrt3,\ 1-\sqrt3\big),\qquad g=(h_3,-h_2,h_1,-h_0).$$
This is the four-tap Daubechies scaling filter [Da88] in the depth-two circuit form of [EW16, Fig. 1] and [EW18, §III B].

**Proposition 2.** *$u$ is orthogonal and*
$$u\,e_{2j}=\sum_{k=0}^3 h_k\,e_{2j-1+k},\qquad u\,e_{2j+1}=\sum_{k=0}^3 g_k\,e_{2j-1+k}.$$
*Moreover $\sum_k h_k=\sqrt2$, $\sum_k g_k=0$ and $\sum_k k\,g_k=0$.*

*Proof.* Each layer is orthogonal. The first layer sends $e_{2j}\mapsto c_\theta e_{2j}+s_\theta e_{2j+1}$ and $e_{2j+1}\mapsto -s_\theta e_{2j}+c_\theta e_{2j+1}$. The second sends $e_{2j}\mapsto -s_\varphi e_{2j-1}+c_\varphi e_{2j}$ and $e_{2j+1}\mapsto c_\varphi e_{2j+1}+s_\varphi e_{2j+2}$. Hence $u\,e_{2j}$ has weights $(-s_\varphi c_\theta,\ c_\varphi c_\theta,\ c_\varphi s_\theta,\ s_\varphi s_\theta)$ on $2j-1,\dots,2j+2$ and $u\,e_{2j+1}$ has $(s_\varphi s_\theta,\,-c_\varphi s_\theta,\,c_\varphi c_\theta,\,s_\varphi c_\theta)$. With $c_\theta=(\sqrt6+\sqrt2)/4$, $s_\theta=(\sqrt6-\sqrt2)/4$, $c_\varphi=\sqrt3/2$ and $s_\varphi=-1/2$ these are $h$ and $g$. Finally $4\sqrt2\sum_kh_k=8$, $4\sqrt2\sum_kg_k=(1-\sqrt3)-(3-\sqrt3)+(3+\sqrt3)-(1+\sqrt3)=0$ and $4\sqrt2\sum_k k\,g_k=-(3-\sqrt3)+2(3+\sqrt3)-3(1+\sqrt3)=0$. $\square$

**Analysis and synthesis.** Write $Sx=\sum_jx_j\,ue_{2j}$ and $Dd=\sum_jd_j\,ue_{2j+1}$, so that
$$(Sx)_{2j}=h_1x_j+h_3x_{j-1},\qquad (Sx)_{2j+1}=h_2x_j+h_0x_{j+1}.$$
Synthesis $(x,d)\mapsto Sx+Dd$ is unitary $\ell^2\oplus\ell^2\to\ell^2$ and $S$ is an isometry.

**Many-body amplitudes.** A layer of gates on $\mathbb Z$ acts on finitely supported vectors, since a gate on two vacancies is the identity. Define $\mathcal V=\bigoplus_{p,\vec a}\Lambda^pS\otimes\mathrm{id}$ on $\mathcal H_z$. Inserting vacancies at odd sites and applying the two layers is, by Lemma 1, the map $\mathcal V$ on each sector. Its amplitude from coarse $\vec m$ to fine $\vec n$ is the minor $\det[S_{n_im_k}]$. For two particles at coarse sites $j,j+1$,
$$\langle e_{2j+1}\wedge e_{2j+2},\ \Lambda^2S\,(e_j\wedge e_{j+1})\rangle=\det\begin{pmatrix}h_2&h_0\\ h_3&h_1\end{pmatrix}=h_1h_2-h_0h_3=\tfrac14,$$
while the amplitude to $(2j,2j+1)$ is $\det\begin{pmatrix}h_1&0\\ h_2&h_0\end{pmatrix}=h_0h_1=\tfrac{3+2\sqrt3}{16}$. Since $\Lambda^2S$ is an isometry, the squared minors over all fine pairs sum to $1$ (Cauchy–Binet).

## 4. The braided bank (W3)

Let $\mathcal C$ be unitary braided. The two hexagons read $c_{A\otimes A',B}=(c_{A,B}\otimes1_{A'})(1_A\otimes c_{A',B})$ and $c_{A,B\otimes B'}=(1_B\otimes c_{A,B'})(c_{A,B}\otimes1_{B'})$. They give $c_{X,1}=c_{1,X}=\mathrm{id}$. Label the strands of $X^{\otimes2N}$ from the left as $e_0,o_0,e_1,o_1,\dots,e_{N-1},o_{N-1}$ and write $E_N,O_N$ for the cables of evens and odds. Define $\beta_N\colon X^{\otimes2N}\to E_N\otimes O_N$ by $\beta_0=1$ and
$$\beta_{N+1}=\big(1_{E_N}\otimes c_{O_N,e_N}\otimes1_{o_N}\big)\big(\beta_N\otimes1_{e_N\otimes o_N}\big).$$
So each odd strand crosses each even strand to its right exactly once by $c$. The morphism $\beta_N$ is unitary and adds one cell on the right as above.

**Lemma B.** *$\beta_{N+1}=\big(1_{e_0}\otimes c_{o_0,E_N}\otimes1_{O_N}\big)\big(1_{e_0\otimes o_0}\otimes\beta_N\big)$, where the strands of $\beta_N$ are $e_1,\dots,e_N,o_1,\dots,o_N$. That is, a cell added on the left is the crossing of its odd strand over the whole even cable.*

*Proof.* Induction on $N$, the case $N=0$ being trivial. Write $y=o_0$ and let $E',O'$ be the middle strands $e_1,\dots,e_{N-1}$ and $o_1,\dots,o_{N-1}$, with $e=e_N$. After $1\otimes\beta_{N-1}\otimes1$ both sides continue from $e_0\,y\,E'\,O'\,e\,o_N$. By the definition and the inductive hypothesis for $\beta_N$, the left side performs $c_{y,E'}$, then $c_{yO',e}$, which by the first hexagon is $c_{O',e}$ followed by $c_{y,e}$. The right side performs $c_{O',e}$, then $c_{y,E'e}$, which by the second hexagon is $c_{y,E'}$ followed by $c_{y,e}$. The two composites differ only by the order of $c_{y,E'}$ and $c_{O',e}$, which act on disjoint tensor factors and commute by the interchange law. $\square$

Only the two hexagons and the interchange law are used. No uniqueness theorem for braid words is invoked.

For $K_y=\mathrm{Hom}(y,X^{\otimes N})$ and simple $y,w$ define $\Phi\colon\bigoplus_{y,w}\mathrm{Hom}(z,y\otimes w)\otimes K_y\otimes K_w\to\mathrm{Hom}(z,X^{\otimes N}\otimes X^{\otimes N})$ by $\alpha\otimes b\otimes b'\mapsto(b\otimes b')\alpha$. Let $W_N$ be the two-layer circuit restricted to the gates inside the string of $2N$ sites, and $\Omega=i_0^{\otimes N}$ the vacuum vector of $K_1$.

**Theorem 3 (W3).** *The map $f\mapsto\Phi^{-1}\beta_NW_N^*f$ is a unitary*
$$\mathrm{Hom}(z,X^{\otimes2N})\ \xrightarrow{\ \cong\ }\ \bigoplus_{y,w\in\mathrm{Irr}}\mathrm{Hom}(z,y\otimes w)\otimes K^{\rm ev}_y\otimes K^{\rm od}_w,$$
*with inverse $W_N\beta_N^*\Phi$ and Parseval $\|f\|^2=\sum_{y,w}\|f_{y,w}\|^2$. The isometry $\mathcal V_N\psi=W_N\beta_N^*(\psi\otimes\Omega)$ does not depend on $c$ and acts on every sector as $\Lambda^pS_N\otimes\mathrm{id}$, where $S_N$ is the even-site part of the orthogonal map $u_\varphi u_\theta$ built from the gates inside the string.*

*Proof.* $W_N$ and $\beta_N$ are unitary. $\Phi$ is isometric because $(b\otimes b')^*(\tilde b\otimes\tilde b')=\langle b,\tilde b\rangle\langle b',\tilde b'\rangle\,\mathrm{id}_{y\otimes w}$ for equal labels and vanishes for different labels by Schur's lemma. It is onto by semisimplicity. For the second statement, naturality in the vacuum leg together with $c_{X^{\otimes k},e}(\Omega\otimes1_e)=1_e\otimes\Omega$ shows that every crossing of $\beta_N^*$ acts trivially on a vacuum odd strand. So $\beta_N^*(\psi\otimes\Omega)$ is $\psi$ with vacancies interleaved, and Lemma 1 applies. $\square$

Trivial detail charge is not empty detail. For $a\in\mathrm{Irr}_*$ and $N\ge2$ the space $K^{\rm od}_1$ contains vectors in $a\otimes\bar a$ fused to $1$ and is strictly larger than $\mathbb C\Omega$. Away from the edges of the string $S_N$ agrees with $S$. On coarse cells $1,\dots,N-2$ the restrictions agree exactly, and at the edges no boundary wavelet is claimed.

## 5. Observables on $\mathbb Z$

Let $\mathfrak A$ be the directed union of the finite-dimensional C\*-algebras $\mathfrak A(I)=\mathrm{End}_{\mathcal C}(X^{\otimes I})$ over finite intervals, ordered by padding $T\mapsto\mathrm{id}\otimes T\otimes\mathrm{id}$. Then $\mathfrak A$ is AF with a unique C\*-norm. It acts on $\mathcal H_z$ by postcomposition on finitely supported vectors, compatibly with vacuum padding by the interchange law. A general $T\in\mathfrak A(I)$ may create or annihilate particles but preserves $z$.

For a coarse interval $I=[i,j]$ let $F_I=[2i,2j+1]$ and identify $X^{\otimes F_I}$ with $X^{\otimes2|I|}$. For $T\in\mathfrak A(I)=\mathrm{End}(E_{|I|})$ put
$$B_I(T)=\beta_{|I|}^*\,(T\otimes\mathrm{id}_{O})\,\beta_{|I|}\ \in\ \mathfrak A(F_I),\qquad \alpha(T)=\mathrm{Ad}_{L_2}\mathrm{Ad}_{L_1}\,B_I(T)\ \in\ \mathfrak A(\hat I),$$
where $L_1,L_2$ are the two layers of gates and $\hat I=[2i-1,\,2j+2]$. Only the first-layer gates $(2k,2k+1)$ with $i\le k\le j$ and the second-layer gates $(2k-1,2k)$ with $i\le k\le j+1$ meet the support, the others commute and cancel.

**Proposition 4.** *(a) $B_I$ commutes with padding on both sides, that is $B_{I'}(\mathrm{id}\otimes T)=\mathrm{id}\otimes B_I(T)$ and $B_{I'}(T\otimes\mathrm{id})=B_I(T)\otimes\mathrm{id}$ for $I'$ the interval $I$ enlarged by one coarse cell. Hence $B$ and $\alpha$ are unital injective $*$-homomorphisms $\mathfrak A\to\mathfrak A$ and isometric. (b) $\alpha(T)\mathcal V=\mathcal VT$ on $\mathcal H_z$ for every $z$, where $\mathcal V=\bigoplus\Lambda^pS\otimes\mathrm{id}$. (c) If $T,T'$ sit on disjoint coarse intervals then $\alpha(T)$ and $\alpha(T')$ commute.*

*Proof.* (a) Right padding by the cell $(e_N,o_N)$. By definition $\beta_{N+1}=(1_{E_N}\otimes c_{O_N,e_N}\otimes1)(\beta_N\otimes1)$. The operator $T\otimes\mathrm{id}_{e_N}\otimes\mathrm{id}_{O_{N+1}}$ acts on $E_N$ only, so the crossing of $O_N$ over $e_N$ commutes with it by the interchange law and cancels, leaving $B_I(T)\otimes\mathrm{id}$. Left padding by the cell $(e_0,o_0)$. By Lemma B, $\beta_{N+1}=(1\otimes c_{o_0,E_N}\otimes1)(1\otimes\beta_N)$ and the operator is $1_{e_0}\otimes T\otimes1_{o_0O_N}$ on $e_0E_No_0O_N$. Naturality of $c$ in its second argument, $c_{o_0,E_N}(1_{o_0}\otimes T)=(T\otimes1_{o_0})c_{o_0,E_N}$ for every $T\in\mathrm{End}(E_N)$, gives $c_{o_0,E_N}^{-1}(T\otimes1_{o_0})c_{o_0,E_N}=1_{o_0}\otimes T$. This uses only naturality and the two hexagons. It does not use symmetry of $c$, and $T$ may be any morphism, not only a one-site or charge-preserving one. Conjugation by $\beta_N$ then gives $\mathrm{id}\otimes B_I(T)$. Padding by single cells generates all paddings. The maps $B_I$ are unital injective $*$-homomorphisms because $\beta$ is unitary. The layer automorphisms $\mathrm{Ad}_{L_i}$ are automorphisms of $\mathfrak A$. Injective homomorphisms of AF algebras are isometric.

(b) Let $\psi$ be supported on a coarse interval $I_\psi$. Choose a coarse interval $J\supset I\cup I_\psi$ with one spare cell on each side, so that $F_J\supset\hat I$ and $F_J\supset\hat I_\psi$. Every gate that does not fix the vectors involved lies inside $F_J$, because a gate on two vacancies is the identity. Hence on these vectors $\mathcal V\psi=\mathcal V_J\psi=W_J\beta_J^*(\psi\otimes\Omega)$ and $\alpha(T)=W_JB_J(T)W_J^*$, with $T$ padded to $J$ by (a). Then
$$\alpha(T)\mathcal V\psi=W_J\beta_J^*(T\otimes\mathrm{id})\beta_J\beta_J^*(\psi\otimes\Omega)=W_J\beta_J^*(T\psi\otimes\Omega)=\mathcal V(T\psi).$$
Both sides are bounded, so the identity extends to $\mathcal H_z$.

(c) $\alpha$ is a homomorphism and $T,T'$ commute in $\mathfrak A$ by the interchange law. $\square$

The map $\mathcal V$ does not depend on $c$ but $B$ and $\alpha$ do. Replacing $c$ by $c^{-1}$ gives the mirror construction and no equality of the two is claimed. For a one-cell observable $t$ the braid drops out by naturality, so $B(t)=t$. It matters for observables on several cells.

The fine support $[2i-1,2j+2]$ exceeds the natural image $[2i,2j+1]$ by one cell per side. At level $n$ (spacing $2^{-n}$) this collar is $2^{-n-1}$. Iterating $\alpha$ sends $[i,j]$ to $[2^r(i-1)+1,\ 2^r(j+2)-2]$ at level $n+r$, so the physical support stays inside $[(i-1)2^{-n},(j+2)2^{-n}]$. Images of adjacent intervals overlap in two fine sites and commute by (c), but no split of $\mathfrak A(\hat I)$ into independent left and right factors is claimed.

## 6. The continuum limit (W4)

Let $J_n:\ell^2(\mathbb Z)\to L^2(\mathbb R)$, $J_nx=\sum_jx_j\,2^{n/2}\mathbf 1_{[j2^{-n},(j+1)2^{-n})}$ be the step embedding. It is isometric. Let $(Tx)_{2j}=(Tx)_{2j+1}=x_j/\sqrt2$ and $(\Delta x)_j=x_j-x_{j-1}$. Then $J_{n+1}T=J_n$. The step embeddings are comparison maps only. The wavelet embeddings below are different.

**Lemma 5.** *$\|(S-T)x\|=\tfrac12\|\Delta x\|$ and $\|\Delta Sx\|\le2^{-1/2}\|\Delta x\|$.*

*Proof.* Since $h_1-2^{-1/2}=-h_3$ and $h_2-2^{-1/2}=-h_0$,
$$((S-T)x)_{2j}=-h_3\,\Delta x_j,\qquad((S-T)x)_{2j+1}=h_0\,\Delta x_{j+1},$$
and $h_0^2+h_3^2=\tfrac14$. Next $h_1-h_0=h_2-h_3$ and $h_3-h_0=h_2-h_1$ give
$$(\Delta Sx)_{2j}=(h_1-h_0)\Delta x_j,\qquad(\Delta Sx)_{2j+1}=h_0\Delta x_{j+1}+h_3\Delta x_j .$$
Here $(h_1-h_0)^2=\tfrac18$, and $(au+bv)^2\le(|a|+|b|)(|a|u^2+|b|v^2)$ bounds the sum over odd sites by $(|h_0|+|h_3|)^2\|\Delta x\|^2=\tfrac38\|\Delta x\|^2$. $\square$

**Theorem 6 (W4).** *(a) $I_nx=\lim_{r\to\infty}J_{n+r}S^rx$ exists for every $x\in\ell^2(\mathbb Z)$, $I_n$ is isometric, and*
$$\|I_nx-J_{n+r}S^rx\|\le\frac{2^{-r/2}\,\|\Delta x\|}{2(1-2^{-1/2})}.$$
*(b) $I_{n+1}S=I_n$. (c) $\bigcup_nI_n\ell^2(\mathbb Z)$ is dense in $L^2(\mathbb R)$. (d) $\phi_{n,j}=I_n\delta_j$ is supported in $[(j-1)2^{-n},(j+2)2^{-n}]$.*

*Proof.* (a) $J_{n+r+1}S^{r+1}x-J_{n+r}S^rx=J_{n+r+1}(S-T)S^rx$ has norm $\tfrac12\|\Delta S^rx\|\le\tfrac12\,2^{-r/2}\|\Delta x\|$ by Lemma 5. Summing the geometric tail gives the bound, and a strong limit of isometries is isometric. (b) Shift $r$ by one. (c) $(\Delta J_n^*f)_j=(J_n^*(f-f(\cdot-2^{-n})))_j$, so $\|\Delta J_n^*f\|\le\|f-f(\cdot-2^{-n})\|\to0$ by continuity of translation. By (a) with $r=0$, $\|I_nJ_n^*f-J_nJ_n^*f\|\to0$, and the dyadic step projections $J_nJ_n^*$ tend strongly to $1$. Hence $I_nJ_n^*f\to f$. (d) $S^r\delta_j$ lives on the sites $[2^r(j-1)+1,\ 2^r(j+2)-2]$, which $J_{n+r}$ places inside the stated interval, and $L^2$ limits keep supports. $\square$

By (b) the ranges are nested, so the Hilbert inductive limit of $(\ell^2(\mathbb Z),S)$ is $L^2(\mathbb R)$. Lemma 5 uses only the closed form of $h$ and not Daubechies' theorem. The function $\phi_{0,0}$ solves $\phi(t)=\sqrt2\sum_kh_k\phi(2t-k+1)$, so it is the D4 scaling function translated by one cell. It is not a step function.

**Corollary 7 (W4, all sectors).** *Give $\Delta_p=\{t_1<\dots<t_p\}\subset\mathbb R^p$ Lebesgue measure. The map $u_1\wedge\cdots\wedge u_p\mapsto\det[u_i(t_k)]|_{\Delta_p}$ is unitary $\Lambda^pL^2(\mathbb R)\to L^2(\Delta_p)$. The maps $\mathcal I_n=\bigoplus_{p,\vec a}\Lambda^pI_n\otimes\mathrm{id}$ are isometries*
$$\mathcal H_z\longrightarrow\bigoplus_{p\ge0}\ \bigoplus_{\vec a\in\mathrm{Irr}_*^{\,p}}L^2(\Delta_p)\otimes\mathrm{Hom}(z,a_1\otimes\cdots\otimes a_p)$$
*with $\mathcal I_{n+1}\mathcal V=\mathcal I_n$ and dense union of ranges. On a configuration $\vec n$ they give the Slater determinant $\mathcal I_n(\delta_{\vec n}\otimes f)=\det[\phi_{n,n_i}(t_k)]\otimes f$ of scaling functions.*

*Proof.* Since $\int_{\mathbb R^p}\det[u_i(t_k)]\,\overline{\det[v_l(t_k)]}\,dt=p!\det\langle v_l,u_i\rangle$ and the integrand is symmetric under permutations of the $t_k$, the integral over $\Delta_p$ is $\det\langle v_l,u_i\rangle=\langle\wedge v,\wedge u\rangle$. Surjectivity follows from density of antisymmetrised products in the antisymmetric functions, which extend $L^2(\Delta_p)$. Isometry of $\mathcal I_n$ follows from that of $I_n$ and $\mathcal I_{n+1}\mathcal V=\mathcal I_n$ from Theorem 6(b) and functoriality of $\Lambda^p$. If $A_r\to A$ strongly with $\|A_r\|\le1$ then $\Lambda^pA_r\to\Lambda^pA$ strongly, by telescoping on decomposable vectors and density. The range projections $P_n$ of $I_n$ increase strongly to $1$ by Theorem 6(b),(c), so $\Lambda^pP_n\to1$ strongly in every sector. Sectors are orthogonal and nested ranges let one take a common $n$ for finitely many of them. $\square$

## 7. Scope and exclusions

- The dyadic hierarchy is fixed. Non-dyadic translations and dilations are not implemented.
- Theorem 3 is stated on finite strings. On $\mathbb Z$ no global infinite braid is used, only $\alpha$ built interval by interval and the braid-free $\mathcal V$.
- No result is claimed on the circle or for finite strings with boundary.
- Hilbert convergence (Theorem 6, Corollary 7) and the observable embedding (Proposition 4) are distinct statements, linked only by $\alpha(T)\mathcal V=\mathcal VT$. Limits of the algebra action on $\bigoplus L^2(\Delta_p)\otimes\mathrm{Hom}$ are not constructed.
- **Excluded.** No Hamiltonian, time evolution, ground state, scaling state or renormalised state is defined, and no statement about criticality, a continuum net of local algebras, locality in the limit, covariance or a Virasoro action follows. The determinant is bookkeeping of ordered positions and carries no exchange statistics. Statistics enters only through $c$ in the observable map $B$ and in the detail sectors.

## 8. Diagnostics

[`tests/test_wavelets.py`](../tests/test_wavelets.py) is a limited exact check in arithmetic over $\mathbb Q(\sqrt2,\sqrt3)$. It covers the angles, the one-particle filters of Proposition 2, orthonormality and the two vanishing moments, the equality of the simulated two-particle circuit with the $2\times2$ minors, the contact amplitude $\tfrac14$ and the failure of permanent, shift and sign variants. It does not cover three or more particles, Lemma 5, Theorems 3 and 6 or any braided example.

## References

- [Da88] I. Daubechies, *Orthonormal bases of compactly supported wavelets*, Comm. Pure Appl. Math. **41** (1988) 909–996, <https://doi.org/10.1002/cpa.3160410705>. The four-tap member of the family.
- [EW16] G. Evenbly, S. R. White, *Entanglement renormalization and wavelets*, Phys. Rev. Lett. **116** (2016) 140403, <https://arxiv.org/abs/1602.01166>, Fig. 1.
- [EW18] G. Evenbly, S. R. White, *Representation and design of wavelets using unitary circuits*, Phys. Rev. A **97** (2018) 052314, <https://arxiv.org/abs/1605.07312>, §III B.
- [Ka95] C. Kassel, *Quantum Groups*, GTM 155, Springer (1995), <https://doi.org/10.1007/978-1-4612-0783-2>. Ch. XI (coherence) and Ch. XIII §1 (braided categories, hexagons, unit compatibility).
