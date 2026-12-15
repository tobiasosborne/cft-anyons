# Cluster rings around a central puncture

*15 December 2026. L5. Opus 5.5 developed the argument by GPT-6.3 Astra, who reviewed the proof. Opus independently checked the stronger uniform estimate. [Reviews](reviews/cluster-punctures.md).*

**Question.** Take the locked cyclic cluster ring of [W51](cluster-gap.md) and [W52](cluster-spectrum.md), with $B$, $q$ and $\beta$ fixed, and put a simple central puncture $z$ in the hole. What survives of the word gap, the bands and the local observables?

**Answer in brief.** Write $a=F(z)$ and $h=\dim\operatorname{Hom}_{\mathcal C}(a,1)$.

- *Sectors with $h=0$.* The cyclic word penalty is uniformly gapped on the whole word space, so the sector has no finite-energy states.
- *Sectors with $h>0$.* Here $\theta_z=1$. The kernel is $q$ copies of $\operatorname{Hom}(a,1)$, rotated cyclically by the bend. The unscaled gap of W30 transfers with the same constant. Polar maps identify the physical bands exactly with $h$ copies of the neutral bands, intertwining the hopping and the rotations.
- *Local observables.* On the entire stable span, a bounded arc operator with a fixed fraction $\delta$ of the ring outside it has the same compressions as in the neutral sector tensored with $1_h$, up to an error exponentially small in $n$. So strong$^*$ label limits of arc families agree with the neutral ones, tensored with $1$.

At this level of the construction the puncture is locally invisible. It contributes copies of the neutral theory or nothing.

Fibonacci with the cup keeps $(1,1)$ and $(\tau,\tau)$. Half-$E_8$ with the quartet line keeps $(0,1)$, $(10,1)$, $(6,t)$ and $(12,t)$.

Two steps of the sketch needed repair. The closing joint uses $\theta_z=1$. The map $t$ need not be a central morphism. The polar correction also matters because the Gram matrix can depend on the puncture.

## 1. Setting

$\mathcal C$ is a unitary fusion category with the standard duals (S) of [A1](annulus-lattice.md). $B$ is simple and noninvertible, $Y=1\oplus B$, $q$ is even and $\beta\colon1\to B^q$ is an isometry with $\rho<1$ in W51 (1). $N,b,L,p_0$, the patterns $v^\ell_s$, $\Pi_\ell$ and $Q_L=1-\Pi_L$ are as in W51 §1.

Let $z=(a,e)$ be simple in $Z(\mathcal C)$ with $\theta_z=\omega_z1_a$. Put
$$M_{p,z}=\operatorname{Hom}(a,B^p),\qquad \langle f,g\rangle=\operatorname{Tr}_a(f^*g),\qquad E_z=\operatorname{Hom}(a,1),\qquad h=\dim E_z .$$
$C=C_{z,p}=L_B^{-1}$ is the right bend. It is unitary with $C^p=\omega_z$ ([W11](hopping.md) item 1). Write
$$T_{p,z}=\sum_{r=0}^{p-1}C^r(Q_L\otimes1)C^{-r}.$$
This is well defined because $C^p$ is a scalar. For $p=q\nu$ and $t\in E_z$ put
$$w_{p,j}(t)=C^j(\beta^{\otimes\nu}t),\qquad \kappa_z\colon\mathbb C^q\otimes E_z\to M_{p,z},\ e_j\otimes t\mapsto w_{p,j}(t).$$
$S$ denotes the cyclic shift $e_j\mapsto e_{j+1}$ on $\mathbb C^q$. The neutral case is $a=1$ and $E_1=\mathbb C$, where $\kappa_1$ is the W51 basis.

## 2. Results

**L5.1 (word kernel and gap).** For $p\ge p_0$, $T_{p,z}\ge\frac34(1-P_{p,z})$, where $P_{p,z}$ is the kernel projection. The same holds for the W51 pair sum $H$. The kernel is zero unless $q\mid p$ and $h>0$. If $p=q\nu$ and $h>0$, the following hold.

1. $\omega_z=1$.
2. $\kappa_z$ is injective with range $\ker T_{p,z}$, of dimension $qh$.
3. $C\kappa_z=\kappa_z(S\otimes1)$. So $C^q=1$ on the kernel, and each $q$th root of unity is an eigenvalue there with multiplicity $h$.
4. Each $\kappa_z(e_j\otimes\cdot)$ is isometric.
5. $\|\kappa_z(e_j\otimes\cdot)^*\kappa_z(e_{j'}\otimes\cdot)\|\le\rho^{\lfloor(\nu-3)/2\rfloor}$ for $j\ne j'$.
6. For $0\le j<q$, $w_{p,j}(t)=(1_{B^j}\otimes\beta^{\otimes(\nu-1)}\otimes1_{B^{q-j}})\,C_{z,q}^j(\beta t)$.

**L5.2 (short windows).** Let $Q'\in\operatorname{End}(B^r)$ be a projection with $r\le L$, such that the common kernel of its translates inside $B^L$ is $\operatorname{ran}\Pi_L$. Then on $M_{p,z}$
$$\sum_{s=0}^{p-1}C^s(Q'\otimes1)C^{-s}\ \ge\ \frac{c_L}{L-r+1}\,T_{p,z},$$
with the same kernel, where $c_L>0$ is the least positive eigenvalue of the translate sum in $B^L$. The hypothesis holds for $r=2q-1$ under the cut-norm condition of [W51′](cluster-range.md) §3, which includes the half-$E_8$ quartet at seven sites. It also holds for the cup at $q=2$ with $r=3$ if $d_B>\sqrt2$ and $r=4$ if $d_B=\sqrt2$, by [W28′](dimer-range.md) Step 5. Its $S_l$ is the join of the two W51 patterns.

**L5.3 (physical gap).** Take the ring Hamiltonian $H_n=H^{\rm hop}_n+\sum_yF_y$ of W52 §1 in sector $z$, with the window $Q_L$ or a $Q'$ as in L5.2 and coupling $\mu>0$. Let $P_z=\bigoplus_{p\ge p_0}1\otimes P_{p,z}$. There are $g>0$ and $n_0$, independent of $n$ and of $z$, such that for $4\mid n\ge n_0$
$$H_n-E_n\ \ge\ g\min(1,\mu)\,(1-P_z),\qquad E_n=-2\csc(\pi/n).$$
If $h=0$ then $P_z=0$ and $K_n=\frac n{4\pi}(H_n-E_n)\ge\frac n{4\pi}g\min(1,\mu)$ on the whole of $K_{z,n}$.

**L5.4 (bands).** Let $h>0$, take $n\in2q\mathbb N$ large and put $V_z=\kappa_z(\kappa_z^*\kappa_z)^{-1/2}$ for each $p\ge p_0$ divisible by $q$. Then
$$\mathcal U_z=\bigoplus_{p}1_{\Lambda^p\mathbb C^n}\otimes V_z(V_1^*\otimes1)\colon\ \mathcal B^{(1)}_n\otimes E_z\to\mathcal B^{(z)}_n$$
is unitary. It intertwines the rotation $U$, the hopping and the number operators, and every penalty vanishes on both sides. So for every cutoff $c$ below $\frac n{4\pi}g\min(1,\mu)$ the spectral subspace of $K_n$ in sector $z$ below $c$ is $\mathcal U_z$ of the neutral one tensored with $E_z$. The spectra agree with multiplicity multiplied by $h$. In particular all W52 §2 statements hold in sector $z$ with the labels $T^{(z)}_n(\lambda\otimes t)=\mathcal U_z(T_n\lambda\otimes t)$. Moreover $\|V_z-\kappa_z\|\le\tfrac54\eta_\nu$ with $\eta_\nu=(q-1)\rho^{\lfloor(\nu-3)/2\rfloor}\le\frac12$.

**L5.5 (local comparison).** Assume $h>0$ and take $n$ as in L5.4. Fix $\delta\in(0,1]$. Let $I$ be an arc of $m\le(1-\delta)n$ sites, $x\in\operatorname{End}(Y^{\otimes m})$, and let $A_z,A_1$ be the [A2](annulus-lattice.md) item 1 arc operators of $x$ in the two sectors. Uniformly over these arcs and morphisms there are constants $C,c>0$ independent of $n$ such that
$$
\left\|(T^{(z)}_n)^*A_zT^{(z)}_n-(T_n^* A_1T_n)\otimes1_{E_z}\right\|\le C e^{-cn}\|x\|.
$$
The label maps vanish off the stable subset. This compares the compression of an entire product whenever the product is supported on one such arc.

**L5.6 (strong$^*$ transfer).** Assume $h>0$ and the sizes of L5.4. Let $x_n$ be uniformly bounded on arcs $I_n$ with at least $\delta n$ sites outside. For a bounded $A$ on the label space $\mathcal H$ of W52, the following are equivalent.

- $A_{1,n}T_n\xi\to T_nA\xi$ and $A^*_{1,n}T_n\xi\to T_nA^*\xi$ for all $\xi\in\mathcal H$.
- $A_{z,n}T^{(z)}_n\zeta\to T^{(z)}_n(A\otimes1)\zeta$ and the same with adjoints, for all $\zeta\in\mathcal H\otimes E_z$.

Hence take interval algebras defined as in W52 §5, by strong label limits with adjoints of uniformly bounded families supported in compact subsets. In sector $z$ they are $\mathcal A(I)\otimes1$, and time and rotations are those of W52 tensored with $1$.

**Examples.**

- *Fibonacci, cup, $q=2$.* $F(1,1)=1$ and $F(\tau,\tau)=1+\tau$ give $h=1$. $F(\tau,1)=F(1,\tau)=\tau$ gives $h=0$, so those sectors are gapped out by L5.3.
- *Half-$E_8$, $B=x$, $q=4$, W51 line.* The [H3](half-e8-lifts.md) table gives $h=1$ exactly for $(0,1),(10,1),(6,t),(12,t)$ and $h=0$ otherwise. In particular the puncture $(12,1)$ of A1 §4 is gapped out.

## 3. Proofs

**Step 1 (the vectors lie in the kernel).** [W11](hopping.md) Step 1 with $X'=1$ and $S=\beta$ gives $L_{B^q}\big((\beta\otimes1)f\big)=(1\otimes\beta)f$. The bend $L_1=1$ has no half-braiding. So $C^{-q}(\beta^{\otimes\nu}t)=\beta^{\otimes\nu}t$. This gives $C^q w_{p,j}(t)=w_{p,j}(t)$ and item 3. The first window accepts $w_{p,j}(t)$ by restricting its pattern, as in W51 §4. $T_{p,z}$ commutes with $C$ because $C^p$ is a scalar, and the span is $C$-invariant, so every window accepts it. Item 6 is naturality, W11 Step 1, for $T=\beta^{\otimes(\nu-1)}\otimes1$ on the last $p-j$ legs when the last $j$ legs are moved to the front.

If $h>0$, A1 item 4 with $X=1$ gives $f=f\theta_z^{-1}$ for $0\ne f\in E_z$, so $\omega_z=1$. This is item 1.

Item 4 holds because $C$ is unitary and $\beta^*\beta=1$, which give $\langle w_j(t'),w_j(t)\rangle=\operatorname{Tr}_a(t'^*t)$.

**Step 2 (completeness).** W51 §§2–4 use only postcomposition by morphisms of $\mathcal C$, joins and meets under $\otimes$, the interchange law, and A1 items 1–3 to move the cut by whole blocks. All of these hold on $\operatorname{Hom}(a,\cdot)$ for any simple $z$, since postcomposition is a $*$-representation. So (2), (3), the commutation of the $G_i$, $\operatorname{ran}\Pi^{(i)}=S\operatorname{ran}G_i$, the three-block projection comparison and $H^2\ge\frac34H$ carry over verbatim. So does $T_p\ge H$.

The interior constraints leave
$$(1_{B^{s_1}}\otimes J_1\otimes\cdots\otimes J_{m-1}\otimes1_{B^{t_m}})f,\qquad f\in\operatorname{Hom}(a,B^{s_1}B^{t_m}),$$
because the range of $1\otimes JJ^*\otimes1$ on $\operatorname{Hom}(a,XWZ)$ is $(1\otimes J\otimes1)\operatorname{Hom}(a,XZ)$. For the wrap, pass through the orthogonalised block isometries of W51 by bend naturality. In the free coordinates $C^{\ell_m}$ therefore acts by the right bend of the last $s_m+t_m$ free legs, namely $L^{-1}_{B^{s_m}}L^{-1}_{B^{t_m}}$ by A1 item 3. Here $\mathbf J=J_1\otimes\cdots\otimes J_{m-1}$, and the block change of basis is the operator called $S$ in W51, distinct from our cyclic shift.

- First apply naturality with $S=1$ and $T=1\otimes\mathbf J$. This turns the vector into $(1_{B^{t_m}B^{s_1}}\otimes\mathbf J)f'$ with $f'=L^{-1}_{B^{t_m}}f$.
- Then the wrap constraint, on the legs after the leading $s_m$, commutes past $L^{-1}_{B^{s_m}}$ by naturality. It is therefore equivalent to $Pf'=f'$, with $P=\beta\beta^*$ if $t_m>0$ and $P=1$ if $t_m=0$.

For $t_m>0$ this gives $f'=\beta t$ with $t=\beta^*f'\in E_z$. For $t_m=0$ also $s_1=0$, and $f\in E_z$ directly.

Before applying the wrap projection we require $s_1=[-t_m]_q$. The orthogonal model projections impose this on their common phase coordinates. Each consistent phase thus contributes exactly $E_z$, and consistency is $q\mid p$, as in W51. Next, $L_{B^{q-s}}L_{B^s}=L_{B^q}=\omega_z^{-1}$ on $\operatorname{Hom}(a,B^q)$, so $f=L_{B^{q-s}}(\beta t)=C^s_{z,q}(\beta t)$ when $\omega_z=1$. Under the W51 change of basis the vector of phase $s$ is $w_{p,s}(t)$ by item 6. If $h=0$ every term vanishes.

Note that the step does *not* use $L_X(\beta t)=(L_X\beta)t$. That identity would need $t$ to be a morphism $z\to1$ in the centre, and $t$ is only a morphism of $\mathcal C$.

**Step 3 (overlaps, item 5, and the polar map).** By item 6, $w_{p,j'}(t)=v^p_{j'}g$ with $\|g\|=\|t\|$. The projection $D$ of W51 §2, which tests phase $j$, fixes $w_{p,j}$. The tensor bound gives $\|Dv^p_{j'}\|\le\rho^{\lfloor(\nu-3)/2\rfloor}$ on $\operatorname{Hom}(a,\cdot)$, as an operator bound in $t$.

The Gram operator $\kappa_z^*\kappa_z=\sum_kS^k\otimes g_k$ is block circulant with $g_0=1$, and $\|\kappa_z^*\kappa_z-1\|\le\eta_\nu$ by the row-sum bound. Functional calculus gives $\|(\kappa^*\kappa)^{-1/2}-1\|\le(1-\eta)^{-1/2}-1\le\eta$, and with $\|\kappa\|\le(1+\eta)^{1/2}$ this gives $\|V_z-\kappa_z\|\le\frac54\eta$. $V_z$ intertwines $S\otimes1$ with $C$ because the Gram operator commutes with the shift.

The blocks $g_k\in\operatorname{End}(E_z)$ need not be neutral. In the Rep$(S_3)$ model of the diagnostics, $\langle w_0,w_1\rangle$ at $p=6$ is $1/4$ neutral, $0$ at the transposition class and $-1/8$ at the $3$-cycle class.

**Step 4 (L5.2).** In $\operatorname{End}(B^L)$ the translate sum has kernel $\operatorname{ran}\Pi_L$, so it is at least $c_LQ_L$. Postcomposition preserves order. A1 item 2 gives $C^s(1_{B^i}\otimes Q'\otimes1)C^{-s}=C^{s+i}(Q'\otimes1)C^{-s-i}$, with indices mod $p$ since $C^p$ is a scalar. Summing over $s$ counts each cyclic translate $L-r+1$ times. The cluster vectors factor through the patterns and are killed by every translate, so the kernels agree.

The W28′ item 7 route does not transfer. It identifies the cyclic kernel with the open kernel $\operatorname{Hom}(1,S_p)$, and for $a\ne1$ the space $\operatorname{Hom}(a,S_p)$ is in general larger. Only W28′ Step 5 is used.

**Step 5 (L5.3).** W30 uses $C^p=1$ only in Step 0 ($Cq_{s,r}C^{-1}=q_{s,r+1}$ mod $p$) and Step 3 ($q_{s,r+u}C^u=C^uq_{s,r}$). It uses $U^n=1$ only for the rotation invariance of $F_s$. All three hold for the scalars $\omega_z$ and $C^p,U^n$. Lemma 2 and its seam remark use W11 item 1, which is valid for simple $z$. Lemma 1 holds for every twist $\gamma$. Steps 4–6 act on positions only and on norms of $q_{s,r}$. So (G) with $a=\frac34$, or the L5.2 constant, gives W30 items 1–3 in sector $z$ with the same $C_*$. W52 §1 then gives the display. For $p<p_0$ W30 gives $H-E\ge1$. W30 item 4 follows as well. Its last step splits the two forms using $P_z$, which reduces $H$ and kills the word cost, with $H$ here including the penalties at unit coupling.

**Step 6 (L5.4).** $V_1$ maps $\mathbb C^q$ unitarily onto the neutral kernel and $V_z$ maps $\mathbb C^q\otimes E_z$ unitarily onto the $z$-kernel, both commuting with $S$. So $V_z(V_1^*\otimes1)$ is a unitary intertwining $C_1\otimes1$ with $C_z$. It preserves each $C$-eigenvalue $\lambda$ and hence the twist $\gamma=(-1)^{p-1}\lambda$. On a block $(p,\lambda)$, the hopping is $d\Gamma_p(h_\gamma)\otimes1$ and the rotation is $\Lambda^p s_\gamma\otimes1$ (W11 items 2–3), in both sectors. The spectral statement follows with L5.3. W52's neutral $\chi_{p,r}$ is $V_1$ of the Fourier vector $f_r=q^{-1/2}\sum_j\zeta^{rj}e_j$.

**Lemma A (count law).** Let $X=\varphi_1\wedge\dots\wedge\varphi_p$ with $\varphi_i$ orthonormal in $\mathbb C^n$, let $R$ be a set of sites and let $N_R$ be the number of particles in $R$ under the weights $|\langle e_J,X\rangle|^2$. Then $N_R$ has the law of a sum of independent Bernoulli$(\lambda_i)$, where $\lambda_i$ are the eigenvalues of $G=(\langle\varphi_i,1_R\varphi_j\rangle)$.

*Proof.* $\Lambda^p(1+(s-1)1_R)e_J=s^{|J\cap R|}e_J$ and $\langle X,\Lambda^pTX\rangle=\det(\langle\varphi_i,T\varphi_j\rangle)$. Hence $\mathbb E s^{N_R}=\det(1+(s-1)G)=\prod_i(1+(s-1)\lambda_i)$, and a probability generating function determines the law. $\square$

For a wedge of plane waves, $\operatorname{tr}G=p|R|/n$. Hoeffding's inequality gives $\Pr(N_R\le\operatorname{tr}G-s)\le e^{-2s^2/p}$.

**Lemma B (diagonal identity).** Let the arc end at the last site and let $R$ precede the arc in this cut, let $E_k$ project onto configurations with at least $k\ge q-1$ particles in $R$, and let $j<q$. Then for all position vectors $X,X'$
$$\big\langle X'\otimes w_{p',j}(t'),A_zE_k\,X\otimes w_{p,j}(t)\big\rangle=\big\langle X'\otimes w^{(1)}_{p',j},A_1E_k\,X\otimes w^{(1)}_{p,j}\big\rangle\,\langle t',t\rangle .$$

*Proof.* Here $r_J$ is one plus the number of particles before the arc. With the arc ending at the last site, $1\otimes x$ acts on $\iota_Jm$ by interchange as $\sum_{J'}\iota_{J'}(1_{B^{r_J-1}}\otimes\alpha_{J'J})m$, with $\alpha_{J'J}=\iota^*_{J'_I}x\iota_{J_I}$. This is the same formula in every sector, and $r_J-1\ge k\ge j$ on $E_k$. Naturality gives
$$C^{-j}(1_{B^{r-1}}\otimes\alpha)C^j=1_{B^{r-1-j}}\otimes\alpha\otimes1_{B^j}.$$
So each word element is
$$\operatorname{Tr}_a\big(t'^*\,c\,t\big)=c\,\langle t',t\rangle,\qquad c=\beta^{\otimes\nu'*}(1\otimes\alpha\otimes1)\beta^{\otimes\nu}\in\operatorname{End}(1),$$
and $c$ is also the neutral element. The half-braiding of $z$ never enters. $\square$

**Step 7 (L5.5).** Rotate until the arc ends at the last site. This preserves the stable spans and intertwines the two rotations by L5.4. Set $R$ equal to the first $n-m\ge\delta n$ sites and $k=\lfloor\delta n/40\rfloor$. Work between any two fixed bands, then sum the resulting bounds over the fixed number of bands.

*Few exterior particles.* At each twist every stable label shares all occupied waves outside the flip windows, at least $n/5$ fixed plane waves at large $n$. On their exterior wedge times any remaining vector, [W27 item 4](dimer-local.md) gives
$$
\langle e^{-N_R}\rangle\le\exp(-(1-e^{-1})\delta n/5)
$$
for unit vectors. This uses only the modulus $1/\sqrt n$ of each fixed wave and extends to arbitrary word factors by tensoring with the identity. Orthogonal particle counts give the same estimate on their direct sum. Consequently $\|(1-E_k)\xi\|^2\le e^k\langle\xi,e^{-N_R}\xi\rangle\le e^{-\delta n/10}\|\xi\|^2$ throughout the stable band. The operator preserves $N_R$, so it suffices to cut on the input side.

*Polar correction.* The replacements $V_z\to\kappa_z$ and $V_1\to\kappa_1$ are diagonal in $p$. Their costs are bounded by the supremum of the Step 3 bound over $p\ge n/5$, hence exponentially small. After replacement each band map is a sum of $q$ phase columns with Fourier coefficients of modulus $q^{-1/2}$. The same coefficients occur in both sectors because in the neutral Gram matrix each Fourier vector is an eigenvector and the polar map gives precisely the W52 normalisation.

*Equal phases.* Write $W_{z,j}=\bigoplus_p1\otimes w_{p,j}$ on positions tensored with $E_z$. Lemma B, including its assertion for different counts $p,p'$, gives the operator identity
$$W_{z,j}^* A_z E_k W_{z,j}=(W_{1,j}^* A_1 E_k W_{1,j})\otimes1_{E_z}.$$

*Different phases.* Let $u=\lfloor k/(2q)\rfloor-2$. In each count use the phase-$j$ test $D_j$ of W51 §2 on the first $(2u+3)q\le k$ ranks. On $E_k$ these ranks are all exterior. Consequently their direct-sum test commutes with $A_zE_k$, even when the arc changes the count, by the interchange formula of Lemma B. Define the test arbitrarily on counts below $k$, where $E_k=0$. Each $D_j$ fixes the corresponding column and has norm at most $\rho^u$ on every other column by W51 and item 6. This is a norm bound on the direct sum because the columns preserve count and act identically at each position. Inserting the test to the left of the phase-$j$ column and commuting it through $A_zE_k$ therefore bounds each cross term by $\rho^u\|x\|$ in both sectors. Adding the finitely many bounds proves L5.5. $\square$

**Step 8 (L5.6).** Let $\lambda$ be a label and choose a finite label vector $\eta$ with $\|A\lambda-\eta\|<\epsilon$. Expand $\|A_zT^{(z)}_n(\lambda\otimes t)-T^{(z)}_n(A\lambda\otimes t)\|^2$. The term $\langle A_z^*A_z\rangle$ is L5.5 for $x^*x$ on the same arc. Replace $A\lambda$ by $\eta$ in the cross term at cost $O(\epsilon)$, then apply L5.5. The square equals $\|t\|^2\|A_1T_n\lambda-T_nA\lambda\|^2+O(\epsilon)+o(1)$. Linearity, the bounds $\|T_n\|,\|\mathcal U_z\|\le1$ and density finish the proof. The converse fixes a unit $t$. More generally any strong label limit in the charged space must have the form $A\otimes1$. Indeed the comparison forces off-diagonal matrix elements between orthogonal multiplicity vectors to vanish and all diagonal entries in an orthonormal multiplicity basis to agree. If the operators are initially specified only in one sector's arc algebra, one can take preimages of equal norm by setting the component on the kernel of the finite-dimensional representation to zero. This justifies the equality of interval algebras. $\square$

## 4. Scope

- *Assumptions.* Simple $z$, one species $B$, even $q$, W51 inputs and the long window, or L5.2 for short windows. $4\mid n$ for L5.3 and $2q\mid n$ for L5.4–5.6.
- *Uniformity.* The comparison holds in operator norm on the whole stable span. No bound is claimed on the full band or on products whose supporting arcs together cover the circle.
- *Not canonical.* $\mathcal U_z$ depends only on $\beta$, but $\kappa_z\ne\kappa_1\otimes1$ in general. The exact parts are the kernel, the spectral equivalence of L5.4 and Lemma B. The cross-phase local terms are only exponentially small.
- *Not covered.* No claim that lattice punctures exhaust the sectors of the limit. Nothing on modified or non-central seams, several species or non-simple $z$.
- *Remark, not checked against a source.* By the adjunction $\operatorname{Hom}_{\mathcal C}(F z,1)\cong\operatorname{Hom}_{Z(\mathcal C)}(z,I1)$, the surviving punctures would be the summands of the canonical Lagrangian algebra $I1$, each with its multiplicity. For half-$E_8$ the dimension identity below is consistent with this.

## Diagnostics

[tests/test_cluster_punctures.py](../tests/test_cluster_punctures.py) has three parts.

- *Rep$(S_3)$ model.* $B$ is the two-dimensional irrep with the cup ($q=2$, $\rho=1/2$) and the W28′ three-letter penalty. The puncture bend is modelled by the Drinfeld half-braiding. The model is unitary, natural and has $C^p=\theta_z$, but it is not compared with A1's formula. For all eight simple $z$ and $p=4,5,6$ the cyclic kernel has dimension $2h$ for even $p$ and $0$ for odd $p$. $C^p=\theta_z$, which is $1$ wherever $h>0$. $(e,\mathrm{sign})$ and $(e,2)$ have $\theta=1$ but $h=0$ and no kernel, so $\theta_z=1$ alone does not suffice. The tests also check that $C^2=1$ on the kernel, that the cluster vectors pass every rotated window, and Lemma B exactly for a random equivariant $\alpha\colon B\to B^3$ changing the count. The Gram entry differs from the neutral one, as in Step 3.
- *Lemma A.* Brute-force check at $n=12$, $p=6$, including the Hoeffding tail.
- *Half-$E_8$.* $1+[11]+\varphi[7]+\varphi[13]=\dim\mathcal C$. The four $h=1$ punctures have integral weight $j(j+2)/120-\tfrac25\epsilon_t$. This takes $Z\simeq\mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}$ as braided with the standard $SU(2)_{28}$ weights, which were not checked against a source. It is a consistency check only.

## Open

- Whether modified seams or several species give sectors that are not copies of the neutral one.

## References

- [A1, A2](annulus-lattice.md): A1 items 1–4, A2 item 1. [W11](hopping.md): items 1–3 and Step 1 (naturality).
- [W51](cluster-gap.md) §§1–4, [W51′](cluster-range.md) §3, [W28′](dimer-range.md) Step 5, [W30](hopping-gap.md) Lemmas 1–2 and Steps 0–6, [W52](cluster-spectrum.md) §§1–2 and §5.
- [H3](half-e8-lifts.md), the table of $F$.
- Hoeffding's inequality and the adjunction $F\dashv I$ are standard. No source was consulted.
