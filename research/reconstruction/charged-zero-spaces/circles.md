# When is the algebra of zero spaces commutative?

*23 December 2026. PR168, second part (PR168.6–PR168.10), by Claude Opus 5.6. [Guide and scope](README.md) · [First part](algebra.md)*

**Question.** By [PR168.4](algebra.md#4-theorem-b-the-zero-spaces-form-an-algebra-in-the-centre) the vectors near the top of a transfer form an algebra in $Z(\mathcal C)$, which need not be commutative. What makes it commutative for a local rule on a ring?

**Answer.** A positive overlap on slightly more than half of the ring, between the vacuum and every charged vector near the top, as seen by neutral words (PR168.7). For a rule with the exact turn and bounded heat this overlap follows from a comparison with one slightly larger ring, provided one unit sum of traces is below $2$ (PR168.8). So a closed limit with a **simple** unit ground has a connected étale zero algebra (PR168.9). A nontrivial étale algebra is not excluded.

This part concerns rules (R) of [§2 of the first part](algebra.md#2-local-rules-are-of-class-p) and keeps its notation. $T_{z,n}$ acts on $K_{z,n}=\operatorname{Hom}(Fz,u^{2n})$ for every $z\in\mathcal Z$. A word $u^{2j}$ that starts at an odd strand is $j$ *cells*.

## 1. Rotation, endpoints and overlap

**Rotation.** $L_B:\operatorname{Hom}(Fz,BX)\to\operatorname{Hom}(Fz,XB)$ is the unitary bend of [A1](../../annulus-lattice.md#2-results). For $B=u^{2j}$ the self-duality of $u$ gives
$$
 L_Bh=\big((R_B^*\otimes1_X)(1_B\otimes h)\,e^z_B\otimes1_B\big)(1_{Fz}\otimes R_B) .                                        \tag{6}
$$
Let $U=L_{uu}$ on $K_{z,n}$, the rotation by one cell. By [PR168.0(ii)](algebra.md#2-local-rules-are-of-class-p) it commutes with $T_{z,n}$, and $U^j=L_{u^{2j}}$ for $1\le j\le n$ by A1 item 3. Put $D=U^{n/2}=L_W$.

**Endpoints.** Let $J$ be a word of consecutive strands with $u^{2n}=XJB$, $q\in\mathcal Z$ and $t\in\operatorname{Hom}(Fq\otimes J,J)$. Let $t^\flat\in\operatorname{Hom}(J\otimes Fq,J)$ be its bend, $R_J^*(t^\flat\otimes1_J)=R_J^*(1_J\otimes t)$. For **every** $z\in\mathcal Z$ the endpoint operator with the new charge on the right is
$$
 C_{J,t}:K_{z,n}\to K_{zq,n},\qquad C_{J,t}f=(1_X\otimes t^\flat\otimes1_B)\big(1_{XJ}\otimes(e^q_B)^*\big)(f\otimes1_{Fq}).           \tag{7}
$$
The old charge $z$ is a spectator.

**Overlap.** Arcs consist of whole cells. A unit vector $\xi\in K_{q,n}$ gives a state on the words $\operatorname{End}(I)$ of each arc $I$ of fewer than $n$ cells, also across the seam, through the operators $x_i$ of PR168.0(ii). Let $\sigma_\xi$ be its density for $\operatorname{Tr}_I$. Put $F_I(\xi,\rho)=\|\sigma_\xi^{1/2}\sigma_\rho^{1/2}\|_1$. This fidelity lies in $[0,1]$. It is $1$ exactly for equal states, and $0$ exactly if a projection in $\operatorname{End}(I)$ has the values $1$ and $0$. It does not decrease when $I$ is made smaller.

**Output PR168.6.** *(i) (Endpoints on every charged input.) Let $u^{2n}=YX'JB$. For every $z\in\mathcal Z$ and $f\in K_{z,n}$*
$$
 L_Y\big(C_{J,t}f\big)=C'_{J,t}\big(L_Yf\big)\in K_{zq,n},
$$
*where $C_{J,t}$ is (7) for the splitting $(YX')\,J\,B$ of $u^{2n}$, $C'_{J,t}$ is (7) with the same $t$ for the splitting $X'\,J\,(BY)$ of the rotated word, and $L_Y$ is the bend for $zq$ on the left and for $z$ on the right.*

*(ii) If $J$ lies in the second half $W'$, there is $t'\in\operatorname{Hom}(FqW,W)$, independent of $z$, with $\|t'\|\le d_q\|t\|$ and $\widehat{C_{J,t}f}=\hat f(1_{Fz}\otimes t')$.*

*(iii) Let $u^{2n}=XJB$ with $J$ and its complement $I=BX$ arcs. Then $\max\{|\langle\xi,C_{J,t}\rho\rangle|:\|t\|\le1\}=F_I(\xi,\rho)$ for unit vectors $\rho\in K_{1,n}$, $\xi\in K_{q,n}$.*

*(iv) Let $D$ act on $\operatorname{Hom}(FzW,W)$ through the hat. For $\xi\in\operatorname{Hom}(FpW,W)$ and $\zeta\in\operatorname{Hom}(FqW,W)$, with $p,q\in\mathcal Z$ and the braiding $c_{q,p}=e^q_{Fp}:qp\to pq$,*
$$
 D\big(\xi(1_{Fp}\otimes\zeta)\big)=D(\zeta)\,\big(1_{Fq}\otimes D(\xi)\big)\,(c_{q,p}^{-1}\otimes1_W).                         \tag{8}
$$
*For $z=1$, $D$ is the transpose and preserves positivity. In general $\|D(\xi)\|\le\sqrt{d_p}\,\|\xi\|$ in operator norm.*

**⟨1⟩1.** (i) holds.

**Proof.** Let $V=X'JB$, $f\in\operatorname{Hom}(Fz,YV)$ and $c=(1_{X'}\otimes t^\flat\otimes1_B)(1_{X'J}\otimes(e^q_B)^*):V\otimes Fq\to V$, so $C_{J,t}f=(1_Y\otimes c)(f\otimes1_{Fq})$. Insert this in (6) for $zq$, with $e^{zq}_Y=(e^z_Y\otimes1_{Fq})(1_{Fz}\otimes e^q_Y)$. With $g=(R_Y^*\otimes1_V)(1_Y\otimes f)e^z_Y:FzY\to V$,
$$
 L_YC_{J,t}f=(c\otimes1_Y)\,(g\otimes1_{FqY})\,\big(1_{Fz}\otimes(e^q_Y\otimes1_Y)(1_{Fq}\otimes R_Y)\big).
$$
Naturality of $e^q$ at $R_Y$ and $e^q_{YY}=(1_Y\otimes e^q_Y)(e^q_Y\otimes1_Y)$ give $(e^q_Y\otimes1_Y)(1_{Fq}\otimes R_Y)=(1_Y\otimes(e^q_Y)^*)(R_Y\otimes1_{Fq})$. So the right side is $(c\otimes1_Y)(1_V\otimes(e^q_Y)^*)(L_Yf\otimes1_{Fq})$. Since $(e^q_{BY})^*=((e^q_B)^*\otimes1_Y)(1_B\otimes(e^q_Y)^*)$, this is $C'_{J,t}L_Yf$.

**⟨1⟩2.** (ii) holds.

**Proof.** Let $W'=X_1JB$. In (7) the coupon is $1_W\otimes s$ with $s=(1\otimes t^\flat\otimes1)(1\otimes(e^q_B)^*):W'Fq\to W'$. Bend $s$ to $t'$ by $R_W^*(s\otimes1_W)=R_W^*(1_W\otimes t')$. By interchange $\widehat{C_{J,t}f}=(1_W\otimes R_W^*(s\otimes1_W))(f\otimes1_{FqW})=\hat f(1_{Fz}\otimes t')$. The transpose preserves the norm and bending one line $Fq$ costs at most $\sqrt{d_q}$. This happens twice.

**⟨1⟩3.** (iii) holds.

**Proof.** Apply $L_B^{-1}$, which takes $u^{2n}=XJB$ to $BXJ=IJ$, to both vectors. By (i) with $Y=B$, $L_B^{-1}C_{J,t}\rho$ is the endpoint operator of $J$, now the last word of $BXJ$, applied to $L_B^{-1}\rho$. By PR168.0(ii) the states on $\operatorname{End}(I)$ do not change. So let $u^{2n}=IJ$. For $f\in\operatorname{Hom}(Fz,IJ)$ put $\check f=(1_I\otimes R_J^*)(f\otimes1_J)\in\operatorname{Hom}(FzJ,I)$. This is unitary by A1(P), and the word $x\in\operatorname{End}(I)$ acts by $\check f\mapsto x\check f$, so $\sigma_\xi=\check\xi\check\xi^*$. By the definition of $t^\flat$ and interchange, the check of $C_{J,t}\rho$ is $\check\rho\,t$. So the maximum is that of $|\operatorname{Tr}(\check\xi^*\check\rho\,t)|$ over contractions $t\in\operatorname{Hom}(FqJ,J)$, which is $\|\check\xi^*\check\rho\|_1$. By polar decomposition $\check\xi=\sigma_\xi^{1/2}v$ and $\check\rho=\sigma_\rho^{1/2}v'$ with partial isometries whose ranges are the supports, so this is $F_I(\xi,\rho)$.

**⟨1⟩4.** (iv) holds.

> **⟨2⟩1.** $D(\xi)=\xi^{\rm T}e^p_W$ with $\xi^{\rm T}=(R_W^*\otimes1_W)(1_W\otimes\xi\otimes1_W)(1_{WFp}\otimes R_W):W\otimes Fp\to W$.
>
> **Proof.** The inverse of the hat is $f=(\xi\otimes1_W)(1_{Fp}\otimes R_W)$. By (6) $L_Wf=(ge^p_W\otimes1_W)(1\otimes R_W)$ with $g=(R_W^*\otimes1_W)(1_W\otimes f)=\xi^{\rm T}$. The hat straightens the last bend and leaves $ge^p_W$.
>
> **⟨2⟩2.** $\big(\xi(1_{Fp}\otimes\zeta)\big)^{\rm T}=\zeta^{\rm T}(\xi^{\rm T}\otimes1_{Fq})$.
>
> **Proof.** On the right the output of $\xi^{\rm T}$ is the second leg of a cup $R_W$ whose first leg enters $\xi$. It meets the cap $R_W^*$ that ends the output of $\zeta$. The zigzag joins the output of $\zeta$ to the input of $\xi$.
>
> **⟨2⟩3.** (8) holds.
>
> **Proof.** With $e^{pq}_W=(e^p_W\otimes1_{Fq})(1_{Fp}\otimes e^q_W)$ the left side is $\zeta^{\rm T}(D\xi\otimes1_{Fq})(1_{Fp}\otimes e^q_W)$. Naturality of $e^q$ at $D\xi:FpW\to W$ and $e^q_{FpW}=(1_{Fp}\otimes e^q_W)(e^q_{Fp}\otimes1_W)$ give $D(\zeta)(1_{Fq}\otimes D\xi)=\zeta^{\rm T}e^q_W(1_{Fq}\otimes D\xi)=\zeta^{\rm T}(D\xi\otimes1_{Fq})(1_{Fp}\otimes e^q_W)(c_{q,p}\otimes1_W)$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** For $z=1$, $D(\xi)=\xi^{\rm T}=\xi^\vee$. In general $\xi^{\rm T}$ is the transpose of $\xi$, which has the same norm, with one line $Fp$ bent.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩1–4.

## 2. Commutativity from overlap on slightly more than half a ring

**Imports.**

| Import | Statement used |
|---|---|
| [Carpi, Gaudio, Giorgetti and Hillier, arXiv:2211.12790](https://arxiv.org/pdf/2211.12790#page=9), Proposition 2.22, p. 9, and Remark 2.24, p. 10 | A commutative standard Q-system in a braided C\*-tensor category has trivial twist. Commutativity is invariant under equivalence of algebras |
| [Davydov, Müger, Nikshych and Ostrik, arXiv:1009.2117v2](https://arxiv.org/pdf/1009.2117v2#page=7), Definition 3.1, p. 7, and Corollary 3.32, p. 15 | *Étale* means commutative and separable. For a connected étale $A$ in a nondegenerate $\mathcal B$, the local modules have dimension $\operatorname{FPdim}(\mathcal B)/\operatorname{FPdim}(A)^2$ |

$\mathcal Z$ is unitary, so its categorical and Frobenius–Perron dimensions agree, and $\operatorname{FPdim}(\mathcal Z)=\mathcal D^2$.

**Output PR168.7 (a criterion without heat).** *Let (Z) of the [first part](algebra.md#4-theorem-b-the-zero-spaces-form-an-algebra-in-the-centre) hold for the transfers $T_{n_i}$ of rules (R), which may vary with $i$, at even sizes $n_i$, and let $N_1=1$. Let $\rho_i$ span the range of $\Pi_{1,i}$. Suppose there are $\delta\in(0,\frac12)$ and $c_0>0$ such that for all large $i$: $\delta n_i\ge1$, and*
$$
 F_I(\xi_i,\rho_i)\ge c_0\quad\text{for every }q,\text{ every unit }\xi_i\in\operatorname{ran}\Pi_{q,i}\text{ and every arc }I\text{ of at most }(\tfrac12+\delta)n_i\text{ cells.}          \tag{9}
$$
*Then the algebra $A$ of PR168.4 is commutative. So it is equivalent to a connected étale algebra of $Z(\mathcal C)$, $\theta_p=1$ whenever $N_p>0$, and $d_A=\sum_pd_pN_p\le\mathcal D$.*

Any $c_0>0$ will do, but it must be the same for all late sizes, arcs, charges and unit zero vectors. This says that no sequence of neutral words on slightly more than half of the ring separates zero vectors perfectly from the vacuum in the limit. That no word does so at each finite size is weaker. The proof uses (9) only for arcs $I$ whose complement lies in $W'$.

**⟨1⟩1.** For large $i$, $\rho_i$ can be taken positive in $\operatorname{End}(W_i)$, $D\rho_i=\rho_i$, and $U\rho_i=\chi_i\rho_i$ with $\chi_i^{n_i/2}=1$. Put $\tilde U_i=\chi_i^{-1}U$ in every puncture. Then $\tilde U_i\rho_i=\rho_i$ and $\tilde U_i^{n_i/2}=D$.

**Proof.** $\Pi_{1,i}$ is a spectral projection of rank one and $\|T_1\|=\lambda$, so its range is the top space, which contains a positive vector by PR168.2(i). $U$ and $D$ commute with $T_1$, so they multiply $\rho_i$ by phases. $D$ preserves positivity by PR168.6(iv), so its phase is $1$.

**⟨1⟩2.** Work in the limit spaces of the first part. $U$-powers, endpoints and $\Pi$ act on the $\mathcal H_z$. For every sequence of arcs $J_i\subset W'_i$ of at least $(\frac12-\delta)n_i$ cells and every simple $q$
$$
 \mathcal E_q=\{\Pi C_{J,t}\rho:\ t=(t_i),\ t_i\in\operatorname{Hom}(FqJ_i,J_i),\ \sup_i\|t_i\|<\infty\} .                              \tag{10}
$$

**Proof.** The right side is a linear subspace of the finite-dimensional $\mathcal E_q$. If it is proper, let $\xi\in\mathcal E_q$ be a unit vector orthogonal to it. Represent $\xi$ by unit vectors $\xi_i\in\operatorname{ran}\Pi_{q,i}$. The complement of $J_i$ has at most $(\frac12+\delta)n_i$ cells. By PR168.6(iii) and (9) there are contractions $t_i$ with $\langle\xi_i,C_{J_i,t_i}\rho_i\rangle\ge c_0$ for large $i$. So $\langle\xi,\Pi C_{J,t}\rho\rangle=\langle\xi,C_{J,t}\rho\rangle\ge c_0$, a contradiction.

**⟨1⟩3.** Let $J_i\subset W'_i$ be arcs and $\xi\in\mathcal E_p$. Then $\mu(\xi,\Pi C_{J,t}\rho)=\Pi C_{J,t}\xi$, where on the right $C_{J,t}:\mathcal H_p\to\mathcal H_{pq}$.

**Proof.** By PR168.6(ii) $C_{J,t}\eta=\eta(1\otimes t')$ on every $\mathcal H_z$ with a bounded sequence $t'$. By (4) and since left and right multiplications commute, $L_\xi C_{J,t}\rho=x_\xi\iota_p(\rho t')=(x_\xi\iota_p\rho)(1_{Fp}\otimes t')=C_{J,t}\xi$. Then $\mu(\xi,\Pi C_{J,t}\rho)=L_\xi\Pi C_{J,t}\rho=\Pi L_\xi C_{J,t}\rho$ by PR168.4(iii).

**⟨1⟩4.** Let $0\le r_i\le\delta n_i$ be integers and $V=\lim\tilde U_i^{r_i}$, a unitary on each $\mathcal H_z$ that commutes with $\Pi$ and fixes $\rho$. Then $V\mu(\xi,\zeta)=\mu(V\xi,V\zeta)$ for $\xi\in\mathcal E_p$, $\zeta\in\mathcal E_q$ and simple $p,q$.

**Proof.** Let $J_i$ be the first $n_i/2-r_i$ cells of $W'_i$ and $J_i^+$ the last $n_i/2-r_i$ cells of $W'_i$, the translate of $J_i$ by $r_i$ cells. Both have at least $(\frac12-\delta)n_i$ cells and lie in $W'_i$. The word $Y_i$ of the first $r_i$ cells of the ring is disjoint from $J_i^+$, and $U^{r_i}=L_{Y_i}$ moves it to the end, which takes $J_i^+$ to $J_i$. PR168.6(i), with the scalar $\chi_i^{-r_i}$ on both sides, gives
$$
 VC_{J^+,t}=C_{J,t}V\qquad\text{on }\mathcal H_z\text{ for every }z .                                                          \tag{11}
$$
By ⟨1⟩2 write $V\zeta=\Pi C_{J,t}\rho$. By (11) with $z=1$ and $V\rho=\rho$, $\zeta=\Pi C_{J^+,t}\rho$. Now ⟨1⟩3 for $J^+$, then (11) with $z=p$, then ⟨1⟩3 for $J$ give
$$
 V\mu(\xi,\zeta)=V\Pi C_{J^+,t}\xi=\Pi C_{J,t}V\xi=\mu(V\xi,\Pi C_{J,t}\rho)=\mu(V\xi,V\zeta).
$$

**⟨1⟩5.** $D\mu(\xi,\zeta)=\mu(D\xi,D\zeta)$ for $\xi\in\mathcal E_p$, $\zeta\in\mathcal E_q$.

**Proof.** Since $\lfloor\delta n_i\rfloor\ge\frac12\delta n_i$, $D=\tilde U_i^{n_i/2}$ is a product of at most $1+1/\delta$ factors as in ⟨1⟩4. The number of factors is constant along the ultrafilter. $V\mathcal E_p=\mathcal E_p$, so the identities compose.

**⟨1⟩6.** $D\mu(\xi,\zeta)=\mu(D\zeta,D\xi)\,(c_{q,p}^{-1}\otimes1)$ for $\xi\in\mathcal E_p$, $\zeta\in\mathcal E_q$.

**Proof.** Bounded sequences are strongly dense in $\mathcal M$. By Kaplansky's density theorem applied in $\mathcal M^z$ for $z=1\oplus p\oplus pq$, there are bounded sequences $w^{(j)}=(w^{(j)}_i)_i$, $w_i^{(j)}\in\operatorname{Hom}(FpW_i,W_i)$, with $\|w^{(j)}\|\le\|x_\xi\|$ such that $w^{(j)}\iota_p(\rho)\to\xi$ and $w^{(j)}\iota_p(\zeta)\to\mu(\xi,\zeta)$ as $j\to\infty$. By (8) with $\zeta_i$ and with $\rho_i=D\rho_i$ in place of $\zeta$,
$$
 D\big(w^{(j)}\iota_p(\zeta)\big)=D\zeta\,\big(1_{Fq}\otimes D(w^{(j)})\big)(c_{q,p}^{-1}\otimes1),\qquad D\big(w^{(j)}\iota_p(\rho)\big)=\rho\,D(w^{(j)}) .
$$
The $D(w^{(j)})$ are bounded sequences by PR168.6(iv). By (4) $D\zeta=x_{D\zeta}\iota_q(\rho)$, so $D\zeta(1\otimes D(w^{(j)}))=x_{D\zeta}\,\iota_q\big(\rho D(w^{(j)})\big)\to x_{D\zeta}\,\iota_q(D\xi)=\mu(D\zeta,D\xi)$.

**⟨1⟩7. QED.**

**Proof.** ⟨1⟩5 and ⟨1⟩6 give $\mu(\xi',\zeta')=\mu(\zeta',\xi')(c_{q,p}^{-1}\otimes1)$ for all $\xi'=D\xi\in\mathcal E_p$, $\zeta'=D\zeta\in\mathcal E_q$. This is commutativity of $A$ for a braiding of $\mathcal Z$, and commutativity for a braiding and for its inverse are the same. By PR168.4(ii) $A$ is equivalent to a standard Q-system. It is still commutative, it is connected, and a Q-system is separable, so it is étale. The first import gives $\theta_p=1$. The second gives $\mathcal D^2/d_A^2\ge1$, since the unit local module $A$ has dimension at least one.

**Why more than half.** By PR168.4(iii) a zero vector $\xi=x_\xi\iota\rho$ is made from the vacuum by one operation on $W$ and, since $x_\xi$ is in the centraliser, by one on $W'$. The commutation in ⟨1⟩3 needs an arc $J$ inside **both** $W'$ and its translate. So exact halves are not enough, and the overlap must be known on the complement $I$, which exceeds one half. No access from arcs of a fixed fraction well below one half is claimed.

## 3. Two rings of nearly equal size

**Origin.** The Cauchy–Schwarz estimate between two circumferences, step ⟨1⟩3 below, first appeared in a parallel draft on relative entropy between a ring and the plane, now the separate study PR169. It was found there independently of this study, as a lemma for insertions on at most half of a ring, and was pointed out to the author of this part. The credit for the inequality belongs there. The estimate, its orientation and the constant are proved here again from the listed inputs only. No statement below depends on that draft, and its own comparison of nearby sizes was not used. The reflected strip for Hamiltonian bonds is [PR11 W1](../windows.md#1-a-quantitative-change-of-circumference).

**Inputs.**

| Input | Statement used |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), with ⟨1⟩1 of its proof | For every oriented labelled torus diagram the traces $g_w$ in the turned reading are $\sum_pC_{wp}f_p$, with $f_p$ the time traces and $C$ invertible. The adjoint of the operator of a band is its reflection reversing its own time, with the adjoint coupons |
| [PR10 T-A, inputs](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | $(C^{-1})_{1w}=d_w/\mathcal D$ and $|(C^{-1})_{pw}|\le d_pd_w/\mathcal D$ |
| [VR0(i), (ii), (iv)](../vacuum-return/closed.md#1-families-of-transfers) | $\sum_pd_p\operatorname{Tr}T_{p,n}^m=\mathcal D\operatorname{Tr}T_{1,m}^n$ for even $n,m\ge4$, and $\lambda_n=\|T_{1,n}\|$ |
| [PR160 B](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term), [PR160 U0](../intermediate-sizes/progression.md#3-nonvanishing-at-every-size) | The bulk limit is finite, $\Lambda_l-fl$ is nonnegative, nonincreasing and convex in even $l\ge4$. One nonzero transfer gives nonzero transfers at all even sizes at least four |
| [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area) | $l(\Lambda_l-fl)\le\frac23\log(1+E)$ on the orbit |

**Data (H).** A rule (R) with $T_l\ne0$ at one even $l\ge4$, hence at all of them. A doubling orbit $\mathcal O=\{\nu2^k:k\ge0\}$, $\nu\ge4$ even, with **(Heat)**: $\varepsilon_l\le E$ for $l\in2\mathcal O$, where $1+\varepsilon_l=\mathcal D^{-1}Q_l(l/2)$. Put
$$
 \Lambda_l=\log\lambda_l,\quad f=\lim_{l\in\mathcal O}\Lambda_l/l,\quad h(l)=\Lambda_l-fl,\quad M_0=\tfrac23\log(1+E),
$$
$$
 q_l(m)=\operatorname{Tr}\big[(T_{1,l}/\lambda_l)^m\big],\qquad Q_l(m)=\sum_pd_p\operatorname{Tr}\big[(T_{p,l}/\lambda_l)^m\big] .
$$
For $X\in\operatorname{End}(u^n)$ let $X^{\rm r}=(X^*)^\vee$, the transpose for the nested cup of $u^n$ applied to $X^*$.

**Output PR168.8.** *(i) Let $\ell,n$ be even with $4\le n<2\ell$, $n'=2\ell-n\ge4$, $m\ge4$ even, and $0\le X\in\operatorname{End}(u^n)$ a word on $n/2$ cells. For every $p$*
$$
 \big\|T_{p,\ell}^{m/2}\,X\,T_{p,\ell}^{m/2}\big\|^2\ \le\ \lambda_{n'}^{\,m}\ \operatorname{Tr}_{K_{1,n}}\big(T_{1,n}^m\,(X\otimes X^{\rm r})\big).        \tag{12}
$$
*On the left $X$ acts on $n/2$ cells of the ring of $\ell$ cells. On the right it acts on the first half of the ring of $n$ cells and $X^{\rm r}$ on the second half. No heat bound is used.*

*(ii) Assume (H) as defined above. Let $\ell\in\mathcal O$, $\ell\ge2\nu$, let $K\ge1$ be a power of two and $n$ even with $\ell<n\le\frac32\ell$. Put $\eta=(n-\ell)/\ell$ and for $e\ge0$*
$$
 \Gamma(e)=q_\ell(K\ell)\,\exp\big(5KM_0\,\eta+2Ke\big).                                                                   \tag{13}
$$
*Let $\rho$ be a unit top vector of $T_{1,\ell}$ and $\xi\in K_{p,\ell}$, for any $p$, a unit vector in the span of the eigenvectors of $T_{p,\ell}$ with eigenvalues at least $\lambda_\ell e^{-e/\ell}$. If $\Gamma(e)<2$, then for every arc $I$ of at most $n/2=\frac{1+\eta}2\ell$ cells*
$$
 F_I(\xi,\rho)\ \ge\ \frac2{\Gamma(e)}-1\ >\ 0 .                                                                         \tag{14}
$$

The condition $\Gamma(e)<2$ contains $q_\ell(K\ell)<2$, so the unit top at $\ell$ is then simple. (Heat) alone does not give it.

**⟨1⟩1.** *(The strip.)* Fix even $m\ge4$, an integer $N\ge1$ and $0\le X\in\operatorname{End}(u^n)$. For each simple $w\in\mathcal Z$ there are operators $S_w\ge0$ and $V_w(X)$ on $\operatorname{Hom}(Fw,u^{2mN})$, which do not depend on the size of the ring, such that for the turned traces $g_w$
$$
 g_w\big[(T_l^mX)^N\big]=\operatorname{Tr}\big(V_w(X)S_w^{\,l-n/2}\big)\ \ (l>n/2),\quad g_w\big[T_l^{mN}\big]=\operatorname{Tr}S_w^{\,l},\quad g_w\big[(T_n^m(X\otimes X^{\rm r}))^N\big]=\operatorname{Tr}\big(V_w(X^{\rm r})V_w(X)\big),
$$
$l\ge4$ even in the second formula and $l$, $n$ even throughout.

> **⟨2⟩1.** *Coordinates.* $\operatorname{Tr}\big[(T_l^mX)^N\big]$ is the time trace of a torus diagram with $2l$ columns and $2mN$ rows. The coupon in column $i$ joins the strands $i,i+1$. Columns with odd $i$ carry the gates of $\mathsf A$ and lie inside cells. Columns with even $i$ carry those of $\mathsf B$ and lie between cells, with $i=0\equiv2l$ across the seam. In $N$ marked rows the layer $\mathsf A$ is replaced by $\mathsf A^{1/2}X\mathsf A^{1/2}$, and $X$ meets the strands $1,\dots,n$ only.
>
> **Proof.** By cyclicity, since $T^m=\mathsf A^{1/2}\mathsf B(\mathsf A\mathsf B)^{m-1}\mathsf A^{1/2}$. $n$ is even, so $X$ covers $n/2$ whole cells and lies strictly between the columns $0$ and $n$.
>
> **⟨2⟩2.** *Turned layers.* In the reading with space, from left to right, as the new time, a vertical line between two columns crosses $2mN$ strands. An unmarked column is a product of $mN$ copies of $S(G)=G$ on disjoint pairs. So it is a positive operator, $\mathcal A_w$ for odd and $\mathcal B_w$ for even columns.
>
> **Proof.** This is VR0 ⟨1⟩4. The seam of the turned word is a horizontal line that misses the coupons and the rows of $X$. The pair across it is recut by A1.
>
> **⟨2⟩3.** Put $S_w=\mathcal B_w^{1/2}\mathcal A_w\mathcal B_w^{1/2}\ge0$ and $V_w(X)=\mathcal B_w^{1/2}\mathcal V_w(X)\mathcal B_w^{1/2}$, with $\mathcal V_w(X)$ the band of the columns $1,\dots,n-1$ that contains the $N$ coupons $X$. The first two formulas hold.
>
> **Proof.** One cell without mark, from the middle of its left to the middle of its right boundary column, is $S_w$. The first $n/2$ cells are $V_w(X)$. In every row of a column outside $1,\dots,n-1$ the two factors $G^{1/2}$ next to a marked row multiply to $G$. Consecutive bands compose by A52.1, and at each common boundary $\mathcal B_w^{1/2}\mathcal B_w^{1/2}=\mathcal B_w$. The new time starts at column $0$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** For the third formula the ring has $n$ cells. The first $n/2$ carry the coupons $X$ and come first in the new time. The other $n/2$ carry $X^{\rm r}$ in the same rows. The two bands meet in the columns $n$ and $0\equiv2n$, where the half layers multiply to $\mathcal B_w$.

**⟨1⟩2.** *(The reflection.)* $V_w(X)^*=V_w(X^{\rm r})$.

> **⟨2⟩1.** *One coupon.* Let $Y\in\operatorname{End}(u^k)$. Read with rightward time, the coupon $Y$ with all legs leaving to the right is $(Y\otimes1)R_{u^k}\in\operatorname{Hom}(1,u^k\otimes u^k)$, with the legs from top to bottom in the order top $1,\dots,k$, bottom $k,\dots,1$. The coupon $Y$ with all legs entering from the left is $R_{u^k}^*(1\otimes Y)\in\operatorname{Hom}(u^k\otimes u^k,1)$, with the order top $k,\dots,1$, bottom $1,\dots,k$.
>
> **Proof.** The turn is orientation preserving, so the turned word is read from top to bottom. Bending the top legs over to the right puts leg $1$ outermost, and to the left it puts leg $k$ outermost. The nested cup pairs the legs accordingly.
>
> **⟨2⟩2.** The adjoint of the first form of $Y$ is the second form of $Y^{\rm r}$.
>
> **Proof.** The adjoint is $R^*(Y^*\otimes1)=R^*(1\otimes(Y^*)^\vee)$ by (T) of A1. As a drawing it is the mirror image in a vertical line. The $j$th leg from the left goes to the $j$th leg from the right, at the same height.
>
> **⟨2⟩3.** $G^{\rm r}=G$ and $(G^{1/2})^{\rm r}=G^{1/2}$.
>
> **Proof.** $G^\vee=S^2(G)=G$, and the transpose is a star-preserving anti-automorphism.
>
> **⟨2⟩4. QED.**
>
> **Proof.** By A52.1 ⟨1⟩1, applied in the turned reading, $V_w(X)^*$ is the band reflected in a vertical line with the adjoint turned coupons. Reflection sends the strand $i$ to $n+1-i$ and the column $i$ to $n-i$. So it reverses the order of the columns, which is the order of the turned layers, and, as $n$ is even, preserves their parity. It preserves the rows, and so the order of the coupons within each turned layer. By ⟨2⟩2 every $X$ becomes $X^{\rm r}$, and by ⟨2⟩3 every gate and half gate of the band is unchanged. The end layers $\mathcal B_w^{1/2}$ are self-adjoint. Cups, caps and passages of the turned seam go to their adjoints. The same rule for a general self-dual strand is used in PR11 W1 ⟨1⟩2 ⟨2⟩2.

**⟨1⟩3.** (i) holds.

> **⟨2⟩1.** For every $N\ge1$, $\ \big|\operatorname{Tr}_{K_{p,\ell}}\big[(T_\ell^mX)^N\big]\big|\le d_p\,\Big(\operatorname{Tr}_{K_{1,n}}\big[(T_n^m(X\otimes X^{\rm r}))^N\big]\Big)^{1/2}\Big(\operatorname{Tr}\big[T_{1,n'}^{mN}\big]\Big)^{1/2}$.
>
> **Proof.** By ⟨1⟩1, Cauchy–Schwarz for the Hilbert–Schmidt product and ⟨1⟩2,
> $$
>  \big|\operatorname{Tr}V_w(X)S_w^{\ell-n/2}\big|^2\le\operatorname{Tr}\big(V_w(X)^*V_w(X)\big)\operatorname{Tr}S_w^{2\ell-n}=g_w\big[(T_n^m(X\otimes X^{\rm r}))^N\big]\,g_w\big[T_{n'}^{mN}\big] .
> $$
> Here $\ell-n/2$ is a positive integer and both factors are nonnegative. The time trace in puncture $p$ is $\sum_w(C^{-1})_{pw}g_w$, of modulus at most $d_p\sum_w\frac{d_w}{\mathcal D}|g_w|$. Apply Cauchy–Schwarz to the sum over $w$ with the weights $d_w/\mathcal D=(C^{-1})_{1w}$. The two weighted sums are the time traces in the unit puncture.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The left side of ⟨2⟩1 is the trace of the $N$th power of the positive operator $T_{p,\ell}^{m/2}XT_{p,\ell}^{m/2}$. The first trace on the right is that of the $N$th power of $T_{1,n}^{m/2}(X\otimes X^{\rm r})T_{1,n}^{m/2}$, which is positive since $X^{\rm r}\ge0$ commutes with $X$. Take $N$th roots and let $N\to\infty$ at fixed $\ell,n,m,X$. This bounds the square of the norm on the left by $\lambda_{n'}^m$ times the norm on the right, and that norm is at most the trace.

**⟨1⟩4.** Let $\tau(Y)=\operatorname{Tr}(T_{1,n}^mY)/\operatorname{Tr}T_{1,n}^m$ for words $Y$ on the ring of $n$ cells. Then $\tau(X\otimes X^{\rm r})\le\tau(X^2\otimes1)$ for $0\le X\in\operatorname{End}(u^n)$.

**Proof.** $\tau$ is a state and $(X^{\rm r})^2=(X^2)^{\rm r}$. So $\tau(X\otimes X^{\rm r})^2\le\tau(X^2\otimes1)\,\tau(1\otimes(X^2)^{\rm r})$. For $Y=X^2$, translation by $n/2$ cells and ⟨1⟩1–2 with $l=n$ and $N=1$ give $\operatorname{Tr}(T_{1,n}^m(1\otimes Y^{\rm r}))=\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}(V_w(Y)^*S_w^{n/2})$, the complex conjugate of $\operatorname{Tr}(T_{1,n}^m(Y\otimes1))\ge0$. So the two factors agree.

**⟨1⟩5.** Under the hypotheses of (ii) put $m=K\ell$. For $0\le X\in\operatorname{End}(I)$ with $I$ an arc of $n/2$ cells, $\omega_\xi(X)^2\le\Gamma(e)\,\tau(X^2)$.

> **⟨2⟩1.** $\omega_\xi(X)^2\le q_n(m)\,\exp\big\{m\,[h(n)+h(n')-2h(\ell)]+2Ke\big\}\,\tau(X^2)$.
>
> **Proof.** By rotation let $I$ be the first $n/2$ cells. The new $\xi$ satisfies the same hypothesis. $\xi=T_{p,\ell}^{m/2}\xi'$ with $\|\xi'\|^2\le\lambda_\ell^{-m}e^{em/\ell}=\lambda_\ell^{-m}e^{Ke}$. So $\omega_\xi(X)\le\lambda_\ell^{-m}e^{Ke}\|T_{p,\ell}^{m/2}XT_{p,\ell}^{m/2}\|$. Square, and use (12), ⟨1⟩4 and $\operatorname{Tr}T_{1,n}^m=\lambda_n^mq_n(m)$. The terms linear in $f$ cancel because $n+n'=2\ell$. All sizes are even. $n'\ge\ell/2\ge\nu\ge4$ and $m\ge4$.
>
> **⟨2⟩2.** $q_n(m)\le q_\ell(m)\exp\big\{m\,[h(\ell)-h(n)]+(n-\ell)h(m)\big\}$.
>
> **Proof.** VR0(i) at $(m,l)$ reads $q_l(m)=\mathcal D^{-1}\lambda_l^{-m}\lambda_m^{\,l}\,Q_m(l)$ for $l=n,\ell$. $Q_m(n)\le Q_m(\ell)$ as $n\ge\ell$. The terms in $f$ cancel in the quotient.
>
> **⟨2⟩3.** $m\,[h(n')-h(\ell)]\le4KM_0\eta$ and $(n-\ell)h(m)\le KM_0\eta$.
>
> **Proof.** $n'=\ell-\eta\ell$ lies in $[\ell/2,\ell]$, and $\ell/2\in\mathcal O$. By convexity $h(n')-h(\ell)\le2\eta\,[h(\ell/2)-h(\ell)]\le2\eta\,h(\ell/2)\le4\eta M_0/\ell$. As $m=K\ell\in\mathcal O$, $h(m)\le M_0/(K\ell)$, so the second number is at most $\eta M_0/K\le KM_0\eta$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** In the product of ⟨2⟩1 and ⟨2⟩2 the terms $\pm mh(n)$ cancel. What is left is $m[h(n')-h(\ell)]+(n-\ell)h(m)+2Ke$.

**⟨1⟩6.** Let $\omega,\tau$ be states of a finite-dimensional C\*-algebra with a faithful trace, with densities $\sigma,t$, and suppose $\omega(X)^2\le\Gamma\,\tau(X^2)$ for all $X\ge0$. Then $\|\sigma^{1/2}t^{1/2}\|_1\ge\Gamma^{-1/2}$.

**Proof.** For the projection $X$ onto the kernel of $t$ this gives $\omega(X)=0$, so the support of $\sigma$ is below that of $t$. On the support of $t$ put $Y=t^{-1/2}(t^{1/2}\sigma t^{1/2})^{1/2}t^{-1/2}\ge0$. Then $YtY=\sigma$ and $\operatorname{Tr}(tY)=\|\sigma^{1/2}t^{1/2}\|_1=:F$. Let $Y=\sum_jy_je_j$ be the spectral decomposition and $R_j=\operatorname{Tr}(te_j)$. Then $\sum_jy_jR_j=F$, $\sum_jy_j^2R_j=\operatorname{Tr}(YtY)=1$ and $\sum_jy_j^3R_j=\operatorname{Tr}(YtY\,Y)=\omega(Y)$. The hypothesis for $X=Y$ gives $\omega(Y)^2\le\Gamma\,\tau(Y^2)=\Gamma$. By Cauchy–Schwarz $1=\big(\sum_jy_j^2R_j\big)^2\le F\,\omega(Y)\le F\,\Gamma^{1/2}$.

**⟨1⟩7.** (ii) holds.

**Proof.** Let $I$ have $n/2$ cells. By ⟨1⟩5–6 the fidelity of $\omega_\xi|_I$ with $\tau|_I$ is at least $\Gamma(e)^{-1/2}$. The same holds for $\rho$, which satisfies the hypothesis with $e=0$, and $\Gamma(0)\le\Gamma(e)$. The angle $\arccos F_I$ satisfies the triangle inequality. Indeed let $t$ be the density of $\tau$. By polar decomposition there are unit vectors $\sigma_\xi^{1/2}v$ and $\sigma_\rho^{1/2}v'$, with $v,v'$ unitary in each block, whose inner products with $t^{1/2}$ are the two fidelities. Angles of unit vectors obey the inequality, and $|\operatorname{Tr}(v^*\sigma_\xi^{1/2}\sigma_\rho^{1/2}v')|\le F_I(\xi,\rho)$. Both angles are at most $\vartheta=\arccos\Gamma(e)^{-1/2}<\frac\pi4$. So $F_I(\xi,\rho)\ge\cos2\vartheta=2/\Gamma(e)-1$. A smaller arc has a larger overlap.

**⟨1⟩8. QED.**

**Proof.** Steps ⟨1⟩3 and ⟨1⟩7.

**What enters.** $\tau$ is the thermal state of the unit puncture on the **larger** ring at time $K\ell$. The vacuum of the larger ring is not used, and no gap or bound at the size $n$ is assumed, since $h(n)$ cancels. The value $5$ in (13) is not optimised. For what follows any constant that depends on $K$ and $E$ alone, multiplying $\eta$, would do.

## 4. Theorem C: under heat the algebra is commutative

**Output PR168.9.** *Assume (H). Let $\omega$ be a closed spectral limit and $a\in\mathbb Z$ a scale in the sense of [VR4](../vacuum-return/limits.md#1-the-set-of-limits), with operators $D_p^{(a)}\ge0$, and put $N_p=\dim\ker D_p^{(a)}$. If the unit ground is simple, $N_1=1$, then $\bigoplus_pN_pp$ carries a connected étale algebra $A$ of $Z(\mathcal C)$, the zero algebra of PR168.4. So $\theta_p=1$ whenever $N_p>0$, and $\sum_pd_pN_p\le\mathcal D$.*

The conclusion concerns this limit and this scale only. It does not say $A=1$. No joint gap, preparation, stress, conformality or access from short arcs is assumed or derived.

**⟨1⟩1.** (Z) holds for $T_{\ell_i}$, with $\ell_i\to\infty$ in $\mathcal O$ realising $D^{(a)}$, with these $N_p$ and some exponents. The levels $-\ell_i\log(\mu/\lambda_{\ell_i})$ of the eigenvectors in $\operatorname{ran}\Pi_{p,i}$ are at most $e_i$, with $e_i\to0$.

**Proof.** By VR4 ⟨1⟩2 ⟨2⟩2 there is a sequence along which the ordered levels of every $T_{p,\ell_i}$ converge to those of $D_p^{(a)}$. The first $N_p$ tend to $0$, and for large $i$ all others exceed some $\Delta>0$. Let $\Pi_{p,i}$ project onto the first $N_p$ and let $k_i=b_i\ell_i$ with integers $b_i\to\infty$ and $b_ie_i\to0$.

**⟨1⟩2.** *Order of the choices.* There are a power of two $K$, then $\eta_0\in(0,\frac12]$, then $i_0$, such that (9) holds for $i\ge i_0$ with $n_i=\ell_i$, $\delta=\frac14\eta_0$ and $c_0=\frac14$.

**Proof.** $W_1^{(a)}(b)=\operatorname{Tr}e^{-bD_1^{(a)}}\to N_1=1$ as $b\to\infty$. Choose $K$ with $W_1^{(a)}(K)<\frac54$. Then choose $\eta_0$ with $e^{5KM_0\eta_0}\le\frac{11}{10}$. By VR4 $q_{\ell_i}(K\ell_i)\to W_1^{(a)}(K)$. So for large $i$, $\Gamma(e_i)\le\frac54\cdot\frac{11}{10}\cdot e^{2Ke_i}\le\frac85$ for every even $n$ with $\ell_i<n\le(1+\eta_0)\ell_i$. For large $i$ choose such an $n$ with $n\ge(1+\frac12\eta_0)\ell_i$. Unit vectors in $\operatorname{ran}\Pi_{q,i}$ satisfy the hypothesis of PR168.8(ii) with $e=e_i$. By (14) $F_I\ge\frac54-1=\frac14$ on arcs of at most $\frac n2$ cells, and $\frac n2\ge(\frac12+\frac14\eta_0)\ell_i$.

**⟨1⟩3. QED.**

**Proof.** PR168.7.

## 5. A uniform form, and the test with a larger threshold

Let $a^{\rm et}_{\mathcal C}$ be the least dimension of a connected étale algebra of $Z(\mathcal C)$ that is not equivalent to $1$. The canonical algebra, induced from the unit of $\mathcal C$, is one of dimension $\mathcal D$ (Davydov, Müger, Nikshych and Ostrik, Proposition 4.8 and Remark 4.9(ii), p. 17). Each contains $1$ once and another simple object. So $2\le a^{\rm et}_{\mathcal C}\le\mathcal D$, and the minimum is attained since finitely many vectors have a bounded dimension. **Equality $a^{\rm et}_{\mathcal C}=2$ is possible**, and then the threshold below is that of PR151. PR167.5 has a minimum over connected special dagger Frobenius algebras with $N_p\le d_p$, commutative or not. It is denoted there by a similar letter and is not used here.

**Output PR168.10.** *(i) For every $\mathcal C$, $E$ and power of two $K$ there are $\eta_1\in(0,\frac1{16})$ and $\ell_*$ such that the following holds for **every** rule and orbit with (H) and heat bound $E$, and every $\ell\in\mathcal O$ with $\ell\ge\max(2\nu,\ell_*)$. If $q_\ell(K\ell)\le\frac54$ and $Q_\ell(K\ell)-Q_\ell(2K\ell)\le\eta_1$, then $|Q_\ell(K\ell)-d_A|\le2\eta_1$ for some connected étale algebra $A$ of $Z(\mathcal C)$. If moreover $Q_\ell(K\ell)<a^{\rm et}_{\mathcal C}-2\eta_1$, then $\lambda_\ell$ is a simple eigenvalue of $T_\ell$, in the unit puncture, and every other eigenvalue $\mu$ has $\ell\log(\lambda_\ell/\mu)\ge K^{-1}\log\frac1{2\eta_1}$. The constants are not computed.*

*(ii) Under (H) the equivalent conditions of [VR5](../vacuum-return/limits.md#2-the-joint-test), a uniform joint gap at late sizes of $\mathcal O$ and a simple joint ground in every closed limit, hold if and only if for some $K=2^j$, $j\ge1$,*
$$
 \limsup_{l\in\mathcal O}q_l(Kl)<2\qquad\text{and}\qquad\limsup_{l\in\mathcal O}Q_l(Kl)<a^{\rm et}_{\mathcal C} .                         \tag{15}
$$
*(iii) Under (H) and the first condition of (15), the pair test of [PR168.3](algebra.md#3-theorem-a-separation-at-one-size)(ii)(b) along $\mathcal O$ need only be made for the charges $p\ne1$ that occur in a connected étale algebra of $Z(\mathcal C)$. They have $\theta_p=1$.*

**⟨1⟩1.** The first claim of (i) holds.

**Proof.** If it fails for $(\mathcal C,E,K)$, there are for every $i\ge17$ a rule and an orbit with (H) and bound $E$ and a size $\ell_i\ge\max(2\nu_i,i)$ that violate it with $\eta_1=1/i$. Now $Q_{\ell_i}(K\ell_i)\le Q_{\ell_i}(\ell_i/2)\le\mathcal D(1+E)$. By PR168.5 ⟨1⟩2 all $(\mu/\lambda)^{K\ell_i}$ are within $2/i$ of $0$ or $1$. The spectral projections for values above $\frac12$ have bounded rank, so on a subsequence (Z) holds with $k_i=K\ell_i$ and constant $N$. $|q_{\ell_i}(K\ell_i)-N_1|\le2/i$ and $N_1\ge1$ give $N_1=1$. The levels in the range of the projections are at most $e_i=-K^{-1}\log(1-2/i)\to0$. PR168.9 ⟨1⟩2 applies with this $K$, since $q_{\ell_i}(K\ell_i)\le\frac54$ and since $\eta_0$ depends on $K$ and $E$ only. By PR168.7 $N$ is the vector of a connected étale algebra $A$, and $|Q_{\ell_i}(K\ell_i)-d_A|\le2/i$, a contradiction.

**⟨1⟩2.** The second claim of (i) holds.

**Proof.** $d_A\le Q_\ell(K\ell)+2\eta_1<a^{\rm et}_{\mathcal C}$, so $d_A=1$ and $Q_\ell(K\ell)\le1+2\eta_1$. One unit top contributes $1$. Every other eigenvalue has weight at least one, so $(\mu/\lambda_\ell)^{K\ell}\le2\eta_1<1$.

**⟨1⟩3.** (ii) holds.

**Proof.** VR5(a) is $\limsup Q_l(Kl)<2$ for some such $K$. As $q_l\le Q_l$ and $2\le a^{\rm et}_{\mathcal C}$ it gives (15). Conversely let (15) hold. For every closed limit and every $a$, $N_1\le W_1^{(a)}(K)\le\limsup q_l(Kl)<2$, so $N_1=1$. By PR168.9 $N$ is the vector of a connected étale algebra, with $d_A=\sum_pd_pN_p\le\sum_pd_pW_p^{(a)}(K)\le\limsup Q_l(Kl)<a^{\rm et}_{\mathcal C}$. So $N=e_1$, which is VR5(d).

**⟨1⟩4.** (iii) holds.

**Proof.** Let $q_l(Kl)\le2-\delta$ at late $l$. As in VR5 ⟨1⟩1 the unit gap is uniform. If the joint gap fails, VR5 gives a closed limit and $a$ with $N\ne e_1$, and $N_1=1$. By PR168.9 some $p\ne1$ with $N_p>0$ occurs in a connected étale algebra. Along the realising sizes $l\log(\lambda_l/\|T_{p,l}\|)\to0$, so $\Pi_{p,l}(K'l)\to1$ for every $K'$ by PR168.3 ⟨1⟩3. So the test for this $p$ fails.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩1–4.

**On the threshold.** (15) is an equivalence, so for data (H) it loses nothing. Its use is that, under (H), a joint limsup in $[2,a^{\rm et}_{\mathcal C})$ suffices if the unit limsup at the same $K$ is strictly below $2$. We do not show that $a^{\rm et}_{\mathcal C}$ is attained by data (H), or that it could not be raised under further hypotheses. The first condition cannot be dropped from this proof, because $N_1\ge2$ is not treated.
