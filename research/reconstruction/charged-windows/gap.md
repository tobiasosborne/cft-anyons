# Do low charges and a neutral gap force a simple joint ground?

*PR165 · 23 December 2026 · Claude Opus 5.6. [Guide, scope and limits](README.md) · [Light charges, PR164](light.md)*

**Question.** Let a local rule have bounded heat, and let every excited level of the unit puncture be at least $\Delta$ at sizes near $n$. Which **upper** bounds on the charged levels at size $n$ exclude a second ground state in some puncture?

**Answer.** The bound $\frac12\Delta-\varepsilon$ on the lowest level of every charge does. Then the joint ground at size $n$ is simple, with a gap that depends only on $\mathcal C$, $E$, $\Delta$, $\varepsilon$ and the relative width of the window of sizes. So the lower bounds on all charged levels that PR151 needs follow from upper bounds on them and one neutral gap.

**Key insight.** Cut the ring along a diameter and read a state of charge $w$ as an operator $X$ between half rings. Reflection positivity gives $2\langle X,TX\rangle\le\langle|X^*|,T|X^*|\rangle+\langle|X|,T|X|\rangle$, and $|X^*|$ is **neutral**. If $X$ has almost no energy, the neutral gap forces $|X^*|$ to be the vacuum density $h$. So $X\approx hv$ with a contraction $v$ on half the ring, and $v$ can also be taken on an arc slightly shorter than half. That fixed margin lets the half ring be moved while a test operator stays in its complement. An exponential sum with few terms that is constant for small rotations is constant for all rotations, by Turán's inequality. This makes the product of nearly degenerate states commutative.

**Hypotheses.** The heat bound, the neutral gap and the bound on the charged levels are hypotheses. They are proved for no rule here. No simple joint ground, conformal limit, bound on momenta or primitivity of the rule is assumed.

---

## 1. Inputs

$\mathcal C$, $Z(\mathcal C)$, $\mathcal D$, $\Theta$, $T_{p,n}$, $\lambda_n$, $\varepsilon_m$, $\kappa$, $U$, $\ell_p$ and *levels* are those of [PR164 §1](light.md#1-inputs-and-notation). For an object $w=\bigoplus p$ of $Z(\mathcal C)$, $T_{w,n}$ acts on $K_{w,n}=\operatorname{Hom}_{\mathcal C}(F(w),u^{2n})$ by postcomposition with the same coupons. Through isometries $p\to w$ it is a direct sum of copies of the $T_{p,n}$. Put $\hat T=T/\lambda_n$ at size $n$. All traces are the categorical ones of [A1 §1](../../annulus-lattice.md#1-setting), $\langle X,Y\rangle=\operatorname{Tr}X^*Y$, $\|X\|_2^2=\langle X,X\rangle$, and $\|X\|$ is the operator norm. For $X\in\operatorname{Hom}(F(w)\otimes V,V')$ put
$$
 |X|=(X^*X)^{1/2}\in\operatorname{End}(F(w)\otimes V),\qquad|X^*|=(XX^*)^{1/2}\in\operatorname{End}(V').
$$
Identity morphisms are often omitted.

**Rule.** $u$ is symmetrically self-dual with $uu$ generating and containing $1$, $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$, and $T_n\ne0$ for all even $n\ge4$, as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). $T=A^{1/2}BA^{1/2}$ with the coupons of $A$ inside cells and those of $B$ across the bonds between cells. One rule is used at all sizes that enter one application of G1–G3.

**Hypotheses at an even size $n$**, for given $E,\Delta>0$ and $0<\alpha_*\le1$:

- **(H1)** $\varepsilon_m\le E$ for all $m\in2\mathcal N$ with $m\le8n$. This is (Heat) of PR164 with horizon $4n$.
- **(H2)** For every even $m\in[n,(1+\alpha_*)n]$ the level $0$ is simple in $T_{1,m}$ and every other level of $T_{1,m}$ is at least $\Delta$.
- **(H3$_\varepsilon$)** $0<\varepsilon\le\frac12\Delta$, and every $r\in\operatorname{Irr}Z(\mathcal C)$ has $\ell_r(n)\le\frac12\Delta-\varepsilon$. Equivalently, for each $r$ some nonzero $Y\in K_{r,n}$ has $\langle Y,\hat T^{\,n}Y\rangle\ge e^{-(\frac12\Delta-\varepsilon)}\|Y\|_2^2$.

| Imported result | Statement used |
|---|---|
| [A1, A2](../../annulus-lattice.md#2-results) | unitary bending, half-braiding at the seam, algebras of arcs, the rotation $U$ by one cell and $U^n=\theta_w$ on $K_{w,n}$, acting on the source |
| [A24.1](../../turned-strip.md#1-the-cut) | the quarter turn $S$ of $\operatorname{End}(uu)$ |
| [PR151 VR0(ii),(iv)](../vacuum-return/closed.md#1-families-of-transfers) | $\lambda_n=\lVert T_{1,n}\rVert=\lVert \bigoplus_pT_{p,n}\rVert$, the rule |
| [PR151 VR5](../vacuum-return/limits.md#2-the-joint-test) | the joint test. Used in G9 only |
| [PR164 L0, L1](light.md#l0-bounds-from-the-heat) | $\chi(s)=\Lambda_s-fs$ is convex, nonincreasing and in $[0,K/s]$ for $s\le4n$, the bound on $Q_n(m)$, Turán's inequality |
| Davydov, Müger, Nikshych and Ostrik, [arXiv:1009.2117](https://arxiv.org/pdf/1009.2117#page=15) | Definition 3.1, p. 7 (étale means commutative and separable), Definition 3.12, p. 11 (local module), surjectivity of $X\mapsto X\otimes A$, p. 10, and Corollary 3.32, p. 15. For connected étale $A$ in a nondegenerate braided $\mathcal B$, $\operatorname{FPdim}(\mathcal B_A^{\rm loc})=\operatorname{FPdim}(\mathcal B)/\operatorname{FPdim}(A)^2$. Used in G8 only |

**Which operator acts where.** Let the ring be cut into an arc $I$ with word $V$ and its complement $I'$ with word $V'$, and let the seam with the puncture strand be the cut from $I'$ to $I$. After bending the word of $I'$ to the source, a vector is $Y\in\operatorname{Hom}(F(w)\otimes V',V)$.

| Object | Type | Meaning |
|---|---|---|
| $\lvert X^*\rvert$ | $\operatorname{End}(V)$ | a **neutral** vector on the ring made of $I$ and its mirror image |
| $\lvert X\rvert$ | $\operatorname{End}(F(w)\otimes V')$ | a vector on the ring made of $I'$ and its mirror image, with puncture $\bar w\otimes w$ |
| $q\in\operatorname{Hom}(F(p)\otimes V,V)$ | $Y\mapsto q(1_{F(p)}\otimes Y)$ | an operator of charge $p$ on $I$. It takes puncture $w$ to $p\otimes w$ |
| $P\in\operatorname{Hom}(F(r)\otimes V',V')$ | $Y\mapsto Y(1_{F(w)}\otimes P)$ | an operator of charge $r$ on $I'$. It takes puncture $w$ to $w\otimes r$ |

The last two actions commute **exactly**, by associativity of composition, and the charges come out in the order $p\otimes w\otimes r$. In the polar products below, $u^*v$ is always composed inside $\operatorname{Hom}(F(w)\otimes V',V')$, so it is an operator on $I'$.

---

## 2. Exact statements at finite size

Let $n=a+b$ with numbers of cells $a,b\ge1$, and cut the ring at two bonds between cells, $V_a=u^{2a}$, $V_b=u^{2b}$. $T^m_{w,n}$ denotes the diagram of $m$ steps of the two layers at any size $n\ge2$. The spectral notation $\lambda_n$ and VR0(ii) are used at sizes in $\mathcal N$ only. Bending $V_b$ gives a unitary $K_{w,n}\cong\operatorname{Hom}(F(w)\otimes V_b,V_a)$, by A1 item 1 and the trace identities (P) there.

### G1. The reflection form

**Output G1.** *For $m\ge1$ there are an object $c$, and for each $a\ge1$ a morphism $K_a\colon V_a\to\bar c\otimes V_a\otimes c$ depending on $a$, $m$ and the rule only, such that for all $a,b\ge1$, $n=a+b$, all $w$ and $X\in\operatorname{Hom}(F(w)\otimes V_b,V_a)$*
$$
 T^m_{w,n}(X)=K_a^*\,(1_{\bar c}\otimes X\otimes1_c)\,K_b^{(w)},\qquad K_b^{(w)}=(e^{w}_{\bar c}\otimes1_{V_b\otimes c})(1_{F(w)}\otimes K_b),
$$
*where $e^w_{\bar c}\colon F(w)\bar c\to\bar cF(w)$ is the half-braiding.*

**⟨1⟩1.** Let $g=F^{1/2}$, $c_0=uu$ and identify $\bar u=u$. The half coupons
$$
 H_R=(1_u\otimes g)(R_u\otimes1_u)\colon u\to u\,c_0,\qquad H_L=(H_R^*)^\vee\colon u\to\bar c_0\,u
$$
satisfy $F=(H_R^*\otimes H_L^*)(1_u\otimes\bar R_{c_0}\otimes1_u)$.

**Proof.** $H_L^*=H_R^\vee$. By (T) of A1 the factor $g^\vee$ in $H_R^\vee$ moves through the cup $\bar R_{c_0}$ and becomes $g$ on the leg $c_0$, before the $g^*$ in $H_R^*$. What remains is $g^*g$ with two bends of the strand $u$, a cap on the left and a cup on the right. These are the bends in the inverse of the quarter turn, A24.1 ⟨1⟩1. So the right side is $S^{-1}(g^*g)=S^{-1}(F)=F$.

**⟨1⟩2.** Let $D_a\colon V_a\to\bar c_0V_ac_0$ apply $H_L$ to the first and $H_R$ to the last strand of $V_a$, let $A_a$ be the product of the coupons inside the $a$ cells and $B_a^{\rm int}$ that of the coupons across the $a-1$ inner bonds. Put
$$
 K_{a}^{(1)}=(1\otimes A_a^{1/2}B_a^{\rm int}\otimes1)\,D_a\,A_a^{1/2}\colon V_a\to\bar c_0V_ac_0 .
$$
In one step $T$ the part on the arc with word $V_a$ acts on $X$ from the left by $K_a^{(1)*}$. The part on the arc with word $V_b$, bent to the source, acts from the right by $K_b^{(1)}$, up to the passage of the puncture strand.

**Proof.** Expand the two coupons of $B$ across the cuts by ⟨1⟩1. The strands $u$ at the ends of the arc meet no coupon of $B_a^{\rm int}$. This gives $A_a^{1/2}D_a^*(1\otimes B_a^{\rm int}A_a^{1/2}\otimes1)$ on the target arc. On the other arc the transpose reverses the order of composition and of the word. It exchanges the half coupons, $(H_R^*)^\vee=H_L$ and $(H_L^*)^\vee=H_R$. It takes a coupon $G\in\operatorname{End}(uu)$ to its rotation by $\pi$, which is $S^2(G)$. Rotation by $\pi$ is an anti-automorphism of $\operatorname{End}(uu)$ that commutes with the adjoint, and $S^2(F)=F$. So $S^2(F^{1/2})$ is a positive square root of $F$ and equals $F^{1/2}$.

**⟨1⟩3.** The puncture strand contributes the factor $e^w_{\bar c_0}$ in each step.

**Proof.** One cut is at the seam. There the strand $c_0$ passes the puncture by $(e^w_{c_0})^*$, as in A52.1 ⟨1⟩2 ⟨2⟩1. By naturality of $e^w$ at $R_{c_0}\colon1\to\bar c_0c_0$ and multiplicativity,
$$
 (e^w_{\bar c_0}\otimes1_{c_0})(1_{F(w)}\otimes R_{c_0})=(1_{\bar c_0}\otimes(e^w_{c_0})^*)(R_{c_0}\otimes1_{F(w)}).
$$
So it can be moved to the strand $\bar c_0$ on the source arc. The other cut does not meet the puncture strand.

**⟨1⟩4. QED.** Compose $m$ steps. $K_a$ is the composite of $m$ factors $K_a^{(1)}$ with nested side strands, $c=c_0^{\otimes m}$, and multiplicativity of $e^w$ gives the single factor $e^w_{\bar c}$.

**Output G1.1.** *(i) $T^m_{1,2a}$ acts on $\operatorname{End}(V_a)$ by $Y\mapsto K_a^*(1\otimes Y\otimes1)K_a$. (ii) Identify $K_{\bar w\otimes w,2b}$ isometrically with $\operatorname{End}(F(w)\otimes V_b)$ by moving the strand $F(\bar w)$ from the source to the target. Then $T^m_{\bar w\otimes w,2b}$ acts by $Y\mapsto K_b^{(w)*}(1\otimes Y\otimes1)K_b^{(w)}$.*

**⟨1⟩1.** (i) holds.

**Proof.** G1 with $b=a$ and $w=1$.

**⟨1⟩2.** (ii) holds.

**Proof.** G1 for the puncture $\bar w\otimes w$, both arcs of $b$ cells, has the factor $e^{\bar w\otimes w}_{\bar c}=(e^{\bar w}_{\bar c}\otimes1)(1\otimes e^w_{\bar c})$. The bend inserts $\bar R_{F(w)}$. By naturality there,
$$
 (1_{F(w)}\otimes e^{\bar w}_{\bar c})(\bar R_{F(w)}\otimes1_{\bar c})=((e^w_{\bar c})^*\otimes1_{F(\bar w)})(1_{\bar c}\otimes\bar R_{F(w)}).
$$
So the passage of $\bar w$ becomes $(e^w_{\bar c})^*$ on the target, which completes $K_b^*$ to $K_b^{(w)*}$. The bend is isometric by (P) of A1.

**⟨1⟩3. QED.** Steps ⟨1⟩1–2.

### G2. The neutral bound

**Output G2.** *Let $a,b\ge1$, $n=a+b$ and $n,2a,2b\in\mathcal N$. For $X\in\operatorname{Hom}(F(w)\otimes V_b,V_a)$, $m\ge1$ and $t>0$,*
$$
 2\operatorname{Re}\langle X,T_n^mX\rangle\le t\,\langle|X^*|,T_{2a}^m|X^*|\rangle+t^{-1}\langle|X|,T_{2b}^m|X|\rangle\le t\,\langle|X^*|,T_{2a}^m|X^*|\rangle+t^{-1}\lambda_{2b}^m\|X\|_2^2 .\tag{1}
$$
*Here $|X^*|$ is a vector of the **unit** puncture at size $2a$, and $|X|$ one of the puncture $\bar w\otimes w$ at size $2b$.*

**⟨1⟩1.** $M_\pm=\begin{pmatrix}t^{1/2}|X^*|&\pm X\\\pm X^*&t^{-1/2}|X|\end{pmatrix}$ is positive in $\operatorname{End}(V_a\oplus F(w)V_b)$.

**Proof.** Let $X=|X^*|v$ be the polar decomposition, $|X|=v^*|X^*|v$. With $R=(t^{1/4}|X^*|^{1/2},\ \pm t^{-1/4}|X^*|^{1/2}v)$, $M_\pm=R^*R$.

**⟨1⟩2.** Put $\mathbf K=K_a\oplus K_b^{(w)}$. The map $\mathcal T(M)=\mathbf K^*(1\otimes M\otimes1)\mathbf K$ takes positive elements to positive elements. On the corners it is $T^m$ at sizes $2a$, $n$, $n$, $2b$.

**Proof.** G1 and G1.1. The corner of $X^*$ is the adjoint of the corner of $X$.

**⟨1⟩3. QED.** $0\le\operatorname{Tr}M_-\mathcal T(M_+)=t\langle|X^*|,T_{2a}^m|X^*|\rangle+t^{-1}\langle|X|,T^m_{2b}|X|\rangle-2\operatorname{Re}\langle X,T_n^mX\rangle$. The second inequality in (1) is VR0(ii) at the size $2b\in\mathcal N$ in each simple constituent of $\bar w\otimes w$, and $\||X|\|_2=\|X\|_2$.

### G3. Localisation of a low state

**Output G3.** *Let $n\ge32$ be even and satisfy (H1) and (H2). Let $j\ge0$ be an integer, $\alpha=j/n\le\min(\frac1{16},\frac{\alpha_*}2)$, $a=\frac n2+j$, $b=\frac n2-j$. Let $h_a\in\operatorname{End}(V_a)$ be the vector of level $0$ of the unit puncture at size $2a$ with $\|h_a\|_2=1$ and $h_a\ge0$. It exists and is unique. Put*
$$
 \delta(\alpha,\eta)=\Big(\frac{32(\eta+K\alpha)}{1-e^{-\Delta/2}}\Big)^{1/2}.
$$

*(i) If $X\in K_{w,n}$, $\|X\|_2=1$ and $\langle X,\hat T^nX\rangle\ge e^{-\eta}$, then $\||X^*|-h_a\|_2\le\delta(\alpha,\eta)$.*

*(ii) Let $\Omega$ be a unit vector of level $0$ in $K_{1,n}$. For $X$ as in (i) there is $P\in\operatorname{Hom}(F(w)\otimes V_b,V_b)$ with $\|P\|\le1$ and $\|\Omega P-X\|_2\le2\delta(\alpha,\eta)$.*

*(iii) Let $0<\varepsilon\le\frac12\Delta$. There are $\alpha_1,c_0>0$ and $n_1$ depending only on $E,\Delta,\varepsilon$ such that, if also $\alpha\le\alpha_1$ and $n\ge n_1$, then for every $r$ and every unit eigenvector $Y\in K_{r,n}$ of level at most $\frac12\Delta-\varepsilon$ there is $P\in\operatorname{Hom}(F(r)\otimes V_b,V_b)$ with $\|P\|\le1$ and $\langle Y,\Omega P\rangle\ge c_0$.*

**⟨1⟩1.** $2a,2b\in\mathcal N$, and $(\lambda_{2a}\lambda_{2b})^{m/2}\le\lambda_n^m\,e^{8K\alpha m/n}$ for $m\ge0$.

**Proof.** $2a$ and $2b$ are even and at least $\frac78n$. For $j=0$ the claim is an equality. Let $j\ge1$. With $\chi$ from L0(i) at horizon $4n$, $2a+2b=2n$ gives $\log\frac{\lambda_{2a}\lambda_{2b}}{\lambda_n^2}=\chi(2a)+\chi(2b)-2\chi(n)\le\chi(2b)-\chi(n)$, since $\chi$ is nonincreasing. Let $s_0$ be an even integer in $[\frac n2,\frac n2+2)$. Then $\chi(s_0)\le\frac{2K}n$ and $2b-s_0\ge\frac{7n}8-\frac n2-2\ge\frac n4$. By convexity and $\chi\ge0$, $\frac{\chi(2b)-\chi(n)}{n-2b}\le\frac{\chi(s_0)-\chi(2b)}{2b-s_0}\le\frac{8K}{n^2}$. Multiply by $n-2b=2j$.

**⟨1⟩2.** For unit $X\in K_{w,n}$, $1\le m\le n$ and $x=\langle|X^*|,\hat T_{2a}^m|X^*|\rangle$, $\;2\operatorname{Re}\langle X,\hat T_n^mX\rangle\le e^{8K\alpha m/n}(x+1)$.

**Proof.** (1) with $t=(\lambda_{2b}/\lambda_{2a})^{m/2}$ and ⟨1⟩1.

**⟨1⟩3.** $h_a$ exists and is unique. With $\zeta=\langle h_a,|X^*|\rangle$, $0\le\zeta\le1$ and $x\le\zeta^2+(1-\zeta^2)e^{-\Delta m/(2a)}$.

**Proof.** By (H2) at the even size $2a=n+2j\in[n,(1+\alpha_*)n]$ the level $0$ is simple. Let $h$ be a unit vector of level $0$. Apply (1) at size $2a$ with both arcs equal to $a$, $w=1$, $t=1$, $m=1$ and $X=h$. It gives $2\lambda_{2a}\le\langle|h^*|,T|h^*|\rangle+\langle|h|,T|h|\rangle\le2\lambda_{2a}$. So $|h|$ has level $0$ and $h_a=|h|$ is a phase times $h$. The number $\zeta$ is the trace of a product of two positive elements. The component of $|X^*|$ orthogonal to $h_a$ has levels at least $\Delta$.

**⟨1⟩4.** (i) holds.

**Proof.** Take $m=n$ in ⟨1⟩2 and ⟨1⟩3. Since $\frac n{2a}\ge\frac12$,
$$
 2e^{-\eta-8K\alpha}\le1+\zeta^2+(1-\zeta^2)e^{-\Delta/2}=2-(1-\zeta^2)(1-e^{-\Delta/2}).
$$
So $1-\zeta^2\le\frac{2\eta+16K\alpha}{1-e^{-\Delta/2}}$, and $\||X^*|-h_a\|_2^2=2-2\zeta\le2(1-\zeta^2)$.

**⟨1⟩5.** (ii) holds.

**Proof.** Let $\Omega=|\Omega^*|u_\Omega$ and $X=|X^*|v$ be the polar decompositions, with partial isometries $u_\Omega\colon V_b\to V_a$ and $v\colon F(w)V_b\to V_a$. Here $u_\Omega u_\Omega^*$ is the support projection of $|\Omega^*|$. Put $P=u_\Omega^*v\in\operatorname{Hom}(F(w)V_b,V_b)$. Then $\Omega P=|\Omega^*|u_\Omega u_\Omega^*v=|\Omega^*|v$, so $\|\Omega P-X\|_2\le\||\Omega^*|-|X^*|\|_2$. Apply (i) to $X$ and, with $\eta=0$, to $\Omega$.

**⟨1⟩6.** (iii) holds.

> **⟨2⟩1.** There is $\tau=\tau(\Delta,\varepsilon)\in(0,1]$ with $\phi:=2e^{-\tau(\frac12\Delta-\varepsilon)}-1-e^{-\tau\Delta}>0$.
>
> **Proof.** The expression vanishes at $\tau=0$ and has derivative $2\varepsilon>0$ there.
>
> **⟨2⟩2.** There are $\alpha_1,n_1$ such that $\zeta=\langle h_a,|Y^*|\rangle\ge2c_0$ with $c_0=\frac12(\phi/2)^{1/2}$ if $\alpha\le\alpha_1$, $n\ge n_1$.
>
> **Proof.** Take $m=\lfloor\tau n\rfloor$ in ⟨1⟩2 and ⟨1⟩3 for $X=Y$. Then $\zeta^2\ge2e^{-8K\alpha}e^{-\tau(\frac12\Delta-\varepsilon)}-1-\exp\big(-\Delta\frac{\tau-1/n}{1+2\alpha}\big)$. The right side tends to $\phi$ as $\alpha\to0$ and $n\to\infty$. Take $n_1$ so large that also $\tau n_1\ge1$.
>
> **⟨2⟩3. QED.** Let $Y=|Y^*|v$, $P=u_\Omega^*v$. By cyclicity and $vv^*|Y^*|=|Y^*|$, $\langle Y,\Omega P\rangle=\operatorname{Tr}v^*|Y^*||\Omega^*|v=\operatorname{Tr}|Y^*||\Omega^*|\ge\zeta-\delta(\alpha,0)$. Decrease $\alpha_1$ so that $\delta(\alpha_1,0)\le c_0$.

**⟨1⟩7. QED.** Steps ⟨1⟩3–6.

**Where half the gap comes from.** Only $|X^*|$ is known to be neutral. The other term in (1) is bounded by $1$ and no better, since $|X|$ lies in the puncture $\bar w\otimes w$. This is why the threshold is $\frac12\Delta$ and not $\Delta$.

---

## 3. Sequences of sizes

**Inputs of G4–G7.** Fix $\mathcal C,E,\Delta,\alpha_*$. Let $n_i\to\infty$ be even. For each $i$ let **one** rule, which may depend on $i$, satisfy (H1) for all $m\le8n_i$ and (H2) at all even sizes in $[n_i,(1+\alpha_*)n_i]$. (H3) is not assumed.

**Limit levels.** The number of joint levels $\le X$ at size $n_i\ge12$ is at most $\mathcal D(1+E)e^{3K}e^{X/2}$, by L0(ii) at an even $m\in[\frac{n_i}3,\frac{n_i}2]$. Pass to a subsequence such that for each $p$ the levels of $T_{p,n_i}$, ordered increasingly, converge in $[0,\infty]$. The finite limits are discrete and accumulate only at $\infty$. The index $i$ is omitted. $o(1)$ refers to $i\to\infty$, and $Y\approx Y'$ means $\|Y-Y'\|_2=o(1)$. A *bounded operator* means operators with $\|\cdot\|$ bounded in $i$. A *bounded vector* means vectors of $K_{W,n_i}$, $W$ fixed, with $\|\cdot\|_2$ bounded in $i$, and no bound on $\|\cdot\|$ is implied. All statements over the sequence are made after finitely many further subsequences, which are not mentioned again.

**Halves.** $I=(0,\frac n2]$ is the half ring that begins at the seam, $V=V_{n/2}$ and $h=h_{n/2}\ge0$, so $h\in\operatorname{End}(V)$ is the ground vector $\Omega$ for the cut $(I,I')$. From now on $\hat T^n(Y)=K^*(1\otimes Y\otimes1)K^{(w)}$ for $Y\in\operatorname{Hom}(F(w)V,V)$, where $K=\lambda_n^{-n/2}K_{n/2}$ for $m=n$. We omit the identities on $\bar c,c$. Thus
$$
 K^*hK=h,\qquad K^{(w)*}(1_{F(w)}\otimes h)K^{(w)}=1_{F(w)}\otimes h.\tag{2}
$$
The second identity follows from the first since the half-braiding is unitary and natural.

**Ground spaces.** For simple $p$ let $\mathcal G_p\subset K_{p,n}$ be the span of the eigenvectors of $T_{p,n}$ with level tending to $0$, $N_p=\dim\mathcal G_p$, constant in $i$. By (H2), $\mathcal G_1=\mathbb Ch$. For $W=\bigoplus p$ define $\mathcal G_W\subset K_{W,n}$ through isometries $p\to W$. It is natural in $W$. A bounded vector $Y\in K_{W,n}$ with $\langle Y,\hat T^nY\rangle=\|Y\|_2^2+o(1)$ is within $o(1)$ of $\mathcal G_W$, because the next limit level is positive.

**The conjugation.** For $X\in\operatorname{Hom}(F(p)V,V)$ let $JX=X^\sharp=(\operatorname{ev}_p\otimes1_V)(1_{\bar p}\otimes X^*)\in\operatorname{Hom}(F(\bar p)V,V)$. $J$ is antiunitary and $J^2=1$, by (S) and (P) of A1. $J\hat T^n=\hat T^nJ$, by the formula for $\hat T^n$ and $e^{\bar p}_{\bar c}=$ the dual of $(e^p_{\bar c})^{-1}$. For bounded $v\in\operatorname{Hom}(F(p)V,V)$, $\|v^\sharp\|\le\sqrt{d_p}\,\|v\|$.

### G4. The ground space is a connected separable algebra

**Output G4.** *There is a connected $C^*$-Frobenius algebra $A=\bigoplus_pp\otimes\mathbb C^{N_p}$ in $Z(\mathcal C)$ with $\operatorname{Hom}(W,A)$ the limit of $\mathcal G_W$, naturally in $W$, unit $h$ and product $\circ$. It is separable. There are linear maps $X\mapsto q_X\in\operatorname{Hom}(F(p)V,V)$ on each $\mathcal G_p$, with $\|q_X\|\le1$ for $X$ in a fixed orthonormal basis, such that for $X\in\mathcal G_p$, $X'\in\mathcal G_{p'}$ of norm one*
$$
 h\,q_X\approx X\approx q_X(1\otimes h),\qquad X\circ X'\approx q_X(1\otimes X').\tag{3}
$$

**⟨1⟩1.** For unit $X\in\mathcal G_p$ there are $v_X,w_X\in\operatorname{Hom}(F(p)V,V)$ with $\|v_X\|\le1$, $\|w_X\|\le\sqrt{d_p}$, $hv_X\approx X\approx w_X(1\otimes h)$ and $h(1-v_Xv_X^*)\approx0$. They extend linearly from an orthonormal basis to $\mathcal G_p$ with the first two relations.

**Proof.** Let $X=|X^*|v_X$ be the polar decomposition. G3(i) with $j=0$ gives $|X^*|\approx h$, so $hv_X\approx X$, and $h(1-v_Xv_X^*)\approx|X^*|(1-v_Xv_X^*)=0$. Apply this to $JX\in\mathcal G_{\bar p}$ and put $w_X=(v_{JX})^\sharp$. From $JX\approx hv_{JX}$ follows $X\approx(hv_{JX})^\sharp=w_X(1\otimes h)$.

**⟨1⟩2.** Let $v\in\operatorname{Hom}(F(p)V,V)$ be bounded with $hv\approx X\in\mathcal G_p$, and put $D=vK^{(p)}-K v\colon F(p)V\to\bar cVc$. Then $\|h^{1/2}Dh^{1/2}\|_2\to0$, where $h$ stands for $1\otimes h$ or $1\otimes h\otimes1$.

**Proof.** Expand $\operatorname{Tr}(hD^*hD)$. By (2) and self-adjointness of $\hat T^n$ in the puncture $\bar p\otimes p$, $\operatorname{Tr}(hK^{(p)*}v^*hvK^{(p)})=\operatorname{Tr}\big(\hat T^n(1_{F(p)}\otimes h)\,v^*hv\big)=\operatorname{Tr}(hv^*hv)$. By (2), $\operatorname{Tr}(hv^*K^*hKv)=\operatorname{Tr}(hv^*hv)$. The cross term is $\operatorname{Tr}(hv^*K^*hvK^{(p)})=\operatorname{Tr}\big(hv^*\hat T^n(hv)\big)$. So
$$
 \operatorname{Tr}(hD^*hD)=2\operatorname{Re}\langle v(1\otimes h),\,hv-\hat T^n(hv)\rangle\le2\|v(1\otimes h)\|_2\,\|hv-\hat T^n(hv)\|_2 .
$$
The first factor is at most $\sqrt{d_p}\|v\|$. The second tends to $0$ because $hv\approx X$ and $\hat T^nX\approx X$.

**⟨1⟩3. Smoothing.** Let $Y\in\operatorname{Hom}(F(W)V,V)$ and $Y\approx hv\approx w(1\otimes h)$ with $\|v\|,\|w\|\le R$. Let $\mathsf e$ be the support projection of $h$. Then $Y\approx\mathsf eY(1\otimes\mathsf e)$, and for the smoothing $Y,v,w$ are replaced by $\mathsf eY(1\otimes\mathsf e)$, $\mathsf ev(1\otimes\mathsf e)$, $\mathsf ew(1\otimes\mathsf e)$. This keeps the relations up to $o(1)$. On $\mathsf e\operatorname{Hom}(F(W)V,V)\mathsf e$ let $\Delta_h(Y)=hYh^{-1}$, $L=\log\Delta_h$, and let $\mu_Y$ be the spectral measure of $L$ in $\mathsf eY\mathsf e$. Then for each $s>0$
$$
 \mu_Y(\{|\lambda|>s\})\le(1+d_W)R^2e^{-2s}+o(1),
$$
and for every $\varepsilon'>0$ there is $R'=R'(\varepsilon',R,d_W)$ with $\inf_{\|g\|\le R'}\|Y-h^{1/2}gh^{1/2}\|_2\le\varepsilon'+o(1)$.

> **⟨2⟩1.** The corner is preserved by $\hat T^n$. Products of compressed operators stay in the corner.
>
> **Proof.** By (2), $(1-\mathsf e)K^*hK(1-\mathsf e)=0$, so $\mathsf eK=\mathsf eK\mathsf e$.
>
> **⟨2⟩2.** The bound on $\mu_Y$ holds.
>
> **Proof.** $v,w$ are compressed. $\Delta_h(wh)=hw$ has $\|hw\|_2\le R$, so $\int e^{2\lambda}d\mu_{wh}\le R^2$. $\Delta_h^{-1}(hv)=vh$ has $\|vh\|_2\le\sqrt{d_W}R$, so $\int e^{-2\lambda}d\mu_{hv}\le d_WR^2$. By $Y\approx wh\approx hv$ the measures of a fixed set differ by $o(1)$.
>
> **⟨2⟩3. QED.** Let $g_\kappa(t)=(2\pi\kappa)^{-1/2}e^{-t^2/2\kappa}$, so $\int g_\kappa(t)e^{it\lambda}dt=e^{-\kappa\lambda^2/2}$ and $|g_\kappa(t-\frac i2)|=g_\kappa(t)e^{1/8\kappa}$. Shifting the contour in $\int g_\kappa(t)h^{it}wh^{1-it}dt$, on a finite-dimensional space, gives $e^{-\kappa L^2/2}(wh)=h^{1/2}gh^{1/2}$ with $g=\int g_\kappa(t-\frac i2)h^{it}wh^{-it}dt$ and $\|g\|\le e^{1/8\kappa}R$. By ⟨2⟩2, $\|(1-e^{-\kappa L^2/2})Y\|_2^2\le(\kappa s^2)^2\|Y\|_2^2+(1+d_W)R^2e^{-2s}+o(1)$ for every $s$. Choose $s$ large and then $\kappa$ small.

**⟨1⟩4. Closure under products.** Let $X\in\mathcal G_W$ and $X'\in\mathcal G_{p'}$ have norm one, and $Y=X(1_W\otimes v_{X'})\in\operatorname{Hom}(F(W)F(p')V,V)$. Then $Y\approx w_X(1\otimes X')$, and $Y$ is within $o(1)$ of $\mathcal G_{W\otimes p'}$.

> **⟨2⟩1.** $Y\approx w_Xhv_{X'}\approx w_XX'\approx w_Xw_{X'}h$ and $Y\approx hv_Xv_{X'}$. So ⟨1⟩3 applies to $Y$.
>
> **Proof.** ⟨1⟩1. Right multiplication by $1_W\otimes v$ with $\|v\|\le1$ does not increase $\|\cdot\|_2$, and left multiplication by a bounded operator increases it by at most a bounded factor.
>
> **⟨2⟩2.** With $D=v_{X'}K^{(p')}-Kv_{X'}$, $\hat T^n(w_Xhv_{X'})-\hat T^n(w_Xh)(1_W\otimes v_{X'})=K^*w_Xh\,D$, and $\langle h^{1/2}gh^{1/2},K^*w_XhD\rangle\to0$ for bounded $g$.
>
> **Proof.** The identity is the formula for $\hat T^n$ and multiplicativity of the half-braiding of $W\otimes p'$. The pairing is at most $\|g\|\cdot\|h^{1/2}K^*w_Xh^{1/2}\|_2\cdot\|1_W\otimes h^{1/2}Dh^{1/2}\|_2$. The square of the middle factor is $\langle h,\hat T^n(w_Xhw_X^*)\rangle=\operatorname{Tr}(hw_Xhw_X^*)$ by (2), which is bounded. The last factor tends to $0$ by ⟨1⟩2.
>
> **⟨2⟩3. QED.** Put $Z=K^*w_XhD$. The replacements are made before $D$ is formed. By ⟨2⟩1 and contractivity, $\hat T^n(w_Xhv_{X'})\approx\hat T^nY$, and $\hat T^n(w_Xh)v_{X'}\approx\hat T^n(X)v_{X'}\approx Xv_{X'}=Y$. So $\hat T^nY\approx Y+Z$, and $Z$ is a bounded vector. For $\varepsilon'>0$ take $g$ from ⟨1⟩3 for $Y$. Then $|\langle Y,Z\rangle|\le\varepsilon'\|Z\|_2+o(1)$. So $\langle Y,\hat T^nY\rangle=\|Y\|_2^2+o(1)$.

**⟨1⟩5. The algebra.** $X\circ X'=\lim Xv_{X'}=\lim w_XX'$ defines an associative algebra $A$ in $Z(\mathcal C)$ with unit $h$ and $\operatorname{Hom}(1,A)=\mathbb C$. $J$ induces an antilinear antiunitary map with $J(X\circ X')=JX'\circ JX$. The product does not depend on the choice of the bounded representatives $v_{X'}$, $w_X$. For $X\in\mathcal G_W$ and **every** unit $X'\in\mathcal G_p$, $p$ simple,
$$
 \|X\circ X'\|_2=\|X\|_2 .\tag{4}
$$

**Proof.** Fix orthonormal bases of the $\mathcal G_p$ and identify them for different $i$. By ⟨1⟩4 the products have bounded coefficients in these bases, which converge on a subsequence. The first form is linear in $X$ and the second in $X'$. Naturality in $W$ and in $p'$ gives a product $m$ on $A$. Give $A$ the inner product for which $\operatorname{Tr}X^*Y$ on $\operatorname{Hom}(W,A)$ is the limit of $\langle X,Y\rangle$ on $\mathcal G_W$. Associativity is $(Xv_{X'})v_{X''}\approx w_X(X'v_{X''})$. The unit follows with $v_h=\mathsf e$, $w_h=\mathsf e$. If $v,\tilde v$ are bounded with $hv\approx X'\approx h\tilde v$, then $X(v-\tilde v)\approx w_X(hv-h\tilde v)\approx0$, and likewise for $w_X$. Next $(Xv_{X'})^\sharp=v_{X'}^\sharp X^\sharp$, and $v_{X'}^\sharp$ is a representative $w_{JX'}$. For (4) take for $v_{X'}$ the polar factor of the given unit $X'$. Then $\|X\|_2^2-\|Xv_{X'}\|_2^2=\|X(1-v_{X'}v_{X'}^*)^{1/2}\|_2^2$, and $v_{X'}v_{X'}^*$ is a projection, so this is $\|w_Xh(1-v_{X'}v_{X'}^*)\|_2^2+o(1)\to0$ by ⟨1⟩1.

**⟨1⟩6. A second inner product.** Let $\epsilon\colon\mathcal G\to\mathbb C$ be the coefficient of $h$ after closing the charges with the standard cup. For $X,Y\in\mathcal G_W$ put $b(X,Y)=\epsilon(JX\circ Y)$ and $b'(X,Y)=b(JY,JX)=\epsilon(Y\circ JX)$. Both are positive definite, are compatible with the isometries $p\to W$, and $b(h,h)=1$. Moreover $b(X,Y)=\lim\operatorname{Tr}(hv_X^*hv_Y)$.

**Proof.** $JX\circ Y\approx(JX)v_Y\approx v_X^\sharp hv_Y$, and closing with the cup and pairing with $h$ gives $\operatorname{Tr}(hv_X^*hv_Y)$. So $b(X,X)=\lim\|h^{1/2}v_Xh^{1/2}\|_2^2\ge0$. For unit $X\in\mathcal G_p$, $1\approx\langle hv_X,w_Xh\rangle=\langle h^{1/2}v_Xh^{1/2},h^{1/2}w_Xh^{1/2}\rangle\le b(X,X)^{1/2}\|h^{1/2}w_Xh^{1/2}\|_2+o(1)$, and $\|h^{1/2}w_Xh^{1/2}\|_2^2=\operatorname{Tr}(hw_Xhw_X^*)\le\|w_X\|\,\|w_X h\|_2\|h\|_2\le\sqrt{d_p}\,(1+o(1))$. So $b(X,X)\ge d_p^{-1/2}$.

**⟨1⟩7.** $b=b'=\langle\,,\rangle$ on every $\mathcal G_W$.

> **⟨2⟩1.** Fix $X\in\mathcal G_p$, $p$ simple. For each object $W$ let $R_{X,W}\colon\operatorname{Hom}(W,A)\to\operatorname{Hom}(W\otimes p,A)$, $Y\mapsto Y\circ X$. Its adjoint for $b'$ is $R_{X,W}^\dagger Z=(Z\circ JX)(1_W\otimes\bar R_p)$, and $R_{X,W}^\dagger R_{X,W}=b'(X,X)\,1$.
>
> **Proof.** $b'(Y,Z)=\epsilon\big((Z\circ JY)\bar R_W\big)$, and $\bar R_{W\otimes p}=(1_W\otimes\bar R_p\otimes1_{\bar W})\bar R_W$. By associativity, $J(X\circ X')=JX'\circ JX$ and $J^2=1$, $b'(Z,Y\circ X)=b'(R_{X,W}^\dagger Z,Y)$. Next, $R_{X,W}^\dagger R_{X,W}Y=Y\circ\big((X\circ JX)\bar R_p\big)$. The closed product lies in $\mathcal G_1=\mathbb Ch$ and has coefficient $b'(X,X)$. $h$ is the unit.
>
> **⟨2⟩2.** There are $y\in\operatorname{End}(A)$ and $0<\beta\le\beta'$ such that for all $W$, $\langle Y,Z\rangle=b'(Y,yZ)$ and $\beta\le y\le\beta'$ for $b'$ on $\operatorname{Hom}(W,A)$. If $\langle X,X\rangle=1$, then $R_{X,W}^\dagger\,y\,R_{X,W}=y$ on $\operatorname{Hom}(W,A)$.
>
> **Proof.** Both forms are orthogonal sums under a resolution of $W$ into simple objects by isometries. So $y$ acts by postcomposition, and its blocks are those of the finitely many simple $W$. The last claim is (4), polarised in the first factor.
>
> **⟨2⟩3.** $b'(X,X)=1$ if $\langle X,X\rangle=1$.
>
> **Proof.** Start from $\beta\le y\le\beta'$ on $\operatorname{Hom}(p^{\otimes k},A)$ and apply $R^\dagger_{X,W}\,\cdot\,R_{X,W}$ for $W=p^{\otimes(k-1)},\dots,p,1$. By ⟨2⟩1–2, $\beta\,b'(X,X)^k\le y\le\beta'\,b'(X,X)^k$ on $\operatorname{Hom}(1,A)$, for every $k\in\mathbb N$.
>
> **⟨2⟩4. QED.** By polarisation $b'=\langle\,,\rangle$ on each $\mathcal G_p$, hence on each $\mathcal G_W$. Then $b(X,Y)=b'(JY,JX)=\langle JY,JX\rangle=\langle X,Y\rangle$, since $J$ is antiunitary.

**⟨1⟩8.** $A$ is a connected $C^*$-Frobenius algebra and separable.

> **⟨2⟩1.** Let $\epsilon=h^*\colon A\to1$ and $B=\epsilon m\colon A\otimes A\to1$. There is a unitary $\jmath\colon\bar A\to A$ with $JX=\jmath\,\overline{X}$ for $X\colon W\to A$, where $\overline X=(X^*)^\vee\colon\bar W\to\bar A$, and $B=\bar R_A^*(1_A\otimes\jmath^{-1})$. $B$ and $B^*$ satisfy both zigzag identities.
>
> **Proof.** $J$ is antilinear and natural in $W$, which gives $\jmath$. It is unitary since $J$ is antiunitary. For $X,Y\colon p\to A$, $B(Y\otimes JX)\bar R_p=b'(X,Y)=\langle X,Y\rangle=\bar R_A^*(Y\otimes\overline X)\bar R_p$ by ⟨1⟩7. The maps $(Y\otimes\overline X)\bar R_p$ span $\operatorname{Hom}(1,A\otimes\bar A)$, so $B(1\otimes\jmath)=\bar R_A^*$. The zigzags for $B$ follow from those for $\bar R_A$ and $J^2=1$.
>
> **⟨2⟩2.** Let $B_2=B(1_A\otimes B\otimes1_A)\colon(A\otimes A)\otimes(A\otimes A)\to1$. Then $B_2(1_{A\otimes A}\otimes m^*)=B(m\otimes1_A)$.
>
> **Proof.** By ⟨2⟩1, $B_2$ represents the inner product of $\operatorname{Hom}(W,A\otimes A)$ in the same way as $B$ does for $A$, with the conjugation $J_2$ given by $J_2(Y\otimes Y')=JY'\otimes JY$. By ⟨1⟩5, $J(mU)=m\,J_2U$. Taking adjoints, $J_2(m^*Z)=m^*JZ$. So for $U\colon W\to A\otimes A$, $Z\colon W\to A$, $B(mU\otimes JZ)\bar R_W=\langle Z,mU\rangle=\langle m^*Z,U\rangle=B_2(U\otimes m^*JZ)\bar R_W$.
>
> **⟨2⟩3.** $m^*=(1_A\otimes m)(B^*\otimes1_A)=(m\otimes1_A)(1_A\otimes B^*)$. So $m^*$ is a morphism of $A$-bimodules.
>
> **Proof.** Insert each of the two maps in the last two factors of $B_2$. By the zigzags of ⟨2⟩1 the first gives $B(1_A\otimes m)$ and the second gives $B(1_A\otimes B\otimes1_A)(1_{A\otimes A}\otimes m\otimes1_A)(1_{A^{\otimes3}}\otimes B^*)$. Here $B(1_A\otimes m)=B(m\otimes1_A)$ by associativity, and a zigzag gives $B(1_A\otimes m)$ again. By ⟨2⟩2 both have the same pairing as $m^*$, and $B_2$ is nondegenerate. The first formula is linear for the right action, the second for the left action.
>
> **⟨2⟩4. QED.** $\varphi=mm^*$ is a bimodule endomorphism of $A$, so $\varphi(Y)=\varphi(h\circ Y)=\varphi(h)\circ Y$ with $\varphi(h)\in\mathcal G_1=\mathbb Ch$. Thus $\varphi=\lambda1_A$, and $\lambda>0$ since $m\ne0$. $\lambda^{-1}m^*$ splits $m$ as a morphism of bimodules.

**⟨1⟩9.** (3) holds.

> **⟨2⟩1.** For unit $X\in\mathcal G_p$, $\mu_X\to\delta_0$ weakly.
>
> **Proof.** Compress $v_X,w_X$ to the support of $h$. This does not change the two numbers below, which have a factor $h$ on both sides of $v_X$, $w_X$. By ⟨1⟩6–7, $\langle hv_X,\Delta_h^{-1}(hv_X)\rangle=\operatorname{Tr}(v_X^*hv_Xh)\to b(X,X)=1$ and $\langle w_Xh,\Delta_h(w_Xh)\rangle=\operatorname{Tr}(hw_X^*hw_X)=\operatorname{Tr}(hv_{JX}^*hv_{JX})\to b(JX,JX)=1$. Here the middle equality is the isometry property of $J$. For fixed $s$ the truncated integrals of $e^{\pm\lambda}$ over $|\lambda|\le s$ in $\mu_X$ differ by $o(1)$ from those in $\mu_{hv_X}$ and $\mu_{w_Xh}$. So with ⟨1⟩3
> $$
>  \int_{|\lambda|\le s}4\sinh^2\tfrac\lambda2\,d\mu_X\le2-2\mu_X(\{|\lambda|\le s\})+o(1)\le c_pe^{-2s}+o(1).
> $$
> Let $i\to\infty$ and then $s\to\infty$.
>
> **⟨2⟩2.** $q_X=\int g_1(t)\,h^{it}v_Xh^{-it}dt$, with $h^{it}$ on the support of $h$ and the compressed $v_X$, satisfies $\|q_X\|\le1$ and $hq_X\approx X\approx q_Xh$.
>
> **Proof.** $hq_X=e^{-L^2/2}(hv_X)$ and $q_Xh=e^{-L^2/2-L}(hv_X)$. Both functions of $L$ are bounded and equal $1$ at $0$. Use ⟨2⟩1.
>
> **⟨2⟩3. QED.** Define $q_X$ on an orthonormal basis by ⟨2⟩2 and extend linearly. Then $X\circ X'\approx Xv_{X'}\approx q_Xhv_{X'}\approx q_XX'$.

**⟨1⟩10. QED.** Steps ⟨1⟩5, ⟨1⟩8 and ⟨1⟩9.

**Reading.** (3) says that a nearly degenerate charge is created by the same bounded operator from either side of the vacuum density. This is a consequence of the neutral gap. It is not automatic at finite size.

### G5. Local operators and the transfer on vectors that look like the vacuum on $I$

A bounded vector $Y\in K_{W,n}$ is *vacuum-like on $I$* if for every $\varepsilon'>0$ there is $R$ with $\inf_{\|P\|\le R}\|Y-hP\|_2\le\varepsilon'+o(1)$. For $X\in\mathcal G_p$ put $O_XY=q_X(1\otimes Y)$, extended to $X\in\mathcal G_W$ through isometries, and $O_h=1$.

**Output G5.** *(i) $\hat T^n$ and $O_X$ take vacuum-like vectors to vacuum-like vectors. (ii) If $Y$ is vacuum-like on $I$, then $\hat T^nO_XY\approx O_X\hat T^nY$ and $O_XO_{X'}Y\approx O_{X\circ X'}Y$. For $Y=hP$ the errors tend to $0$ uniformly over $\|P\|\le1$.*

**⟨1⟩1.** A bounded vector $Y$ is vacuum-like if and only if $\|\mathsf p_iY_i\|_2\to0$ for all sequences of projections $\mathsf p_i\in\operatorname{End}(V)$ with $\|\mathsf p_ih\|_2\to0$.

> **⟨2⟩1.** Vacuum-like vectors have the property.
>
> **Proof.** $\|\mathsf phP\|_2^2=\operatorname{Tr}\mathsf phPP^*h\mathsf p\le\|P\|^2\|\mathsf ph\|_2^2$, with the trace over $V$.
>
> **⟨2⟩2.** For $R>0$ let $\mathsf p_R\in\operatorname{End}(V)$ be the spectral projection of $YY^*-R^2h^2$ for $(0,\infty)$. Then $R\|\mathsf p_Rh\|_2\le\|\mathsf p_RY\|_2\le\|Y\|_2$, and $\|Y-hP\|_2\le2\|\mathsf p_RY\|_2$ for some $P$ with $\|P\|\le R$.
>
> **Proof.** $\mathsf p_R(YY^*-R^2h^2)\mathsf p_R\ge0$ gives the first claim by taking traces. With $\mathsf p'=1-\mathsf p_R$, $\mathsf p'YY^*\mathsf p'\le R^2\mathsf p'h^2\mathsf p'$. By Douglas' lemma $\mathsf p'Y=\mathsf p'hP$ with $\|P\|\le R$. So $\|Y-hP\|_2\le\|\mathsf p_RY\|_2+\|\mathsf p_RhP\|_2\le\|\mathsf p_RY\|_2+R\|\mathsf p_Rh\|_2$.
>
> **⟨2⟩3. QED.** Let $Y$ have the property. If $\limsup_i\|\mathsf p_{R}Y_i\|_2$ did not tend to $0$ as $R\to\infty$, there would be $\varepsilon'>0$, $R_k\to\infty$ and $i_1<i_2<\cdots$ with $\|\mathsf p_{R_k}Y_{i_k}\|_2\ge\varepsilon'$. Put $\mathsf p_{i_k}=\mathsf p_{R_k}$ and $\mathsf p_i=0$ for other $i$. By ⟨2⟩2 $\|\mathsf p_ih\|_2\to0$, a contradiction. Use ⟨2⟩2 again.

**⟨1⟩2.** (i) holds.

**Proof.** Since $\hat T^n$ is a contraction, it is enough to take $Y=hP$ with $\|P\|\le R$. Then $YY^*=hPP^*h\le R^2h^2$ and $|Y^*|\le Rh$ by monotonicity of the square root. So $\begin{pmatrix}Rh&Y\\Y^*&|Y|\end{pmatrix}\ge0$ by G2 ⟨1⟩1. Apply the positive map of G2 ⟨1⟩2 at $a=b=\frac n2$, $m=n$, normalised. Its corners are $Rh$, $\hat T^nY$ and $\hat T^n|Y|$. Compress the first summand with a projection $\mathsf p$. For a positive block matrix with corners $M_{11},M_{12},M_{22}$, $\|M_{12}\|_2^2\le\|M_{11}\|_2\|M_{22}\|_2$. So $\|\mathsf p\hat T^n(Y)\|_2^2\le R\|\mathsf ph\|_2\|Y\|_2$. Use ⟨1⟩1. For $O_X$, $q_XhP\approx hq_XP$ by (3).

**⟨1⟩3.** For $X\in\mathcal G_p$ in the fixed basis put $D'=K^{(p)}q_X^*-q_X^*K\colon V\to\bar cF(p)Vc$. Then $\|h^{1/2}D'h^{1/2}\|_2\to0$.

**Proof.** As in G4 ⟨1⟩2, (2) gives $\operatorname{Tr}(hD'^*hD')=2\operatorname{Re}\langle q_Xh-\hat T^n(q_Xh),hq_X\rangle$. By (3), $q_Xh\approx X$, so the first entry tends to $0$, and $\|hq_X\|_2\le1$.

**⟨1⟩4.** The first claim of (ii) holds.

**Proof.** It is enough to take $Y=hP$, $\|P\|\le R$. Put $Z=\hat T^nO_XY-O_X\hat T^nY=K^*q_XYK-q_XK^{(p)*}YK=-D'^*hPK$, with $K$ the operator of the source charges. For bounded $g$,
$$
 |\langle hg,Z\rangle|=\big|\operatorname{Tr}(h^{1/2}D'^*h^{1/2})(h^{1/2}PKg^*h^{1/2})\big|\le\|h^{1/2}D'^*h^{1/2}\|_2\,\|h^{1/2}PKg^*h^{1/2}\|_2 ,
$$
where identities and unitary half-braidings on the source charges are omitted. They change the bounds by factors that depend on the charges only. The square of the last factor is $\langle\hat T^n(P^*hP),g^*hg\rangle$, which is bounded. So $\langle hg,Z\rangle\to0$. By (i) $Z$ is a difference of vacuum-like vectors, hence vacuum-like. Approximate $Z$ by $hg$. So $\|Z\|_2\to0$.

**⟨1⟩5.** The second claim of (ii) holds.

**Proof.** $q_Xq_{X'}h\approx q_XX'\approx X\circ X'\approx q_{X\circ X'}h$ by (3). Multiply by $P$ on the right.

**⟨1⟩6. QED.** Steps ⟨1⟩2, ⟨1⟩4 and ⟨1⟩5. The errors are uniform over $\|P\|\le1$, because the arguments apply to an arbitrary sequence $P_i$ with $\|P_i\|\le1$.

### G5.1. Seam identities

These identities are exact at every size. They fix the orientations used in G6 and G7.

**Inputs.** [A1](../../annulus-lattice.md#1-setting) with $L_Z$ for an object $Z$, and $U^{-s}=L_Z$ if $Z$ is the word of the first $s$ cells. $p,p',r,w$ are objects of $Z(\mathcal C)$ with half-braidings $e^p_B\colon F(p)B\to BF(p)$, and $c_{p,p'}=e^p_{F(p')}$. For a cut $u^{2n}=V\otimes V'$ and $f\colon F(w)\to VV'$ the bent form is $Y_f=(1_V\otimes\bar R_{V'}^*)(f\otimes1_{\bar V'})\colon F(w)\bar V'\to V$. In this subsection the words $\bar V'$ are written out. For $\Phi\in K_{p,n}$ and $P\colon F(r)\bar V'\to\bar V'$ let $\Phi P\in K_{p\otimes r,n}$ be the vector with bent form $Y_\Phi(1_{F(p)}\otimes P)$. For $q\colon F(p)V_I\to V_I$ and $f\colon F(w)\to V_I\otimes V_2$ let $O_qf=(q\otimes1)(1_{F(p)}\otimes f)$.

**Output G5.1.** *(a) If $V=Z\otimes V_0$, then $L_Z(\Phi P)=(L_Z\Phi)P^{(s)}$ for the cut $V_0\otimes(V'Z)$, where $P^{(s)}=(1_{\bar Z}\otimes P)(e^r_{\bar Z}\otimes1_{\bar V'})$. $P^{(s)}$ depends neither on $\Phi$ nor on $p$, and $\|P^{(s)}\|=\|P\|$.*

*(b) For $u^{2n}=Z\otimes V_I\otimes V_2$ with $Z$ the word of $s$ cells, and $f\in K_{w,n}$, $\;U^sO_qU^{-s}f=\big[(1_Z\otimes q)(e^p_Z\otimes1_{V_I})\otimes1_{V_2}\big]\,(1_{F(p)}\otimes f)$.*

*(c) Let $s=\frac n2$, $q\colon F(p)V_I\to V_I$, $q'\colon F(p')V_I\to V_I$ and $f\in K_{w,n}$. Then $U^{s}O_qU^{-s}\,O_{q'}f=\big(O_{q'}\,U^{s}O_qU^{-s}f\big)\circ(c_{p,p'}\otimes1_{F(w)})$.*

**⟨1⟩1.** (a) holds.

> **⟨2⟩1.** With $y=(\operatorname{ev}_Z\otimes1_{V_0})(1_{\bar Z}\otimes Y_\Phi)\colon\bar ZF(p)\bar V'\to V_0$, the bent form of $L_Z(\Phi P)$ for the cut $V_0\otimes(V'Z)$ is $y\,(1_{\bar ZF(p)}\otimes P)(e^{p\otimes r}_{\bar Z}\otimes1_{\bar V'})$.
>
> **Proof.** Insert $\Phi P$ in $L_Zf=(g\,e_{\bar Z}\otimes1_Z)(1\otimes R_Z)$, $g=(\operatorname{ev}_Z\otimes1)(1_{\bar Z}\otimes f)$. The cup of $V'$ is disjoint from the crossing and is moved past it by interchange. The two cups combine to the nested cup of $V'Z$, whose dual is $\bar Z\bar V'$.
>
> **⟨2⟩2.** This equals $y(e^p_{\bar Z}\otimes1_{\bar V'})(1_{F(p)}\otimes P^{(s)})$.
>
> **Proof.** $e^{p\otimes r}_{\bar Z}=(e^p_{\bar Z}\otimes1_{F(r)})(1_{F(p)}\otimes e^r_{\bar Z})$. $P$ acts to the right of $\bar ZF(p)$ and commutes with $e^p_{\bar Z}$.
>
> **⟨2⟩3. QED.** $y(e^p_{\bar Z}\otimes1)$ is the bent form of $L_Z\Phi$, by ⟨2⟩1 with $r=1$, $P=1$. $e^r_{\bar Z}$ is unitary.

**⟨1⟩2.** (b) holds.

> **⟨2⟩1.** $(\operatorname{ev}_Z\otimes1_{F(p)})(1_{\bar Z}\otimes e^p_Z)=(1_{F(p)}\otimes\operatorname{ev}_Z)\big((e^p_{\bar Z})^{-1}\otimes1_Z\big)$.
>
> **Proof.** Naturality of $e^p$ at $\operatorname{ev}_Z\colon\bar ZZ\to1$, and $e^p_{\bar ZZ}=(1_{\bar Z}\otimes e^p_Z)(e^p_{\bar Z}\otimes1_Z)$.
>
> **⟨2⟩2.** Let $G$ be the right side of (b). Then $L_ZG=(q\otimes1)(1_{F(p)}\otimes L_Zf)=O_qL_Zf$.
>
> **Proof.** By ⟨2⟩1, $(\operatorname{ev}_Z\otimes1)(1_{\bar Z}\otimes G)=(q\otimes1)(1_{F(p)}\otimes g)((e^p_{\bar Z})^{-1}\otimes1_{F(w)})$ with $g=(\operatorname{ev}_Z\otimes1)(1_{\bar Z}\otimes f)$. Multiply on the right by $e^{p\otimes w}_{\bar Z}=(e^p_{\bar Z}\otimes1)(1\otimes e^w_{\bar Z})$. The factors $e^p_{\bar Z}$ cancel. Close with $R_Z$.
>
> **⟨2⟩3. QED.** $L_Z=U^{-s}$. Apply $U^s$ to ⟨2⟩2.

**⟨1⟩3.** (c) holds.

**Proof.** Here $Z=V_I$ as an object. $q'$ is a morphism of $\mathcal C$ and $e^p$ is natural in $\mathcal C$, so
$$
 e^p_{V_I}(1_{F(p)}\otimes q')=(q'\otimes1_{F(p)})\,e^p_{F(p')V_I}=(q'\otimes1_{F(p)})(1_{F(p')}\otimes e^p_{V_I})(e^p_{F(p')}\otimes1_{V_I}).
$$
Insert this in (b) for $O_{q'}f$. The last factor acts on the source and is $c_{p,p'}$. The map $q$ acts on the word of $I'$ and commutes with $q'$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

### G6. Moving the half ring

**Setting.** Number the cells by $\mathbb Z/n$ with the seam between $n$ and $1$. $I=(0,\frac n2]$, $I_s=I+s$, and $I_s'$ is the complement. $U$ commutes with $\hat T$, so $\mathcal G_p$ and all spaces of eigenvectors with levels near a given limit level are spanned by joint eigenvectors of $U$. Let $U\Omega=\omega\Omega$. Then $\omega^n=1$ since $\theta_1=1$. For $X\in\mathcal G_W$ and $s\in\mathbb Z$ put
$$
 O^s_X=U^s\,O_{\omega^sU^{-s}X}\,U^{-s}.\tag{5}
$$
The linear map $X\mapsto q_X$ is fixed once for each $i$. For $0\le s\le\frac n2$, $O_X^s$ acts on the arc $I_s$, and its charge strand comes from the seam and crosses the cells $(0,s]$ by the half-braiding, by G5.1(b). By (3), $O_X\Omega\approx X$ for $X\in\mathcal G_W$, uniformly on bounded sets, so
$$
 O_X^s\Omega=\omega^{-s}U^sO_{\omega^sU^{-s}X}\Omega\approx X\qquad\text{uniformly in }s .\tag{6}
$$
Fix $\alpha\in(0,\frac1{16}]$ with $\alpha\le\frac{\alpha_*}2$, and put $j=\lfloor\alpha n\rfloor$ and $\mathbb L=(\frac n2+j,n]$. For $0\le s\le j$ the arc $I_s$ is disjoint from $\mathbb L$. Let $P\in\operatorname{Hom}(F(r)V_{\mathbb L},V_{\mathbb L})$ be a contraction of charge $r$ on $\mathbb L$, which is adjacent to the seam, and $\psi=\Omega P\in K_{r,n}$.

**Output G6.** *Let $e<\infty$ be a limit level, let $\Pi$ be the projection onto the eigenvectors with level tending to $e$, in every puncture, and put $\zeta=\Pi\psi$. For $X\in\mathcal G_p$:*

*(i) For $0\le s\le j$, uniformly, $\zeta$ is vacuum-like on $I_s$ and $O_X^s\zeta\approx\Pi(XP)$.*

*(ii) $\Pi O^s_X\zeta\approx O_X\zeta$ uniformly in $0\le s\le n$.*

*(iii) $O_X\zeta\circ c_{r,p}c_{p,r}\approx O_X\zeta$, where the double braiding acts on the source $F(p)F(r)$.*

*(iv) Let $\eta\in K_{r,n}$ be a bounded vector with $\Pi\eta\approx\eta$ and $O_X^s\eta\approx O_X\eta$ uniformly in $0\le s\le j$. Then*
$$
 \Pi O_X^s\eta\approx\Pi O_X\eta\ \text{ uniformly in }0\le s\le n,\qquad(\Pi O_X\eta)\circ c_{r,p}c_{p,r}\approx\Pi O_X\eta .
$$
*If in addition $\Pi O_X\eta\approx O_X\eta$, then the projection can be omitted on $O_X\eta$ in both statements.*

**⟨1⟩1.** For integers $0\le s\le j$, $U^{-s}\psi=(U^{-s}\Omega)P^{(s)}$ with a contraction $P^{(s)}$ of charge $r$ on $I'$, and $O_X^s\psi=(O_X^s\Omega)P$ **exactly**. Uniformly in these $s$, $O_X^s\psi\approx XP$.

**Proof.** Cut at $\frac n2+j$, so $\mathbb L$ is the second arc, and let $Z$ be the word of the first $s$ cells. G5.1(a) gives $U^{-s}(\Phi P)=(U^{-s}\Phi)P^{(s)}$ for $\Phi\in K_{w,n}$ and every $w$, with **the same** $P^{(s)}$ on the arc $(\frac n2+j-s,n]$. Since $s\le j$ this arc lies in $I'$. Extend $P^{(s)}$ by the identity on the cells $(\frac n2,\frac n2+j-s]$, which are farther from the seam in the bent word. No crossing is added. This gives the first claim with $\Phi=\Omega$. In (5) the operator $O_{\omega^sU^{-s}X}$ acts by composition on the left with a morphism on $I$, and $P^{(s)}$ by composition on the right, so
$$
 O_X^s(\Omega P)=U^s\big((O_{\omega^sU^{-s}X}U^{-s}\Omega)P^{(s)}\big)=U^s\big((U^{-s}O_X^s\Omega)P^{(s)}\big)=(O_X^s\Omega)P .
$$
The last step is G5.1(a) for $\Phi=O_X^s\Omega\in K_{p,n}$. Use (6), since right multiplication by a contraction does not increase $\|\cdot\|_2$.

**⟨1⟩2.** (i) holds.

**Proof.** By ⟨1⟩1 and G5 applied to $U^{-s}\psi=\omega^{-s}hP^{(s)}$, uniformly in $s\in[0,j]$ and for each $k\ge0$, $\hat T^{nk}\psi$ is vacuum-like on $I_s$ and
$$
 O_X^s\hat T^{nk}\psi\approx\hat T^{nk}O_X^s\psi\approx\hat T^{nk}(XP).
$$
The limits of the eigenvalues $e^{-\text{level}}$ of $\hat T^n$ are discrete in $(0,1]$ and accumulate only at $0$. So for every $\varepsilon'>0$ there is a fixed polynomial $\mathsf q$ with $\|\Pi-\mathsf q(\hat T^n)\|\le\varepsilon'+o(1)$. Uniformity over sequences $s_i\in[0,j_i]$ is uniformity in $s$.

**⟨1⟩3.** The first claim of (iv) holds.

> **⟨2⟩1.** Let $\zeta''$ be a unit joint eigenvector of $U$ and $\hat T$ in $K_{p\otimes r,n}$ with level tending to $e$. Up to an error $o(1)$ that is uniform in $s$, $f(s)=\langle\zeta'',(O_X^s-O_X)\eta\rangle$ is a sum $\sum_{k=1}^{M}b_kz_k^s$ with $|z_k|=1$ and $M$ bounded in $i$.
>
> **Proof.** $\|O_X^s\|$ is bounded uniformly in $s$, so $\eta$ can be replaced by $\Pi\eta$. Expand $X$ in joint eigenvectors of $U$ in $\mathcal G_p$ and $\Pi\eta$ in joint eigenvectors of $U$ in the range of $\Pi$ in $K_{r,n}$. For $UX=u_XX$, $U\zeta'=u'\zeta'$ and $U\zeta''=u''\zeta''$, (5) gives $\langle\zeta'',O_X^s\zeta'\rangle=(u''\omega\,\overline{u_X}\,\overline{u'})^s\langle\zeta'',O_X\zeta'\rangle$, because $O_X$ is linear in $X$. The numbers of these eigenvectors are bounded. The term at $s=0$ is constant and is one more exponential.
>
> **⟨2⟩2. QED.** By assumption $\max_{0\le s\le j}|f(s)|=o(1)$. Let $j<s\le n$, $\delta=\lfloor j/M\rfloor\ge1$, and let $\mu\ge0$ be least with $s-(\mu+1)\delta\le j$. Then $s-(\mu+1)\delta>j-\delta$, so the points $s-\nu\delta$, $\mu<\nu\le\mu+M$, lie in $[0,j]$. Apply L1 with $b_kz_k^s$ in place of $b_k$ and $z_k^{-\delta}$ in place of $z_k$. The constant depends only on $M$ and on a bound for $\mu\le n/\delta$, hence on $M$ and $\alpha$. So $f=o(1)$ uniformly on $[0,n]$. There is a bounded number of $\zeta''$, and they span the range of $\Pi$ in $K_{p\otimes r,n}$.

**⟨1⟩4.** The second claim of (iv) holds.

**Proof.** On $K_{w,n}$ the operator $U^{\pm n}$ is composition with $\theta_w^{\pm1}$ on the source. So by (5), with $\omega^n=1$, $U^{-n}X=X\circ\theta_p^{-1}$ and $U^{-n}\eta=\eta\circ\theta_r^{-1}$, where $p$ and $r$ may be reducible,
$$
 O_X^n\eta=(O_X\eta)\circ(\theta_p^{-1}\otimes\theta_r^{-1})\circ\theta_{p\otimes r}=(O_X\eta)\circ c_{r,p}c_{p,r} .
$$
The second equality is the balancing identity.
Precomposition with the double braiding commutes with $\hat T$, hence with $\Pi$. Use ⟨1⟩3 at $s=n$. The last sentence of (iv) is then immediate.

**⟨1⟩5.** (ii) and (iii) hold.

**Proof.** $\zeta$ satisfies all hypotheses of (iv). $\Pi\zeta=\zeta$. By (i), $O_X^s\zeta\approx\Pi(XP)\approx O_X\zeta$ uniformly in $0\le s\le j$, and therefore $\Pi O_X\zeta\approx O_X\zeta$.

**⟨1⟩6. QED.** Steps ⟨1⟩2–5.

**What moving the cuts gives, and what it does not.** Moving the cut alone does not show that two half-ring operators commute. The argument has three separate inputs.

1. *Exact commutation on disjoint arcs.* It holds for $O^s_X$ and $P$ for $0\le s\le j$ only.
2. *A comparison of operators.* $O_X$ and $O^s_X$ are different operators. They agree up to $o(1)$ on $\Omega$, by (6), and therefore on $\Omega P$, by input 1. Both arcs $I$ and $I_s$ are exact halves, so the error is $o(1)$ for each fixed $\alpha>0$, and no smallness of $\alpha$ is needed here.
3. *Continuation to all $s\le n$.* It uses that few exponentials contribute, by the heat bound, and Turán's inequality on a fixed fraction $\alpha$ of the circle. No bound on momenta is assumed.

The margin $\alpha$ enters again only through the supply of test vectors $\Omega P$. There an error that is small but fixed is harmless, by G7 ⟨1⟩1 and G8 ⟨1⟩1. Localisation on arcs much shorter than half is neither proved nor used.

### G7. Commutativity and accessible charges

**Definition.** Let $r\in\operatorname{Irr}Z(\mathcal C)$. It is *accessible* along the sequence if there are unit eigenvectors $Y_i\in K_{r,n_i}$ with bounded levels, a fixed $\alpha$ as in G6 and contractions $P_i$ of charge $r$ on $\mathbb L$ with $\limsup_i|\langle Y_i,\Omega P_i\rangle|>0$. A charge can have bounded levels and not be accessible. G7(ii) is a **necessary** condition on accessible charges. The converse, that every simple object of a local $A$-module is accessible, is not claimed.

**Output G7.** *(i) $A$ is commutative for the braiding of $Z(\mathcal C)$, hence connected étale, and $\theta_p=1$ whenever $N_p>0$. So for these data $\liminf_i\ell_p(n_i)>0$ if $\theta_p\ne1$.*

*(ii) Every accessible $r$ is a subobject of a local $A$-module in $Z(\mathcal C)$.*

**⟨1⟩1.** Let $\Pi_0$ be the projection onto $\mathcal G$. For $X\in\mathcal G_p$ and $X'\in\mathcal G_{p'}$, $\Pi_0O_X^sX'\approx X\circ X'$ uniformly in $0\le s\le n$. For $0\le s\le j$ also $O_X^sX'\approx X\circ X'$.

**Proof.** Let $X_1',\dots,X_N'$ be an orthonormal basis of $\mathcal G_{p'}$. By G3(ii) with $\eta=o(1)$ there are contractions $P_k$ on $\mathbb L$ with $\|\Omega P_k-X'_k\|_2\le2\delta(\alpha,o(1))$. Choose $\alpha$ fixed and so small that $2\delta(\alpha,0)\sqrt N<\frac12$. Then the vectors $\Pi_0\Omega P_k$ form a basis of $\mathcal G_{p'}$, with inverse coefficients bounded in $i$. Apply G6(i),(ii) with $e=0$ to each of them and use linearity. At $s=0$, $O_XX'=q_XX'\approx X\circ X'$.

**⟨1⟩2.** $X\circ X'=(X'\circ X)\,c_{p,p'}$ for $X\in\mathcal G_p$, $X'\in\mathcal G_{p'}$, with $c_{p,p'}=e^p_{F(p')}$ the braiding of $Z(\mathcal C)$ as in A1.

> **⟨2⟩1.** $O_X^{n/2}O_{X'}^0\Omega=(O^0_{X'}O_X^{n/2}\Omega)\,c_{p,p'}$ exactly.
>
> **Proof.** G5.1(c) with $f=\Omega$, $q'=q_{X'}$ and $q=q_{\omega^sU^{-s}X}$, $s=\frac n2$.
>
> **⟨2⟩2. QED.** $O_{X'}^0\Omega\approx X'$ and $O_X^{n/2}\Omega\approx X$ by (6), and $O^0_{X'}X\approx X'\circ X$ by (3). So $O_X^{n/2}X'\approx(X'\circ X)c_{p,p'}$, which lies in $\mathcal G$ up to $o(1)$. By ⟨1⟩1 at $s=\frac n2$, $\Pi_0O_X^{n/2}X'\approx X\circ X'$. Both sides of the claim are limits.

**⟨1⟩3.** (i) holds.

**Proof.** ⟨1⟩2 is $m=m\,c_{A,A}$. With G4 ⟨1⟩8 $A$ is commutative, separable and connected. Let $X\in\mathcal G_p$ be a unit vector, $p$ simple. By simplicity $R_p^*c_{p,\bar p}$ is a multiple of $\bar R_p^*$, and A1 item 4 gives $R_p^*c_{p,\bar p}=\theta_p^{-1}\bar R_p^*$. Since $c$ is unitary, $c_{p,\bar p}\bar R_p=\theta_p^{-1}R_p$. By ⟨1⟩2, $X\circ JX=(JX\circ X)c_{p,\bar p}$. Close with $\bar R_p$ and take the coefficient of $h$. This gives $b'(X,X)=\theta_p^{-1}b(X,X)$, and both forms are $1$ by G4 ⟨1⟩7. So $\theta_p=1$. If $\ell_p(n_i)\to0$ on a subsequence, then $N_p>0$ along a further one, to which this applies.

**⟨1⟩4.** Let $r$ be accessible. Pass to a subsequence on which the level of $Y_i$ tends to $e$ and $|\langle Y_i,\Omega P_i\rangle|\ge c>0$. Let $\Pi$ belong to $e$ and $\zeta=\Pi\Omega P$. Identify the spaces of eigenvectors with level tending to $e$ in the finitely many simple punctures $t$, of constant finite dimension, for different $i$. Let $X_a$ run through the fixed orthonormal bases of the $\mathcal G_p$ and $\iota_b$ through bases of the spaces $\operatorname{Hom}(t,p\otimes r)$. Pass to a further subsequence along which the finitely many vectors $\Pi(O_{X_a}\zeta)\iota_b$ and the matrix coefficients of the operators $\Pi O_{X_a}\Pi$ between these spaces converge. The algebra $A$ of G4 does not change. Let $M_t$ be the span of the limits of the vectors in puncture $t$. Then $M=\bigoplus_tt\otimes M_t$ is an $A$-module in $Z(\mathcal C)$ with action $X'\cdot\eta=\lim O_{X'}\eta$, and $M_r\ne0$.

**Proof.** $\langle Y_i,\zeta\rangle=\langle Y_i,\Omega P_i\rangle+o(1)$, because $\Pi Y_i=Y_i$ for large $i$. So the limit of $\zeta=O_h\zeta$ is a nonzero element of $M_r$. By G6(i) $\zeta$ is vacuum-like on $I$. By G5(ii) $O_X\zeta$ lies in the space at level $e$ up to $o(1)$, and $O_{X'}O_X\zeta\approx O_{X'\circ X}\zeta$ with $X'\circ X\in\mathcal G_{p'\otimes p}$, which decomposes into $\mathcal G_{p''}$ through isometries. So $M$ is stable, and the action is associative and unital. It is given by the limits of the matrix coefficients, so it does not depend on how a limit vector is written.

**⟨1⟩5.** $M$ is local.

**Proof.** Let $\eta=O_X\zeta$. For $0\le s\le j$, uniformly,
$$
 O_{X'}^s\eta\approx O_{X'}^sO_X^s\zeta\approx O^s_{X'\circ X}\zeta\approx O_{X'\circ X}\zeta\approx O_{X'}\eta .
$$
The first and third steps are G6(i), extended linearly to $\mathcal G_{p'\otimes p}$. The second is G5(ii) for the half $I_s$, on which $\zeta$ is vacuum-like. In detail, put $X_s=\omega^sU^{-s}X$, so that $O_{X'}^sO_X^s\zeta=U^sO_{X'_s}O_{X_s}U^{-s}\zeta\approx U^sO_{X'_s\circ X_s}U^{-s}\zeta$. By (3) and (5), $\omega^{-s}U^s(X'_s\circ X_s)\approx O_{X'}^sX$, and this is $\approx X'\circ X$ by the last claim of ⟨1⟩1. So $X'_s\circ X_s\approx\omega^sU^{-s}(X'\circ X)$, and the operator is $O^s_{X'\circ X}$ up to $o(1)$. The fourth is G5(ii) on $I$. By G5(i) $\eta$ is vacuum-like on $I$, and by G5(ii) $\hat T^n\eta\approx e^{-e}\eta$ and $\hat T^nO_{X'}\eta\approx e^{-e}O_{X'}\eta$. The level $e$ is isolated in the limit, so $\Pi\eta\approx\eta$ and $\Pi O_{X'}\eta\approx O_{X'}\eta$. By naturality the components $\eta\iota$ in the simple punctures $t$ satisfy all hypotheses of G6(iv). So the left action $\lambda\colon A\otimes M\to M$ satisfies $\lambda\,c_{M,A}c_{A,M}=\lambda$. Since $A$ is commutative, $\rho=\lambda c_{M,A}\colon M\otimes A\to M$ is a right action, and $\rho\,c_{A,M}c_{M,A}=\lambda\,c_{M,A}c_{A,M}\,c_{M,A}=\rho$. This is DMNO Definition 3.12, (19).

**⟨1⟩6. QED.** Steps ⟨1⟩3–5.

### G8. The half-gap theorem

**Output G8.** *Given $\mathcal C,E,\Delta,\alpha_*,\varepsilon$ there are $g>0$ and $n_*$ such that for every rule and every even $n\ge n_*$ with (H1), (H2) and (H3$_\varepsilon$), the level $0$ at size $n$ is simple in the sum over all punctures and lies in the unit puncture, and every other joint level at size $n$ is at least $g$.*

**⟨1⟩1.** If G8 fails, there are rules and $n_i\to\infty$ as in §3 with $A\ne1$ for which **every** $r\in\operatorname{Irr}Z(\mathcal C)$ is accessible.

**Proof.** If it fails, there are rules and $n_i\to\infty$ with a joint level tending to $0$ other than the unit ground. By (H2) with $\Delta>0$ it lies in a puncture $w\ne1$, the same for infinitely many $i$. So $N_w>0$ and $A\ne1$. For each $r$, (H3$_\varepsilon$) gives a unit eigenvector $Y\in K_{r,n_i}$ of level at most $\frac12\Delta-\varepsilon$. Fix $\alpha'>0$ with $\alpha'\le\min(\frac1{16},\frac{\alpha_*}2,\alpha_1)$. G3(iii) at $j=\lfloor\alpha'n_i\rfloor$ gives contractions $P$ on $\mathbb L$ with $\langle Y,\Omega P\rangle\ge c_0$. Here $V_b$ with $b=\frac n2-j$ is the word of $\mathbb L$.

**⟨1⟩2.** For a simple $A$-module $M$ in $Z(\mathcal C)$, $A$ connected étale, put $\dim_AM=d(M)/d(A)$. Then $\sum_M(\dim_AM)^2=\mathcal D^2/d(A)^2$ over the simple local $M$.

> **⟨2⟩1.** In a unitary fusion category $d=\operatorname{FPdim}$, and $\operatorname{FPdim}Z(\mathcal C)=\mathcal D^2$.
>
> **Proof.** $d$ is a character of the fusion ring with positive values on simple objects, and $\operatorname{FPdim}$ is the only one. $\sum_pd_p^2=\mathcal D^2$.
>
> **⟨2⟩2.** $\operatorname{FPdim}_{Z(\mathcal C)_A}(M)=\dim_AM$ for simple $A$-modules $M$.
>
> **Proof.** Let $X=\bigoplus_pp$ and $R=X\otimes A$. For modules $M'$, $R\otimes_AM'=X\otimes M'$, so $d(R\otimes_AM')=d(X)d(M')$. Every simple module is a summand of $R$, since $X\mapsto X\otimes A$ is surjective (DMNO p. 10). For simple modules $M',M''$ the multiplicity of $M''$ in $R\otimes_AM'$ is $\dim\operatorname{Hom}_A(R,M''\otimes_AM'^*)>0$. So multiplication by $R$ in the fusion ring of $Z(\mathcal C)_A$ is a matrix with positive entries, and $(d(M))_M$ and $(\operatorname{FPdim}M)_M$ are positive eigenvectors. By Perron and Frobenius they are proportional. At $M=A$ their ratio is $d(A)$.
>
> **⟨2⟩3. QED.** The local modules form a fusion subcategory, and its dimension is given by Corollary 3.32 for the nondegenerate category $Z(\mathcal C)$.

**⟨1⟩3.** If every simple $r$ is contained in a local $A$-module, then $d(A)=1$, so $A=1$.

**Proof.** Local modules are semisimple and their summands are local, so each $r$ lies in a simple local module $M_r$. Write $[M:r]$ for multiplicities in $Z(\mathcal C)$. By ⟨1⟩2
$$
 \sum_rd_r\sum_M(\dim_AM)[M:r]=\sum_M(\dim_AM)\,d(M)=d(A)\sum_M(\dim_AM)^2=\frac{\mathcal D^2}{d(A)}.
$$
The inner sum at $r$ is at least $\dim_AM_r\ge d_r/d(A)$, and $\sum_rd_r\cdot d_r/d(A)=\mathcal D^2/d(A)$. So equality holds for each $r$. For $r=1$, $\operatorname{Hom}(1,M)=\operatorname{Hom}_A(A,M)$, so only $M=A$ contributes, with multiplicity one and $\dim_AA=1$. Hence $1=1/d(A)$.

**⟨1⟩4. QED.** In ⟨1⟩1 all $r$ are accessible, so G7(ii) and ⟨1⟩3 give $A=1$, a contradiction. The level $0$ occurs in the unit puncture by VR0(ii).

**Constants.** $\delta$, $\alpha_1$, $c_0$ and $n_1$ in G3 can be written down. $g$ and $n_*$ come from compactness and have no rate. They do not depend on $u$, on $F$ or on the dimension of the local space.

### G9. One rule that passes the joint test

**Output G9.** *(i) Let one rule satisfy (Heat) at all sizes. Suppose there are $\Delta,\varepsilon>0$ such that for all large even $n$ the level $0$ of the unit puncture is simple, its other levels are at least $\Delta$, and $\ell_r(n)\le\frac12\Delta-\varepsilon$ for all $r$. Then the equivalent conditions of VR5 hold on every doubling orbit in $\mathcal N$. In particular VR5(b) holds, with the ratio of PR151.*

*(ii) Let $\mathcal X$ be a nonempty compact space and $u$ **one** object as in §1. For $x\in\mathcal X$ let $F_x\in\operatorname{End}(uu)$ be a rule, continuous in $x$, with $T_n(x)\ne0$ for **every** $x\in\mathcal X$ and **every** even $n\ge4$. Fix $E,\Delta,\varepsilon$ and **one** $n_0$ that does not depend on $H$. Suppose that for infinitely many $H$ there is **one** $x_H\in\mathcal X$ with $\varepsilon_m(x_H)\le E$ for all $m\in2\mathcal N$, $m\le H$, and with the bounds of (i) at **all** even $n\in[n_0,H]$. Then some $x\in\mathcal X$ satisfies the hypotheses of (i).*

**⟨1⟩1.** (i) holds.

**Proof.** (H1), (H2) with $\alpha_*=\frac12$ and (H3$_\varepsilon$) hold at all large even $n$. G8 gives VR5(c) on each orbit.

**⟨1⟩2.** (ii) holds.

**Proof.** The spaces $K_{p,n}$ do not depend on $x$, and $\lambda_n(x)>0$ is continuous. So the levels at a fixed size, with values in $[0,\infty]$, are continuous in $x$. At a fixed size the condition that the second level of the unit puncture, counted with multiplicity, is at least $\Delta$ is closed in $x$, and it implies simplicity of the first. The conditions on $\varepsilon_m$ and $\ell_r(n)$ are closed, as in PR164 T2 ⟨1⟩3. The sets defined by all conditions up to $H$ are closed, nonempty and decreasing. By compactness they have a common point.

**⟨1⟩3. QED.** Steps ⟨1⟩1–2.

**Scope of G9.** In (ii) a witness with good bounds only near $H$ is not enough. T2 of PR164 transports lightness to earlier sizes. No such transport is known for the neutral gap or for the constant $\frac12\Delta-\varepsilon$. G9 replaces one open hypothesis by others. It does not show that a rule with these bounds exists, for any category. The conjecture of [PR151](../vacuum-return/README.md#the-remaining-obstruction) stays open.

---

## 4. What the argument does not see

- **Inaccessible charges.** G7(ii) concerns accessible charges only. In a direct sum of two rules at equal bulk the charges of the second component can have bounded levels without being accessible from the ground state of the first. G8 does not contradict this. The ground state of the second component is a second level of the unit puncture. If it is at the joint top, (H2) fails. Otherwise it is at least $\Delta$ by (H2). A component with a higher neutral ground is therefore allowed, and (H3) asks that every charge still has a level below $\frac12\Delta$.
- **The neutral gap is essential.** If a second level of the unit puncture tends to $0$, $\mathcal G_1$ is larger than $\mathbb Ch$, and G3 and the connectedness of $A$ fail.
- **The factor $\frac12$.** It is lost in (1). Whether it is optimal is not known. The case that is not excluded is a charge whose lowest level lies in $[\frac12\Delta,\Delta)$ and whose lowest state is not accessible in the sense of G7.
- **Light in the sense of PR164 is not enough.** T1 bounds a minimum over a window by a constant $L_0$ that is much larger than $\frac12\Delta$. (H3) must be supplied at the size in question.
- **Marks.** G3(iii) gives a contraction on an arc shorter than half with a fixed overlap with the lowest state of each charge. This is a statement at the scale of the whole ring. It gives no marks at a much smaller scale, no return of marks and no estimate for products of marks.
- **Compatibility of the hypotheses.** It is not shown that (H1), (H2) and (H3) can hold together at arbitrarily large $n$, for any $\mathcal C$. G8 is an implication and could be vacuous for some categories.
- **Status of $A$.** In a sequence that satisfies (H1) and (H2) only, $A$ records which charges are degenerate with the vacuum in the limit. It is an algebra in $Z(\mathcal C)$ built from limits of matrix elements. That its local modules describe a phase or a continuum theory is an interpretation and is not proved or used. Under (H3) the algebra is trivial.
