# Tubes as matrices on puncture multiplicities

*15 December 2026. L6. GPT-6.3 Astra proposed items 1–3. Opus 5.5 checked the argument, added items 4–6 and wrote the study. GPT-6.3 Astra reviewed the proof. [Reviews](reviews/tube-product.md).*

**Question.** A tube from seam $d$ to seam $d'$ is a family $t=(t_c)_c$, $t_c\colon d'c\to c\,d$. This is a vector of $H_{d'}(d)$. [L3](tube-paths.md) shows that one tube acts on the seam spaces only through the puncture multiplicities. Do tubes compose, take adjoints and split into blocks exactly as matrices on those multiplicities? What does this say about line endpoints before a junction is pinned?

**Answer in brief.** Yes. A weighted dimension count makes the L3 isometry $\Psi$ unitary without a further input. A matrix-coefficient identity then shows that $t\mapsto\bigoplus_z\rho_z(t)$ is a bijection from $H_{d'}(d)$ onto $\bigoplus_z\operatorname{Hom}(M^d_z,M^{d'}_z)$. Up to the weights $\sqrt{d_z}/D$ it is unitary. Stacking two tubes and resolving the joined label $bc$ into simples multiplies the matrices. Bending the adjoint gives the matrix adjoint, with no normalising factor. So the tubes on a finite set of seams form the algebra $\bigoplus_z\operatorname{End}\big(\bigoplus_dM^d_z\big)$. For orthonormal bases on both sides its matrix units are explicit and are the free endpoint intertwiners. On a ring $X$ the block $z$ acts as zero exactly when $K_z(X)=0$. Every statement here concerns finite rings.

## 1. Setting

Conventions are those of [A1 §1](annulus-lattice.md#1-setting) and [L3 §1](tube-paths.md#1-setting-and-orientation). $\mathcal C$ is a unitary fusion category with standard solutions $R_X\colon1\to\bar XX$ and $\bar R_X\colon1\to X\bar X$. Its dimensions are $d_X$ and $D^2=\sum_{a\in\mathrm{Irr}}d_a^2$. For a central object $z=(Fz,e)$ write $d_z=d_{Fz}$. For words or objects $d,d',X$,
$$
H_d(X)=\bigoplus_{a\in\mathrm{Irr}}\operatorname{Hom}(d\,a,a\,X),\qquad K_z(X)=\operatorname{Hom}(Fz,X),\qquad M^d_z=\operatorname{Hom}(d,Fz),
$$
with $\langle f,f'\rangle=\sum_a\mathrm{Tr}_{da}(f_a^*f'_a)$, $\langle k,k'\rangle=\mathrm{Tr}_{Fz}(k^*k')$ and $\langle\psi,\psi'\rangle=\mathrm{Tr}_d(\psi^*\psi')/d_z$. Inner products are antilinear in the first slot. The index $z$ runs over fixed representatives of the simple objects of $Z(\mathcal C)$. ONB$(b,V)$ is as in L3.

The right partial trace of $m\colon A\,w\to B\,w$ is $\mathrm{ptr}_w(m)=(1_B\otimes\bar R_w^*)(m\otimes1_{\bar w})(1_A\otimes\bar R_w)$. The left partial trace is $\mathrm{ptr}^L_w$, as in L3.

**Used from L3.** We use the following identities from L3. We repeat the dimension count for clarity.

- (Ψ) $\Psi(k\otimes\psi)_a=\frac{\sqrt{d_a}}D(1_a\otimes k)e_a(\psi\otimes1_a)$ defines an isometry $\bigoplus_zK_z(X)\otimes M^d_z\to H_d(X)$. It is natural in $X$ (L3 items 1 and 2).
- (E) For $x\colon Fz\to Fz'$, $D^{-2}\sum_cd_c\,\mathrm{ptr}_c\big(e'^*_c(1_c\otimes x)e_c\big)=\delta_{zz'}d_z^{-1}\mathrm{Tr}(x)\,1$. This is the averaging lemma of L3 §3.
- (τ) For $c\in\mathrm{Irr}$ and $t\in\operatorname{Hom}(d'c,c\,d)$, the tube $\tau_t\colon H_d(X)\to H_{d'}(X)$ of L3 item 5 satisfies $\tau_t\Psi=\Psi(1\otimes\rho_z(t))$, where
$$
\rho_z(t)\psi=\mathrm{ptr}_c\big(e_c^*(1_c\otimes\psi)\,t\big)\in M^{d'}_z .
$$
- (T) The seam move satisfies $T_Y\Psi=\Psi(L_Y\otimes1)$ (L3 item 3).

The formula for $\rho_z$ makes sense for $t\in\operatorname{Hom}(d'w,w\,d)$ with any object $w$. For such $t$ put
$$
[t]_c=\sum_{\beta\in{\rm ONB}(c,w)}(\beta^*\otimes1_d)\,t\,(1_{d'}\otimes\beta)\in\operatorname{Hom}(d'c,c\,d),\qquad c\in\mathrm{Irr},
$$
so $[t]\in H_{d'}(d)$. For $t\in H_{d'}(d)$ set $\rho_z(t)=\sum_c\rho_z(t_c)$ and $\tau_t=\sum_c\tau_{t_c}$.

## 2. Results

**L6.** Let $d,d',d'',X$ be objects.

1. *Ψ is onto.* $\Psi\colon\bigoplus_zK_z(X)\otimes M^d_z\to H_d(X)$ is unitary.
2. *Transform.* For $t\in H_{d'}(d)$, $\psi\in M^d_z$ and $\psi'\in M^{d'}_z$,
$$
\langle\psi',\rho_z(t)\psi\rangle=\frac D{d_z}\,\big\langle\Psi(\psi^*\otimes\psi'),\tilde t\big\rangle_{H_{d'}(d)},\qquad\tilde t_c=t_c/\sqrt{d_c}.
$$
Hence $\|\tilde t\|^2=\sum_z\frac{d_z}{D^2}\|\rho_z(t)\|_{\rm HS}^2$, and $\rho=\bigoplus_z\rho_z$ is a linear bijection $H_{d'}(d)\to\bigoplus_z\operatorname{Hom}(M^d_z,M^{d'}_z)$. Moreover $\rho_z([t])=\rho_z(t)$ for $t\in\operatorname{Hom}(d'w,w\,d)$.
3. *Product.* For $u\in H_{d''}(d')$ and $t\in H_{d'}(d)$ define $u\star t\in H_{d''}(d)$ by
$$
(u\star t)_v=\sum_{b,c\in\mathrm{Irr}}\ \sum_{\alpha\in{\rm ONB}(v,bc)}(\alpha^*\otimes1_d)(1_b\otimes t_c)(u_b\otimes1_c)(1_{d''}\otimes\alpha).
$$
Then $\rho_z(u\star t)=\rho_z(u)\rho_z(t)$ and $\tau_u\tau_t=\tau_{u\star t}$. The product is associative and $1_d\in\operatorname{Hom}(d\,1,1\,d)$ is its unit.
4. *Adjoint.* For $t\in\operatorname{Hom}(d'c,c\,d)$ put
$$
t^\#=(1_{\bar c\,d'}\otimes\bar R_c^*)(1_{\bar c}\otimes t^*\otimes1_{\bar c})(R_c\otimes1_{d\bar c})\in\operatorname{Hom}(d\,\bar c,\bar c\,d'),
$$
and extend antilinearly to $H_{d'}(d)\to H_d(d')$ through $[\,\cdot\,]$. Then $\rho_z(t^\#)=\rho_z(t)^*$ and $\tau_{t^\#}=\tau_t^*$, with no dimension factor. In particular $1_c^\#=1_{\bar c}$.
5. *Blocks and endpoints.* For a finite set $S$ of objects the space $\mathrm{Tube}_S=\bigoplus_{d,d'\in S}H_{d'}(d)$ with $\star$ and $\#$ is a C\*-algebra. The map $\rho$ is a \*-isomorphism onto $\bigoplus_z\operatorname{End}\big(\bigoplus_{d\in S}M^d_z\big)$. For orthonormal bases on both sides its matrix units are
$$
\big(E^z_{\psi',\psi}\big)_c=\frac{d_c}{D^2}(1_c\otimes\psi^*)\,e_c\,(\psi'\otimes1_c),\qquad\rho_{z'}\big(E^z_{\psi',\psi}\big)=\delta_{zz'}\,|\psi'\rangle\langle\psi| ,
$$
for $\psi\in M^d_z$ and $\psi'\in M^{d'}_z$. When $M_z^d$ is nonzero, the minimal central projection in the single-seam corner at $d$ is $P^{(d)}_z=\sum_iE^z_{\psi_i,\psi_i}$ over an ONB of $M^d_z$. For simple $d$ and isometries $\iota_i\colon d\to Fz$ with $\sum_i\iota_i\iota_i^*$ the $d$-isotypic projection,
$$
\big(P^{(d)}_z\big)_c=\frac{d_c\,d_z}{d_d\,D^2}\sum_i(1_c\otimes\iota_i^*)\,e_c\,(\iota_i\otimes1_c).
$$
On a ring, $\tau_t=\Psi(\bigoplus_z1_{K_z(X)}\otimes\rho_z(t))\Psi^*$. So $\tau_{E^z_{\psi',\psi}}$ carries the $z$ block of $H_d(X)$ to that of $H_{d'}(X)$ by $1\otimes|\psi'\rangle\langle\psi|$ and kills every other block. It is zero exactly when $K_z(X)=0$. The kernel of $t\mapsto\tau_t$ on $H_{d'}(d)$ is the sum of the blocks with $K_z(X)=0$. Every $\tau_t$ intertwines postcomposition by morphisms of words, the two seam moves $T$ and the Hamiltonians $H_{d,N},H_{d^\prime,N}$ of L3 item 4.
6. *Fibonacci.* Take $\mathcal C=\mathrm{Fib}$, $S=\{1,\tau\}$, and order $Z(\mathrm{Fib})$ as $(1,1),(\tau,1),(1,\tau),(\tau,\tau)$ with $F$ giving $1,\tau,\tau,1\oplus\tau$. Then $\dim M^1_z=1,0,0,1$ and $\dim M^\tau_z=0,1,1,1$, so $\mathrm{Tube}_S\cong\mathbb C^3\oplus M_2(\mathbb C)$, of dimension $7=2+3+1+1$.
   - Every tube from $d=1$ to $d'=\tau$ is a multiple of one endpoint $E=E^{(\tau,\tau)}_{\psi',\psi}$, since $H_\tau(1)=\operatorname{Hom}(\tau\tau,\tau)$ is one-dimensional. It annihilates the $(1,1)$ block of $H_1(X)$ for every $X$. Two free endpoints compose to $E^\#\star E=P^{(1)}_{(\tau,\tau)}=1_1-P^{(1)}_{(1,1)}$ for unit $\psi,\psi'$.
   - $P^{(1)}_{(1,1)}=(\varphi^{-1}1_1+1_\tau)/\sqrt5$, and $1_\tau\star1_\tau=1_1+1_\tau$.
   - In the orthonormal path basis of the ordinary ring, $\tau_{1_\tau}$ has as entries the products of unitary recoupling coefficients, with no dimension factor. The unitary $f_a\mapsto\sqrt{d_a}f_a$ carries it to the verification formula of [L1 §2](golden-lines.md#2-a-closed-line-and-a-wavelet). Given L1's identification of that formula with $D_L$, $D_L=\tau_{1_\tau}$ and $P_{\rm disk}=\tau_{P^{(1)}_{(1,1)}}$.
   - The pinned junction $C_i$ of [L1 §3](golden-lines.md#3-cutting-the-line) is not $\tau_t$ for any tube $t$, for rings of length $L\ge2$.

## 3. Proofs

**Lemma 0 (partial traces).** For $m\colon A\,w\to B\,w$ the trace identity is $\mathrm{Tr}_{Aw}\big((y\otimes1_w)m\big)=\mathrm{Tr}_A\big(y\,\mathrm{ptr}_w(m)\big)$ for all $y\colon B\to A$, and this identity determines $\mathrm{ptr}_w(m)$. Consequently $\mathrm{ptr}_c\big((1\otimes g)h\big)=\mathrm{ptr}_w\big(h(1\otimes g)\big)$ for $h\colon A\,c\to B\,w$ and $g\colon w\to c$.

*Proof.* The identity is (P) of A1 with interchange. The pairing $\mathrm{Tr}_A(yx)$ is nondegenerate because $\mathrm{Tr}(x^*x)>0$ for $x\ne0$. For the sliding rule, $\mathrm{Tr}_{Ac}\big((y\otimes1_c)(1\otimes g)h\big)=\mathrm{Tr}_{Ac}\big((1_A\otimes g)(y\otimes1_w)h\big)=\mathrm{Tr}_{Aw}\big((y\otimes1_w)h(1_A\otimes g)\big)$ by cyclicity. Both sides then pair equally with every $y$. $\square$

**Item 1.** $\Psi$ is isometric, so for every pair $(d,X)$
$$
n(d,X):=\sum_z\dim M^d_z\dim K_z(X)\le\dim H_d(X).
$$
Both sides are additive in $d$ and in $X$. Weight the simple pairs by $d_dd_X>0$. For any object $W$, $\sum_{X\in\mathrm{Irr}}d_X\dim\operatorname{Hom}(W,X)=d_W$. Bending $a$ gives $\dim\operatorname{Hom}(da,aX)=\dim\operatorname{Hom}(\bar a\,d\,a,X)$ (L3 §1). Hence
$$
\sum_{d,X}d_dd_X\dim H_d(X)=\sum_d d_d\sum_a d_{\bar ada}=\sum_dd_d^2\sum_ad_a^2=D^4 .
$$
On the other side $\dim M^d_z=\dim\operatorname{Hom}(Fz,d)$, so $\sum_{d,X}d_dd_X\,n(d,X)=\sum_zd_{Fz}^2$. The standard dimensions are a character of the fusion ring that is positive on simples. By [ENO, Lemma 8.3, p. 30](https://arxiv.org/pdf/math/0203060#page=30) such a character is unique, so it is $\mathrm{FPdim}$. The same lemma applies to $z\mapsto d_{Fz}$ on the fusion ring of $Z(\mathcal C)$, since $F$ is a tensor functor and $Fz\ne0$. So $d_{Fz}=\mathrm{FPdim}(z)$, and $\sum_zd_{Fz}^2=\mathrm{FPdim}\,Z(\mathcal C)=\mathrm{FPdim}(\mathcal C)^2=D^4$ by [ENO, Prop. 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32). [DMNO, Eq. (8), p. 5](https://arxiv.org/pdf/1009.2117#page=5) states the same equality. The weighted sums of the termwise inequalities are equal and the weights are positive. Hence $n(d,X)=\dim H_d(X)$ for simple $d,X$, then for all objects by additivity, and the isometry $\Psi$ is unitary. $\square$

**Item 2.** Let $\psi\in M^d_z$, $\psi'\in M^{d'}_z$ and $c\in\mathrm{Irr}$. By Lemma 0 with $y=\psi'^*$,
$$
d_z\langle\psi',\rho_z(t_c)\psi\rangle=\mathrm{Tr}_{d'c}\big((\psi'^*\otimes1_c)e_c^*(1_c\otimes\psi)t_c\big).
$$
Here $\psi^*\in K_z(d)$, and $\Psi(\psi^*\otimes\psi')_c=\frac{\sqrt{d_c}}D(1_c\otimes\psi^*)e_c(\psi'\otimes1_c)$. Its adjoint is $\frac{\sqrt{d_c}}D(\psi'^*\otimes1_c)e_c^*(1_c\otimes\psi)$, so the right side summed over $c$ is $D\langle\Psi(\psi^*\otimes\psi'),\tilde t\rangle$. This proves the identity.

For the bijection, take ONBs $\psi_i$ of $M^d_z$ and $\psi'_j$ of $M^{d'}_z$. Since $\langle\psi^*,\phi^*\rangle_{K}=\mathrm{Tr}_d(\phi^*\psi)=d_z\langle\phi,\psi\rangle$, the $k_i=\psi_i^*/\sqrt{d_z}$ form an ONB of $K_z(d)$. By item 1 with $X=d$, the vectors $\Psi(k_i\otimes\psi'_j)$ over $z,i,j$ form an ONB of $H_{d'}(d)$. The identity says that the coefficient of $\tilde t$ on that vector is $\frac{\sqrt{d_z}}D\langle\psi'_j,\rho_z(t)\psi_i\rangle$. So $\tilde t\mapsto\bigoplus_z\frac{\sqrt{d_z}}D\rho_z(t)$ is unitary onto $\bigoplus_z\operatorname{Hom}(M^d_z,M^{d'}_z)$ with the Hilbert–Schmidt norm. Surjectivity alone also follows from the matrix units of item 5, which use only (E). Injectivity is equivalent to $\Psi$ being onto at $X=d$.

For $[t]$, write $m=e_w^*(1_w\otimes\psi)t$. Naturality $e_w(1\otimes\beta)=(\beta\otimes1)e_c$ gives $e_c^*(1_c\otimes\psi)(\beta^*\otimes1_d)=(1\otimes\beta^*)e_w^*(1_w\otimes\psi)$. So $\rho_z([t])\psi=\sum_{c,\beta}\mathrm{ptr}_c\big((1\otimes\beta^*)m(1\otimes\beta)\big)=\sum_{c,\beta}\mathrm{ptr}_w\big(m(1\otimes\beta\beta^*)\big)=\mathrm{ptr}_w(m)$ by the sliding rule. $\square$

**Item 3.** Let $u\in\operatorname{Hom}(d''b,b\,d')$, $t\in\operatorname{Hom}(d'c,c\,d)$ and $n=e_c^*(1_c\otimes\psi)t$, so $\rho_z(t)\psi=\mathrm{ptr}_c(n)$. Interchange gives $1_b\otimes\mathrm{ptr}_c(n)=\mathrm{ptr}_c(1_b\otimes n)$, and $\mathrm{ptr}_c$ commutes with pre- and postcomposition by maps of the form $g\otimes1_c$. Apply Lemma 0 twice, first over $b$ and then over $c$. For every $y\colon Fz\to d''$,
$$
\mathrm{Tr}_{d''}\big(y\,\rho_z(u)\rho_z(t)\psi\big)=\mathrm{Tr}_{d''bc}\big((y\otimes1_{bc})(e_b^*\otimes1_c)(1_b\otimes e_c^*)(1_{bc}\otimes\psi)(1_b\otimes t)(u\otimes1_c)\big).
$$
Multiplicativity gives $(e_b^*\otimes1_c)(1_b\otimes e_c^*)=e_{bc}^*$. By Lemma 0 for $w=bc$, $\rho_z(u)\rho_z(t)=\rho_z(s)$ with $s=(1_b\otimes t)(u\otimes1_c)\in\operatorname{Hom}(d''\,bc,bc\,d)$. By item 2, $\rho_z(s)=\rho_z([s])$, and $[s]$ is the displayed $u\star t$. Bilinearity extends this to all of $H_{d''}(d')\times H_{d'}(d)$.

By (τ), $\tau_u\tau_t\Psi=\Psi(1\otimes\rho(u)\rho(t))=\tau_{u\star t}\Psi$, and $\Psi$ is onto. Associativity follows by pulling back through the injective $\rho$. For the unit, $e_1=1$ gives $\rho_z(1_d)=1$. $\square$

**Item 4.** *Adjoint of the matrix.* By Lemma 0 and cyclicity,
$$
d_z\langle\rho_z(t)\psi,\psi'\rangle=\overline{\mathrm{Tr}_{d'c}\big((\psi'^*\otimes1)e_c^*(1\otimes\psi)t\big)}=\mathrm{Tr}_{cd}\big((1_c\otimes\psi^*)e_c(\psi'\otimes1_c)t^*\big)=\mathrm{Tr}_d(\psi^*Y),
$$
using $\mathrm{Tr}_{cd}=\mathrm{Tr}_d\circ\mathrm{ptr}^L_c$ from (P). Here
$$
Y=(R_c^*\otimes1_{Fz})\big(1_{\bar c}\otimes e_c(\psi'\otimes1_c)t^*\big)(R_c\otimes1_d)\in M^d_z .
$$
Hence $\rho_z(t)^*\psi'=Y$.

*Bent tube.* Use $R_c$ as the standard solution $\bar R_{\bar c}$, so $\mathrm{ptr}_{\bar c}(m)=(1\otimes R_c^*)(m\otimes1_c)(1\otimes R_c)$. In $(t^\#\otimes1_c)(1_d\otimes R_c)$ the cap $\bar R_c^*$ meets the cup $R_c$ in the zigzag $(\bar R_c^*\otimes1_c)(1_c\otimes R_c)=1_c$. So $(t^\#\otimes1_c)(1_d\otimes R_c)=(1_{\bar c}\otimes t^*)(R_c\otimes1_d)$ and
$$
\rho_z(t^\#)\psi'=(1_{Fz}\otimes R_c^*)(e_{\bar c}^*\otimes1_c)\big(1_{\bar c}\otimes(\psi'\otimes1_c)t^*\big)(R_c\otimes1_d).
$$
It remains to show $(1_{Fz}\otimes R_c^*)(e_{\bar c}^*\otimes1_c)=(R_c^*\otimes1_{Fz})(1_{\bar c}\otimes e_c)$ as maps $\bar c\,Fz\,c\to Fz$. Its adjoint is $(e_{\bar c}\otimes1_c)(1_{Fz}\otimes R_c)=(1_{\bar c}\otimes e_c^*)(R_c\otimes1_{Fz})$. This follows from naturality on $R_c\colon1\to\bar cc$, which gives $e_{\bar cc}(1\otimes R_c)=R_c\otimes1$, together with multiplicativity and unitarity. It is the identity used in L3 item 3. So $\rho_z(t^\#)=Y=\rho_z(t)^*$. Reducing by $[\,\cdot\,]$ does not change $\rho$ (item 2). Then $\tau_{t^\#}=\Psi(1\otimes\rho(t)^*)\Psi^*=\tau_t^*$. For $t=1_c$ the zigzag gives $1_c^\#=1_{\bar c}$. $\square$

**Item 5.** By items 2 to 4, $\rho$ is a bijective, multiplicative and \*-preserving map onto a direct sum of full matrix algebras. So $\mathrm{Tube}_S$ is a C\*-algebra with the transported norm. For the matrix units, let $\phi\in M^d_{z'}$. Then $\rho_{z'}(E^z_{\psi',\psi})\phi=D^{-2}\sum_cd_c\,\mathrm{ptr}_c\big(e'^*_c(1_c\otimes\phi\psi^*)e_c\big)\psi'$. By (E) with $x=\phi\psi^*\colon Fz\to Fz'$ this equals $\delta_{zz'}d_z^{-1}\mathrm{Tr}_{Fz}(\phi\psi^*)\psi'=\delta_{zz'}\langle\psi,\phi\rangle\psi'$. This uses only (E), not item 1. For simple $d$, put $\psi_i=\sqrt{d_z/d_d}\,\iota_i$, which is an ONB of $M^d_z$. The action on rings is (τ) with $\Psi$ unitary, extended by linearity. The kernel statement follows because $1_{K_z(X)}\otimes A=0$ iff $K_z(X)=0$ or $A=0$. Word maps act as $\Psi(t\otimes1)\Psi^*$ (L3 item 2), and $T$ and $H_{d,N}$ act as $\Psi((\cdot)\otimes1)\Psi^*$ (L3 items 3 and 4). These commute with $\Psi(1\otimes\rho(t))\Psi^*$. $\square$

**Item 6.** The dimensions of $M^d_z=\operatorname{Hom}(d,Fz)$ can be read off the list of $Fz$. Directly, $\dim H_1(1)=2$, $\dim H_\tau(\tau)=1+2$, $\dim H_\tau(1)=\dim\operatorname{Hom}(\tau\tau,\tau)=1$ and $\dim H_1(\tau)=1$. Only $z=(\tau,\tau)$ has $M^1_z\ne0\ne M^\tau_z$, so $H_\tau(1)$ is the single matrix unit, and it vanishes on the $(1,1)$ block by item 5. Then $E^\#\star E=E^{(\tau,\tau)}_{\psi,\psi}=P^{(1)}_{(\tau,\tau)}$. For $z=(1,1)$, $Fz=1$, $d_z=1$ and $e=1$, and $D^2=1+\varphi^2=\varphi\sqrt5$. The projection formula gives $1/(\varphi\sqrt5)=\varphi^{-1}/\sqrt5$ at $c=1$ and $\varphi/(\varphi\sqrt5)=1/\sqrt5$ at $c=\tau$. In $1_\tau\star1_\tau$ each $v\subset\tau\tau$ contributes $\sum_\alpha\alpha^*\alpha=1_v$.

*Loop.* Let $p_x$ be the path vector with isometric vertices, $x=(x_0,\dots,x_L=x_0)$, so $\|p_x\|^2=d_{x_0}$ and $e_x=p_x/\sqrt{d_{x_0}}$ is orthonormal. In $(\gamma^*\otimes1)(1_\tau\otimes p_x)\gamma$, push the $\tau$ line through the $L$ vertices one at a time. Each step is a unitary change of fusion basis. The final contraction $\gamma^*\gamma''$ is $\delta_{y_0b}$, since Fibonacci multiplicities are at most one. So the result is $\sum_y\big(\prod F\big)p_y$ with $y_0=y_L=b$. The weight $\sqrt{d_a/d_b}$ of L3 item 5 cancels the path norms, so $\tau_{1_\tau}e_x=\sum_y(\prod F)e_y$. The map $f_a\mapsto\sqrt{d_a}f_a$ is unitary onto the inner product $\sum_ad_a^{-1}\mathrm{Tr}(f_a^*f'_a)$, in which the $p_x$ are orthonormal. It turns the weight $\sqrt{d_a/d_b}$ into $1$, which is L1's formula $\sum_{a,v}(v^*\otimes1)(1_\tau\otimes f_a)v$. The index placement of the $F$ entries in `_entry` is L1's and was not rechecked here.

*Pinned junction.* For $d=1$ and one Fibonacci strand per cell, L3 item 3 makes $T$ the cyclic shift $x\mapsto(x_1,\dots,x_L,x_1)$ of orthonormal paths. The coefficient is $\sqrt{d_a/d_b}\cdot\sqrt{d_b/d_a}=1$. Suppose $C_i=\tau_t$. Then $C_i^*C_i=\tau_{t^\#\star t}$ commutes with $T$ by item 5. By L1, $C_i^*C_i$ is the test $x_i=\tau$, and $T$ conjugates it to the test at a neighbouring gap. For $L\ge2$ a path with one unit height and all other heights $\tau$ distinguishes the two gaps, so this is a contradiction. $\square$

## 4. Endpoints before pinning

A free endpoint between seams $d$ and $d'$ is an element of $H_{d'}(d)$. By item 5 its indices are a puncture label $z$, a junction $\psi\in M^d_z$ on the incoming side and a junction $\psi'\in M^{d'}_z$ on the outgoing side. The matrix unit $E^z_{\psi',\psi}$ has its incoming and outgoing indices in $M_z^d$ and $M_z^{d'}$. In the morphism written from right to left in item 5 the strand starts at $d'$, enters $Fz$ by $\psi'$, crosses $c$ by $e_c$ with weight $d_c/D^2$ and exits at $d$ by $\psi^*$. This reversal comes from using the source of the path Hom space for the seam. The induced operator on multiplicities goes from $d$ to $d'$. Three kinds of loss are visible at finite size.

- *Absent on the seam.* If $M^{d'}_z=0$, every tube $d\to d'$ annihilates the $z$ block of $H_d(X)$. For Fibonacci the neutral block $(1,1)$ has no image in the $\tau$ seam. So a free endpoint kills the disk block, and a pair of free endpoints is $1-P_{\rm disk}$.
- *Absent on the ring.* If $K_z(X)=0$, the block $z$ of the tube algebra acts as zero on $H_d(X)$, although $E^z\ne0$ in $\mathrm{Tube}_S$. For Fibonacci rings with $L\ge2$ all four $K_z(\tau^L)$ are nonzero, with dimensions $p,q,q,p+q$. For the one-strand word $X=\tau$ the block $(1,1)$ is absent.
- *Pinning.* Tubes commute with $T$, so a free endpoint is not localised. The pinned junction of L1 is localised and is not a tube. On the full paths, L1 finds that pinned strings can reach the charged eigenspace from the disk. Free endpoints never act on the disk block at all. Relating the two, for example by averaging $T^{-j}C_iT^j$ over $j$, is not done here.

## 5. Finite and continuum statements

Everything above is an identity of maps at fixed finite $X$, or a dimension count. Two consequences hold uniformly in the length $N$. The matrices $\rho_z(t)$ do not depend on $N$ or on $X$. Tubes commute exactly with every $H_{d,N}$ and with every morphism of words, including cup insertion and gates that are polynomials in bonds. So on each $H_{d,N}$ spectral subspace the tube algebra acts as the same fixed matrices on the multiplicities $M^d_z$. For sectorwise comparison maps tensored with identity on the multiplicity spaces, the same finite matrices intertwine those maps. Whether the actual refinement is of this form requires a check. That limit, the survival of any particular block at finite energy and the transport through wavelets in [L2](golden-lines.md#4-physical-endpoints-and-actual-boundaries) are not addressed. Nothing here is a continuum statement.

## 6. What this does not do

- Identification with the tube algebra of Ocneanu, Izumi or Müger in their normalisation is not checked. The product here is the one carried by $\tau$ on seam spaces.
- The \*-structure uses unitary half-braidings and standard solutions. Nonunitary or non-spherical inputs are not treated.
- Item 6's equality $D_L=\tau_{1_\tau}$ rests on L1's identification of its verification formula with the matrix $D_L$. It has no new numerical test.
- No local seam bond, module boundary, junction dressing or scaling limit is constructed.
