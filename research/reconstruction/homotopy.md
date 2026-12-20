# Which refinement defects can be repaired, at what cost, and what is left over?

*20 December 2026. PR114, by Opus 5.5.*

**Short answer.** A genuine defect is the energy commutator of the map. A spectral filter at scale $\Omega$ removes all of it except a low-frequency residual, the matrix elements between levels closer than $\Omega$, with bounds depending on $\Omega$ but not on depth or size. The filter is an exact primitive, not a repair: it yields neither isometries nor local maps. Near the solved Ising density three results hold.

- **Arbitrary isometries, equal speeds.** One corrected density $h^\#$ and isometries within $C(\delta+n^{-2})$ of the supplied ones in either energy weight, with defects $O(n^{-2})$ **in the weight of $h^\#$**. They are nonlocal. In the supplied weight the same maps can have defect at least $cm^{-1/2}$. With unequal speeds a linear rate is false.
- **Local Gaussian maps, any speeds.** The supplied maps are rigid: up to a phase per puncture they lie within $C(\delta+\mathsf w+m^{-1})^{6/11}$ of the local maps of PR109, $\mathsf w$ the collar.
- **One interacting word, first order.** Exactly one shared coefficient must be tuned and the rest of the low-frequency part is $O(n^{-2})$ on fixed input bands. For $q_0=\gamma_0\gamma_1\gamma_2\gamma_3$ the projection is explicit, and part of it is removed by no quadratic density and no change of maps.

At first order the prescribed density change $u_1$ forces a map change of at least $c\sqrt n$ for any bounded residual, so cost is counted per cell. §8 says which requirements hold where.

**Conventions.** Keep [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring): $L=4n$ Majoranas, $n$ even, seams $\varepsilon=-1$ (NS) and $+1$ (R), $D_n(h)=n(S_n(h)-e_n(h))$, the ball $\mathcal B$, mass $\mu$, $x_n=n\mu$, tilt $a$, speeds $v_\pm=w\pm a$, $w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$. A step is $m\to n$ with $2\le n/m\le3$. For $X:K_m\to K_n$ put $\mathsf dX=D_nX-XD_m$ and $|X|_3=\|X(1+|D_m|)^{-3}\|$, with full output; the density defining the weight is named when it matters. Constants depend on $k$ and fixed cutoffs, never on depth or size.

## 1. What PR108 proves about the complex

| Statement | Content | Norm and domain |
|---|---|---|
| [PR108.6](refinement-complex.md#6-the-relative-deformation-complex) | $d_1d_0$, $d_2d_1$ vanish at an exact tower, bounded by the defect at any tower | $\lvert\cdot\rvert_3$; for $d_2d_1$ the weight on both sides, times $\|v\|$ |
| PR108.7 (i) | $\Lambda_V(E)=(n-m)\mu(h)$ for the actual defect | exact, if $\lvert x_j\rvert<\nu_j$ at both ends and $t_s\ne0$ |
| PR108.7 (ii) | $\Lambda_V$ reads the mass derivative up to $M\|v\|\,\lvert E\rvert_3$ | $\lvert\cdot\rvert_3$, matched bottoms, any defect |
| PR108.7 (iii) | $\dim H^2\ge L-1$ | exact tower, matched bottoms, strict inequalities; **arbitrary** cochains |
| [PR109.4](ising-repair.md#4-comparison-with-supplied-isometries) | $V\approx V^\#X$, $[H,X]$ small | map: fixed input band, full output; $[H,X]$: two fixed bands; full output only for the conjugated $X'$; for $X$ a counterexample excludes a uniform full-output bound over the whole class, not on special subtowers |

Not proved there: (i) an inverse or repair estimate at positive defect. PR108.7 (ii) is a positive-defect estimate for the mass functional only, and exact towers are unavailable since [PR97.1](filter-tradeoff.md#1-the-sharp-error-for-a-finite-majorana-stencil) excludes them at $h_0$ at its large sizes by the first nonzero unit gap. (ii) The $L-1$ classes come from cochains with independently prescribed values $\Lambda_l(X_l)$. Defects of one density satisfy $\Lambda_l(E_l)/(N_l-N_{l-1})=\mu(h)$ for all $l$, so those values are not all attained by them. This does not exclude other cohomological features of such defects, and for arbitrary cochains $H^2$ is much larger (PR114.1 item 3). (iii) $d_2$ omits the identity $q(J)=V^*\Pi+\Pi^*V$ of actual defects. Puncture-diagonal cochains with $\Pi=0$ satisfy it automatically, and $H^2$ is computed for those below.

## 2. The spectral filter

**Inputs.** $D,D'$ self-adjoint and puncture-diagonal on finite spaces $K,K'$; $V:K'\to K$ a puncture-preserving isometry; $\mathsf dX=DX-XD'$, $\mathsf d'J=[D',J]$, $E=\mathsf dV$, $\Delta=(1+|D'|)^{-3}$. An even $\eta_1\in C_c^\infty$ with values in $[0,1]$, equal to $1$ on $[-\frac12,\frac12]$ and $0$ off $(-1,1)$. For $\Omega>0$, $\eta(w)=\eta_1(w/\Omega)$, $g(w)=(1-\eta(w))/w=\int\hat g(t)e^{itw}dt$,
$$
 s(X)=\int\hat g(t)\,e^{itD}Xe^{-itD'}dt,\qquad R(X)=\int\hat\eta(t)\,e^{itD}Xe^{-itD'}dt,                         \tag{1}
$$
$s',R'$ the same with $D'$ on both sides. Degree 3 of PR108.6 is restricted to pairs $(a,c)$ with $a^*=-a$ and $q(c)=c$; this space contains the image of $d_2$, so $H^2$ is unchanged. On it put $s_3(a,c)=(0,-s'(a),-s(c))$, and $s_2(X,J,\Pi)=(0,s(X))$.

**Output PR114.1.** With $C_0=\|\hat g\|_1$ and $C_1=\int|t\hat g|dt$, both at $\Omega=1$:

1. $\mathsf ds=s\mathsf d=1-R$ at every tower, and $\|f(D)s(X)f'(D')\|\le C_0\Omega^{-1}\|f(D)Xf'(D')\|$ for all weights $f,f'$. On eigenvectors with levels $\lambda,\lambda'$, $R$ multiplies by $\eta(\lambda-\lambda')$.
2. On the complex with restricted degree 3, $d_1s_2+s_3d_2=1-R_2+(0,T+T^*,0)$ and $d_2s_3=1-R_3$, with $R_2,R_3$ filtering each component and $\|\Delta T(X)\Delta\|\le C_1\Omega^{-2}|E|_3|X|_3$. Also $s_2d_1(u,v)=(0,v-R(v)+s(X(u)))$, where $X(u)=\dot D(u)V-V\dot D'(u)$.
3. At an exact tower, $H^2$ of the puncture-diagonal complex is $\bigoplus_l\mathcal Z_l$ modulo $\{(RX_l(u))_l:u\in\mathcal P_k\}$, with $\mathcal Z_l=\{X:\mathsf d_lX=0,\ V_l^*X=X^*V_l\}$ and $R$ the projection onto equal levels. Its dimension is at least $\sum_l\dim K_{l-1}-\dim\mathcal P_k$.
4. $V-s(E)=R(V)$, so $|V-R(V)|_3\le C_0\Omega^{-1}|E|_3$, and $v=-s(E)$ has $\|\Delta(V^*v+v^*V)\Delta\|\le2C_1\Omega^{-2}|E|_3^2$.

**⟨1⟩1.** Item 1 holds.

**Proof.** At $\Omega=1$, $g$ is smooth, $g\in L^2$ and $g^{(j)}\in L^1$ for $j\ge1$. So $\hat g\in L^2$ decays faster than any power, and $\hat g,t\hat g\in L^1$. Scaling gives $\Omega^{-1},\Omega^{-2}$. In eigenbases $s$ multiplies by $g(\lambda-\lambda')$ and $\mathsf d$ by $\lambda-\lambda'$. The unitaries in (1) commute with the weights.

**⟨1⟩2.** $V^*s(X)=s'(V^*X)+T(X)$ with $T(X)=i\int\hat g(t)\int_0^te^{i(t-\tau)D'}E^*e^{i\tau D}Xe^{-itD'}d\tau\,dt$, which obeys the bound of item 2.

**Proof.** Differentiate $e^{i(t-\tau)D'}V^*e^{i\tau D}$ in $\tau$ and use $V^*D-D'V^*=E^*$. One $\Delta$ passes the first exponential to $E^*$, the other passes $e^{-itD'}$ to $X$.

**⟨1⟩3.** Item 2 holds.

**Proof.** As $g$ is odd and real, $s'(Y)^*=-s'(Y^*)$, so $s'(a)$ is Hermitian for skew $a$; $s$ commutes with $q$ since the energies preserve punctures. So $s_2,s_3$ map into the right spaces. By ⟨1⟩2 the isometry component of $d_1s_2(X,J,\Pi)$ is $s'(V^*X-X^*V)+T+T^*=s'(a)+(1-R')J+T+T^*$, where $a=V^*X-X^*V-\mathsf d'J$ is the first component of $d_2(X,J,\Pi)$. The puncture component is $q(s(X))=s(c)+(1-R)\Pi$ with $c=q(X)-\mathsf d\Pi$, and the generator component is $(1-R)X$. Add $s_3(a,c)$. The same signs give $d_2s_3=1-R_3$, and the last formula is item 1.

**⟨1⟩4.** Item 3 holds.

> **⟨2⟩1.** Every class has a representative $(X',0)$ with $X'\in\bigoplus\mathcal Z_l$.
>
> **Proof.** Take $\Omega$ below all nonzero level differences. At $E=0$ a cocycle is cohomologous to its filtered part $(X',J')$ by item 2. As $[D',J']=0$, $v=\frac12VJ'$ has $\mathsf dv=0$ and $V^*v+v^*V=J'$. Subtract $d_1(0,v)$. The cocycle condition becomes $V^*X'=X'^*V$.
>
> **⟨2⟩2.** $(X',0)$ is a coboundary iff $X'=RX(u)$ for one $u$ at all steps.
>
> **Proof.** If $X'=X(u)+\mathsf dv$, apply $R$, using $R\mathsf d=0$. Conversely $v=-s(X(u))$ gives $X(u)+\mathsf dv=RX(u)$, and $V^*v+v^*V=0$ by ⟨1⟩2 at $E=0$ since $V^*X(u)=X(u)^*V$.
>
> **⟨2⟩QED.** $B\mapsto VB$ injects the real diagonal $B$ in a puncture-adapted eigenbasis of $D_{l-1}$, counted with multiplicity, into $\mathcal Z_l$.

**⟨1⟩QED.** Steps 1–4; item 4 is $s\mathsf d=1-R$ on $V$ with ⟨1⟩2.

**Reading.** Time averaging replaces the average over objects of [A13](../annulus-cocycle.md), but the group is noncompact and a zero-frequency part survives: one resonant representative per level for arbitrary cochains, counted with multiplicity and before the quotient by the shared density directions, and $R(E)$, with entries $(\lambda-\lambda')V_{\lambda\lambda'}$, $|\lambda-\lambda'|<\Omega$, for the actual defect. At a fixed density an exact isometric intertwiner exists iff in each puncture the coarse levels occur, with multiplicity, among the fine ones. That spectral statement says nothing about closeness to $V$ or locality.

**Locality.** Take $\eta_1$ of Gevrey class $s_0\in(1,2)$, so $\hat g$ has tails $e^{-c(\Omega|t|)^{1/s_0}}$. Truncating the time integral and applying [R22 Lemmas 1–2](../time-filter.md#3-results) on grouped cells, a filtered word $b$ is within $\epsilon\|b\|/\Omega$ of one supported on its arc enlarged by $C\Omega^{-1}(\log\frac1\epsilon)^{s_0}+Cn^{-1}\log\frac n\epsilon$ turns. This is an approximation, not exact support, and the collar vanishes only if $\Omega\to\infty$. $R(V)$ averages the isometries $e^{itD_n}Ve^{-itD_m}$ but is in general neither an isometry nor an embedding.

## 3. Repair of the maps at a given density

**Inputs.** Keep §2 with $|E|_3\le\delta$, and let $0<\kappa\le1$. Disjoint closed intervals $I_j$ of lengths $\varepsilon_j\le\kappa/2$ with $\operatorname{dist}(I_j,\operatorname{spec}D\setminus I_j)\ge\kappa$; $P_j=1_{I_j}(D')$, $Q_j=1_{I_j}(D)$, $P=\sum P_j$, $e_j=\max_{I_j}|\cdot|$; and $\theta_j=C_0\kappa^{-1}\delta(1+e_j)^3\le\frac14$.

**Output PR114.2.** There is a puncture-preserving isometry $W:PK'\to K$ with $WP_jK'\subset Q_jK$, $|(W-V)P|_3\le3C_0\delta/\kappa$ and $\|(DW-WD')P_j\|\le\varepsilon_j$. It extends in two ways.

1. If $V^\#$ is a puncture-preserving isometry with $V^\#(1-P)K'\perp Q_jK$ for all $j$, then $V'=WP+V^\#(1-P)$ is an isometry with $|V'-V|_3\le3C_0\delta/\kappa+2\|(1-P)\Delta\|$ and $|\mathsf dV'|_3\le\max_j\varepsilon_j\|P_j\Delta\|+|\mathsf dV^\#|_3$.
2. If $P=1_{[-\mathsf K,\mathsf K]}(D')$, there is a puncture-diagonal unitary $G$ such that $V'=GV$ extends $W$, $\|V'-V\|\le C\delta$ and $|\mathsf dV'|_3\le C(\delta+\max_j\varepsilon_j)$, with $C=C(\mathsf K,\kappa)$. On $P$ the full-output defect is at most $\max_j\varepsilon_j$.

**⟨1⟩1.** At $\Omega=\kappa$, $R(V)P_j=Q_jVP_j$, $|(V-R(V))P|_3\le C_0\delta/\kappa$ and $\|(1-Q_j)VP_j\|\le\theta_j$.

**Proof.** For $\lambda'\in I_j$ a level $\lambda$ of $D$ lies in $I_j$, where $\eta=1$, or at distance at least $\kappa$, where $\eta=0$. Use item 4 of PR114.1 and $\|\Delta^{-1}P_j\|\le(1+e_j)^3$.

**⟨1⟩2.** $W$ exists.

**Proof.** $G_j=P_jV^*Q_jVP_j\ge(1-\theta_j^2)P_j$. Put $WP_j=Q_jVP_jG_j^{-1/2}$. Then $\|WP_j-Q_jVP_j\|=\|P_j-G_j^{1/2}\|\le\theta_j^2$. These blocks have orthogonal inputs and outputs and $\|P_j\Delta\|\le8(1+e_j)^{-3}$, so their weighted sum is at most $2C_0\delta/\kappa$. Add ⟨1⟩1. Both energies lie in $I_j$ on block $j$.

**⟨1⟩3.** Item 1 holds.

**Proof.** The ranges of $WP$ and $V^\#(1-P)$ are orthogonal, $P$ commutes with $D'$, and the blocks of ⟨1⟩2 are orthogonal.

**⟨1⟩4.** Item 2 holds.

> **⟨2⟩1.** $Z=(W-V)P$ has $\|Z\|+\|DZ\|\le C(\delta+\max\varepsilon_j)$, and $\|DVP\|,\|DWP\|,\|PV^*D\|\le C$.
>
> **Proof.** $DVP=VD'P+EP$, $DWP=WD'P+(\mathsf dW)P$, $PV^*D=PD'V^*+(EP)^*$, and $\|EP\|\le(1+\mathsf K)^3\delta$.
>
> **⟨2⟩2.** With $\pi=VPV^*$, $\pi'=WPW^*$, $M=WPV^*+(1-\pi')(1-\pi)$ has $MVP=WP$ and $\|D(M-1)\|+\|(M-1)D\|\le C(\delta+\max\varepsilon_j)$.
>
> **Proof.** $M-1=ZV^*-(\pi'-\pi)(1-\pi)$ and $\pi'-\pi=Z(WP)^*+VPZ^*$. Each term contains $Z$ or $Z^*$, and $D$ may be moved next to $Z$, $VP$ or $WP$ at bounded cost by ⟨2⟩1.
>
> **⟨2⟩QED.** $M^*M=1-y$ with $y=(1-\pi)\pi'(1-\pi)$ small and commuting with $\pi$. Take $G=M(1-y)^{-1/2}$. It is unitary, $GVP=WP$, $\|G-1\|\le C\|Z\|$, and $[D,G]$ obeys the bound of ⟨2⟩2 by the power series in $y$. Finally $\mathsf d(GV)=GE+[D,G]V$.

**⟨1⟩QED.** Steps 1–4.

### The quadratic sector with equal speeds

**Inputs.** The hypotheses of [PR108.3](refinement-complex.md#3-the-two-sided-defect) ($h\in\mathcal B$, base gap, arbitrary puncture-preserving isometries $V_l$, $\delta_l=|E_l|_3\le\delta_0$, $N_1\ge n_0$, thresholds depending on $k$). Let $h^\#=h-c_1(h)w_1$ be the correction of [PR109.1](ising-repair.md#1-the-density-and-the-rotation), and assume $v_+(h^\#)=v_-(h^\#)$, which holds if $h$ is real in the spin basis (PR108.8).

**Output PR114.3.** Let $H_l=D_{N_l}(h^\#)$, $\Delta^\#_l=(1+H_l)^{-3}$ and $\Delta_l=(1+|D_{N_l}(h)|)^{-3}$. There are puncture-preserving isometries $V'_l$ with
$$
 \|h^\#-h\|\le C\delta_L/N_L,\qquad \|(V'_l-V_l)\Delta^\#_{l-1}\|+\|(V'_l-V_l)\Delta_{l-1}\|\le C(\delta_l+N_l^{-2}),\qquad \|(H_lV'_l-V'_lH_{l-1})\Delta^\#_{l-1}\|\le CN_l^{-2}.                  \tag{2}
$$
**The defect bound holds in the corrected weight only.** In the supplied weight $\Delta_{l-1}$ the maps constructed here can have defect at least $cN_l^{-1/2}$, larger than the supplied defect (⟨1⟩5). Whether other repairs have both bounds is open. **No locality is claimed.** Unlike PR109.4, the map itself is close on all inputs.

**⟨1⟩1.** For one step of defect $\delta$, $V_1=Q_n^*VQ_m$ with $Q_j$ from PR109.4 ⟨1⟩1 has $\|(H_nV_1-V_1H_m)\Delta^\#_m\|+\|(V-V_1)\Delta^\#_m\|\le C\delta$. Equal speeds are not used.

> **⟨2⟩1.** With $A_j=1+H_j$ and $B_j=1+\widetilde H_j$, $\widetilde H_j=Q_j^*D_j(h)Q_j$, both $\|A_j^3B_j^{-3}\|$ and $\|B_j^3A_j^{-3}\|$ are at most $C$, and so is $\|A_jB_j^{-1}\|$.
>
> **Proof.** Both are second quantisations in the same creators. They reduce each occupation pattern of the low lines $|\kappa|\le\frac12$, with the oriented zero choice, and the number $q$ of other excitations. By PR108.1 with $|x_j|\le28\delta$, on such a block both lie between $c(1+\lambda+jq)$ and $C(1+\lambda+jq)$, $\lambda$ the summed low offsets. Bound each product blockwise.
>
> **⟨2⟩QED.** $B_nV_1-V_1B_m=Q_n^*EQ_m$, so $H_nV_1-V_1H_m=Q_n^*EQ_m-(\widetilde H_n-H_n)V_1+V_1(\widetilde H_m-H_m)$, and $V-V_1=(Q_n-1)V_1+Q_nV_1(Q_m^*-1)$. PR109.4 ⟨1⟩1 bounds $(\widetilde H_j-H_j)A_j^{-1}$ and $(Q_j^{(*)}-1)A_j^{-1}$ by $C|x_j|\le\frac12$, so $\|A_nV_1A_m^{-3}\|\le C$ by ⟨2⟩1, and PR108.3 gives $|x_j|\le28\delta$.

**⟨1⟩2.** In each puncture the levels $e\le cm$ of $H_m,H_n$ lie within $C(1+e)^3m^{-2}$ of $\pi w\mathbb Z_{\ge0}$ (NS) and of $\frac\pi4w+2\pi w\mathbb Z_{\ge0}$ (R).

**Proof.** PR108.1 (3) at $y=a=0$, summed over occupied labels with $\sum|p|^3\le(\sum|p|)^3$; (4) at $y=0$ for the R reference.

**⟨1⟩3.** In each puncture separately, PR114.2 item 1 applies to $V_1$ with $\kappa=1$, $(1+\mathsf K)^3=c/(\delta+m^{-2})$ ($\mathsf K$ moved by at most 2 to lie at distance $\ge1$ from the centres of that puncture) and $V^\#$ the map of [PR108.5](refinement-complex.md#5-sharpness-and-the-massive-tower) at $h^\#$.

**Proof.** Centres in one puncture are at least $\pi w\ge3$ apart; NS and R centres can be closer, but $V_1$ and the energies are puncture-diagonal. The intervals of half-length $C(1+e_j)^3m^{-2}\le\frac18$, $e_j$ the centre, about centres below $\mathsf K=O(m^{2/3})$ contain the levels by ⟨1⟩2, and $\theta_j\le Cc$. $V^\#$ has $|\mathsf dV^\#|_3\le Cn^{-2}$ in the weight of $h^\#$ by PR108.5 (7) at $x=0$. It keeps occupation labels, and by PR108.5 ⟨1⟩1 and PR108.1 (4) the fine energy is at least the coarse one minus $Cm^{-2}$. So a coarse level off $P$, above $\mathsf K+\frac12$, is not sent into $Q_j$, below $\mathsf K-\frac12$.

**⟨1⟩4.** For every $Z:K_m\to K_n$ with $\|Z\|\le2$, $\|Z\Delta_m\|\le C\|Z\Delta^\#_m\|+C|x_m|$.

**Proof.** As $D_m(h)\ge0$ at large $m$ (PR109.4), $\Delta_m=Q_mB_m^{-3}Q_m^*$, and $ZQ_mB_m^{-3}=ZA_m^{-3}(A_m^3B_m^{-3})+Z(Q_m-1)A_m^{-1}(A_mB_m^{-1})B_m^{-2}$. Use ⟨2⟩1 of ⟨1⟩1 and PR109.4 ⟨1⟩1.

**⟨1⟩5.** Let $n=2m$, $h=h_0+n^{-2}w_1$ and $V$ the transcription of PR108.5 at $h$. Then the hypotheses hold, $h^\#=h_0$, $\delta\le C/n$, and the map $V'$ built in ⟨1⟩3 satisfies $\|(H_nV'-V'H_m)\Omega_m(h)\|\ge cm^{-1/2}$, while $\Delta_m\Omega_m(h)=\Omega_m(h)$.

**Proof.** The first claims are PR109.4 ⟨1⟩5 ⟨2⟩1. By its ⟨2⟩2 at size $m$ with $\tau=n^{-2}$, $\Omega_m(h)$ has at least $cm$ orthogonal two-particle components over the massless vacuum, of modulus at least $c\tau$, at strand angles in $[\frac1{32},\frac1{16}]$. They lie above $\mathsf K=O(m^{2/3})$, so $V'$ acts on them by $V^\#$, which keeps labels. Fine minus coarse pair energy is at least $c'm$ there, since $2\sin\frac\theta2>\sin\theta$ uniformly. These images are orthogonal to each other and to the range of $WP$, which $H_n$ preserves. So the defect on $\Omega_m(h)$ has norm at least $c'm\cdot c\tau\sqrt{cm}$.

**⟨1⟩QED.** By ⟨1⟩3, $\|(1-P)\Delta^\#_m\|\le C(\delta+m^{-2})$ and $\varepsilon_j\|P_j\Delta^\#_m\|\le Cm^{-2}$. With ⟨1⟩1 and PR114.2 item 1 this gives (2) in the corrected weight at each step, and ⟨1⟩4 with $|x_m|\le28\delta$ gives the map bound in the supplied weight. PR109.1 and PR108.3 bound $h^\#-h$. Step 5 shows that the defect bound does not transfer to $\Delta_m$.

### Equal speeds cannot be dropped

**Output PR114.4.** There are $N,c,t_0>0$ depending on $k$ as follows. Let $0<t\le t_0$, $m\in[N/t,2N/t]$ even, $n=2m$, $h_t=h_0+tp_2$ as in PR108.9 (tilt $2t$), $\Delta_t=(1+D_m(h_t))^{-3}$ and $\delta=13t^2$. There is a puncture-preserving isometry $V$ with $\|(D_n(h_t)V-VD_m(h_t))\Delta_t\|\le\delta$. But every $h'\in\mathcal B$ and puncture-preserving isometry $V'$ with defect at most $c\delta$ at $h'$ satisfy $\|h'-h_t\|+\|(V'-V)\Delta_t\|\ge c\sqrt\delta$.

**⟨1⟩1.** $V$ exists.

**Proof.** Let $\xi^j_\pm\in\mathrm{NS}_-$ be the one-particle vectors at $h_t$ with cell offsets $\pm\frac12$, of opposite cell momenta. Their energies are below $4$ and differ by $8j\sin(\frac\pi{2j})t\le4\pi t$ (PR108.9). Let $G$ rotate the plane of $\xi^m_\pm$ by the angle $t$ and put $V=V^\#G$ with the transcription $V^\#$ of PR108.5 at $h_t$, which sends $\xi^m_\pm$ to $\xi^n_\pm$. As $G$ fixes the complement of that plane, $\|\Delta_t^{-1}G\Delta_t\|\le C$, so $\|(\mathsf dV^\#)G\Delta_t\|\le Cm^{-2}$. Also $\|[D_m,G]\|\le4\pi t|\sin t|$. Take $C/N^2\le13-4\pi$.

**⟨1⟩2.** Let $b>0$ be small. If $\|h'-h_t\|\le bt$ and $V'$ has defect at most $bt^2$ at $h'$, let $\xi'^j_\pm$ be the same vectors at $h'$. Then $V'\xi'^m_\pm=\lambda_\pm\xi'^n_\pm+r_\pm$ and $V'^*\xi'^n_-=\bar\lambda_-\xi'^m_-+r'_-$ with $r_\pm\perp\xi'^n_\pm$, $r'_-\perp\xi'^m_-$ and $\|r_\pm\|,\|r'_-\|\le Cbt$.

**Proof.** $|x_m(h')|\le CNb$, so for small $b$ PR108.1 (2), (4) give $D_m(h')$ a joint gap $\frac12$, and PR108.3 with $g=\frac12$ gives $|x_n(h')|\le28bt^2$. The tilt of $h'$ is at least $t$, so by PR108.1 (3) the level of $\xi'^m_\pm$ differs from that of $\xi'^n_\mp$ by at least $2\pi t-O(m^{-2}+b^2t^4)\ge\pi t$. Other $\mathrm{NS}_-$ levels of $D_n(h')$ are a fixed distance away: other single offsets have $|p|\ge\frac32$, high lines cost order $n$, and three particles cost at least $2.7\pi$. Divide the defect by these gaps. For the adjoint, $\|r'_-\|^2=\|V'^*\xi'^n_-\|^2-|\lambda_-|^2\le1-|\lambda_-|^2=\|r_-\|^2$.

**⟨1⟩3.** With phases chosen, $\xi^m_+=\alpha\xi'^m_++\rho$ and $\xi^n_-=\alpha'\xi'^n_-+\rho'$ with $\|\rho\|,\|\rho'\|\le C_Nb\sqrt t$, and $\rho,\rho'$ have the cell-shift eigenvalues of $\xi^m_+,\xi^n_-$.

**Proof.** Pass from $h_t$ to $h'^\#$ by the rotation of PR109.1 ⟨1⟩3–4 with reference $h_t$. Its real one-body logarithm has norm $O(bt)$ and Hilbert–Schmidt norm $O(\sqrt j\,bt)$, so by [PR95 §4 ⟨1⟩4](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width) its Clifford generator, with the scalar removed, has norm $O(\sqrt j\,bt)$ on one-particle states. Pass to $h'$ by PR109.4 ⟨1⟩1 at cost $O(|x_j(h')|)$. Both rotations are shift invariant, so their implementations commute with the cell shift and fix the vacuum phase. The one-particle shift eigenvalues $e^{\mp\pi i/j}$ are distinct, and $m\le2N/t$.

**⟨1⟩QED.** If $\|h'-h_t\|\ge bt$, the density term is at least $(b/\sqrt{13})\sqrt\delta$. Otherwise take $c\le b/13$ in ⟨1⟩2 and expand $\langle\xi^n_-,V'\xi^m_+\rangle$ by ⟨1⟩3. The part with $\xi'^n_-$ is $\langle r'_-,\xi^m_+\rangle$, at most $\|r'_-\|$, since $\xi^m_+\perp\xi'^m_-$ by the shift. The part $\langle\rho',V'\xi'^m_+\rangle=\langle\rho',r_+\rangle$ by the shift. The rest is at most $\|\rho\|\|\rho'\|\le C_N^2b^2t$. For small $b$ the total is at most $t/4$, while for $V$ it has modulus $|\sin t|$. As $\xi^m_+$ has energy below $4$, $\|(V'-V)\Delta_t\|\ge5^{-3}(\sin t-t/4)\ge c_0t$. Take $c=\min(b/13,b/\sqrt{13},c_0/\sqrt{13})$.

So the linear rate of the [proposed statement](../../PLAN.md#small-implies-near) fails for arbitrary isometries near $h_0$, even for a fixed-factor improvement, along single steps. The proof covers competing isometries, not arbitrary linear maps. The example mixes a right and a left mover. For local Gaussian maps PR114.8 bounds such mixing by its error (7), which allows finite-size mixing.

## 4. The low-frequency projection of one interacting word

**Inputs.** $h=h_0$ ($v_\pm=1$). $V^0$ is the exact synthesis of [PR109.2](ising-repair.md#2-first-power-comparison-and-the-full-output-defect) at $h_0$, phased to send each list $A$ of low occupied offsets to the same list. Offsets $\mathsf p>0$ lie on branches $0,\pi$ (strand momenta $2\pi\mathsf p/L$, $\pi-2\pi\mathsf p/L$), with sums $\mathsf P_0,\mathsf P_\pi$, $\mathsf P=\mathsf P_0+\mathsf P_\pi$. On R, $\zeta=i\Gamma_0\Gamma_\pi$ with $\Gamma_0,\Gamma_\pi$ the normalised constant and alternating Majoranas, so $\zeta=-s$ on the bottom of $\mathrm R_s$; on NS, $\zeta=0$. For an even Hermitian word $u$ on $k$ cells, $X(u)=\dot D_n(u)V^0-V^0\dot D_m(u)$ with $\dot D_n(u)=n(S_n(u)-\langle\Omega_n,S_n(u)\Omega_n\rangle)$. Filter at $\Omega=1$. On the line $\langle\gamma_x\gamma_y\rangle=-i\mathsf c(y-x)$ with $\mathsf c(r)=2/(\pi r)$ for odd $r$ and $0$ for even $r\ne0$. Contracting all but two factors of $u$ with it gives a quadratic word $\tilde u$. Put $\mathsf m(u)=\frac12d\mu_{h_0}(\tilde u)$, so $\mathsf m(w_1)=1$.

**Output PR114.5.** For fixed $\mathsf K$, $m\ge m_0(k,\mathsf K)$ and full output,
$$
 \big\|\big(R[X(u)]-(n-m)\,\mathsf m(u)\,V^0\zeta\big)P_m(\mathsf K)\big\|\le C_{k,\mathsf K}\|u\|\,m^{-2}.                                  \tag{3}
$$
Hence $u^\perp=u-\mathsf m(u)w_1$ and $v=-s(X(u^\perp))$ give $\|(X(u^\perp)+\mathsf dv)P_m(\mathsf K)\|\le C_{k,\mathsf K}\|u\|m^{-2}$. Conversely, if $V^{0*}v+v^*V^0=0$ and $|X(u)+\mathsf dv|_3\le y$ at one step, then $|\mathsf m(u)|(n-m)\le C_k(y+\|u\|m^{-3})$. So exactly one shared coefficient must be tuned at first order, the same at every size.

**⟨1⟩1.** Between bounded lists, $\dot D_n(u)$ is a sum of Wick monomials in the low modes and $\Gamma_0,\Gamma_\pi$, and those with $2r$ factors contribute $O_{k,\mathsf K}(\|u\|n^{2-r^2})$ for $r\ge2$.

**Proof.** Expand $u$ in at most $2^{4k}$ Clifford monomials and normal order (on R with the trace on the zero plane). Each factor $\gamma_x$ contributes a wave $O(L^{-1/2})\sigma^xe^{iqx}$, $\sigma=\pm1$, $|q|\le C_{\mathsf K}/L$. The coefficient of a product of $2r$ distinct modes combines determinants $\det[\sigma_i^{x_j}e^{iq_ix_j}]$. Rows with equal $\sigma$ may be replaced by divided differences, which gives a factor $C_{\mathsf K}/L$ for each of at least $r(r-1)$ such pairs. Multiply by $n$ for the cell sum, $n$ for the scale and $L^{-r}$.

**⟨1⟩2.** Between lists of equal limiting energy the terms with $r\le1$ are diagonal and equal $n\mathsf m_n(u)\zeta+\sigma_0\mathsf P_0+\sigma_\pi\mathsf P_\pi+\varrho_\varepsilon+O_{k,\mathsf K}(\|u\|n^{-2})$, with $\sigma_0,\sigma_\pi,\varrho_\varepsilon$ independent of $n$.

**Proof.** Bilinears conserve cell momentum. For bounded offsets this leaves $c^*_{\mathsf p}c_{\mathsf p}$, pairs at equal offsets on the two branches, which change the limiting energy, and $\Gamma_0\Gamma_\pi$. The contractions are $\mathsf c_\varepsilon(r)=\frac2L\csc\frac{\pi r}L$ (NS), $\frac2L\cot\frac{\pi r}L$ (R) at odd $r$ and $0$ at even $r\ne0$ ([PR111.1 ⟨1⟩4](ising-quartic.md#1-the-interaction-and-its-exact-symmetries), [PR111.3 ⟨1⟩3](ising-quartic.md#3-first-order-and-why-a-form-bound-fails)), and equal $\mathsf c(r)+O(n^{-2})$. The coefficient of $c^*_{\mathsf p}c_{\mathsf p}$ is $\frac n2f(q)$ with $f$ an odd trigonometric polynomial whose coefficients are within $C\|u\|n^{-2}$ of fixed ones. The scalar is $n^2$ times a difference of two polynomials in the $\mathsf c_\varepsilon(r)$ with the same leading terms.

**⟨1⟩3.** $\mathsf m_n(u)=\mathsf m(u)+O_k(\|u\|n^{-4})$.

**Proof.** At zero-plane value $\zeta$ the two-point function at odd $y-x$ is $-i(\mathsf c_+(y-x)-(-1)^x2\zeta/L)$, and it vanishes at even $y-x\ne0$. So a monomial contributes only with equally many even positions $A_i$ and odd positions $B_j$, and then its expectation is a phase times $\det(M+z\mathbf 1\mathbf 1^{\mathsf T})$ with $M_{ij}=\mathsf c_+(B_j-A_i)$ and $z=-2\zeta/L$. This is affine in $z$ with slope $-\det\begin{pmatrix}0&\mathbf1^{\mathsf T}\\\mathbf1&M\end{pmatrix}$. Now $\mathsf c_+(r)=\mathsf c(r)-\frac{2\pi}{3L^2}r+O(L^{-4})$, and a correction $\beta(B_j-A_i)$ of $M$ is removed from the bordered determinant by adding multiples of its first row and column.

**⟨1⟩QED.** $V^0$ preserves lists and $\zeta$, so $\sigma_0,\sigma_\pi,\varrho_\varepsilon$ cancel in $X(u)$. The filter keeps exactly the pairs of equal limiting energy, whose spacing in a puncture is $2\pi$. This gives (3), and $X+\mathsf dv=R[X]$ gives the corollary. For the converse use $\Lambda$ of PR108.7. Since $V^0\xi_{s,m}=\xi_{s,n}$, $2\operatorname{Re}\langle\xi_{s,n},v\xi_{s,m}\rangle=\langle\xi_{s,m},(V^{0*}v+v^*V^0)\xi_{s,m}\rangle=0$, so $\Lambda(\mathsf dv)=0$. On the bottoms only $\zeta$ and scalars act, so $\Lambda(X(u))=2n\mathsf m_n(u)-2m\mathsf m_m(u)$ exactly. Apply ⟨1⟩3.

**Output PR114.6 (the word $q_0=\gamma_0\gamma_1\gamma_2\gamma_3$).**

1. For every occupation list $A$ put $\mathsf c_r(A)=\mathsf c_\varepsilon(r)-\frac4L\sum_{k\in A}\sin rk$ ($r=1,2,3$, $\mathsf c_\varepsilon(2)=0$). Then
$$
 n\langle A|S_n(q_0)|A\rangle=n^2\Big[-\mathsf c_1(A)^2+\mathsf c_2(A)^2-\mathsf c_1(A)\mathsf c_3(A)+\tfrac{2\zeta}L\big(3\mathsf c_1(A)-\mathsf c_3(A)\big)\Big].                \tag{4}
$$
2. $\mathsf m(q_0)=\frac8{3\pi}$, and on fixed bands, with $\varkappa$ diagonal on lists,
$$
 R[X(q_0)]=\tfrac8{3\pi}(n-m)V^0\zeta+(n^{-2}-m^{-2})V^0\varkappa+O_{\mathsf K}(m^{-3}),                                              \tag{5}
$$
$$
 \varkappa=-\tfrac{11\pi^2}9\textstyle\sum\mathsf p^3-4\pi^2\mathsf P_0\mathsf P_\pi+\begin{cases}\frac{\pi^2}{12}\mathsf P&(\mathrm{NS}),\\[2pt]
 \frac{\pi^2}{72}-\frac{\pi^2}6\mathsf P&(\mathrm R).\end{cases}
$$
3. Exactly, $\Lambda(X(q_0))=f(n)-f(m)$ with $f(n)=\frac12\big(3\cot\frac\pi{4n}-\cot\frac{3\pi}{4n}\big)=\frac{16n}{3\pi}+\frac{\pi^3}{240n^3}+O(n^{-5})$, while $\Lambda(X(u))=(n-m)d\mu(u)$ exactly for quadratic $u$.
4. For **every** $u\in\mathcal P_k$ and every puncture-diagonal $v$ with $V^{0*}v+v^*V^0=0$,
$$
 |X(q_0)+X(u)+\mathsf dv|_3\ge\tfrac4{530}\Big(\sin^2\tfrac\pi{2m}-\sin^2\tfrac\pi{2n}\Big)\ge\tfrac1{80}m^{-2}\quad(m\text{ large}).
$$

**⟨1⟩1.** Item 1 holds.

**Proof.** On a list the two-point function is $-i\mathsf c_r(A)$ at even $r$ and $-i(\mathsf c_r(A)-(-1)^x2\zeta/L)$ at odd $r$ (as in PR111.3 ⟨1⟩3). The pairs $01,23,03$ start at even positions and $12$ at an odd one. Wick's formula $\langle01\rangle\langle23\rangle-\langle02\rangle\langle13\rangle+\langle03\rangle\langle12\rangle$ gives (4); the $\zeta^2$ terms cancel.

**⟨1⟩2.** Items 2 and 3 hold.

> **⟨2⟩1.** Off-diagonal entries of $\dot D_n(q_0)$ between different lists of equal limiting energy are $O_{\mathsf K}(n^{-3})$.
>
> **Proof.** By PR114.5 ⟨1⟩1–2 they come from four factors. With two on each branch, energy and momentum make each pair diagonal. Otherwise three signs $\sigma$ agree, which gives three divided differences.
>
> **⟨2⟩2.** With $\Sigma_r=\sum_{k\in A}\sin rk$ and $c_r=\mathsf c_\varepsilon(r)$, the dependence of (4) on $A$ is
> $$
> \tfrac L4\big[(2c_1+c_3)\Sigma_1+c_1\Sigma_3\big]-\Sigma_1^2+\Sigma_2^2-\Sigma_1\Sigma_3+\zeta\big[\tfrac n2(3c_1-c_3)-2{\textstyle\sum_{k\in A}}\sin^3k\big].
> $$
>
> **Proof.** Substitute, with $n^2=L^2/16$ and $3\sin k-\sin3k=4\sin^3k$.
>
> **⟨2⟩3.** This gives $\varkappa$.
>
> **Proof.** With $q=2\pi\mathsf p/L$, $\sin2k=\pm2q+O(q^3)$ on branches $0,\pi$ and $\sin rk=rq-\frac{r^3q^3}6+O(q^5)$ on both for odd $r$. The quadratic terms give $-16(\sum_0q)(\sum_\pi q)=-4\pi^2\mathsf P_0\mathsf P_\pi n^{-2}$. The linear ones give $\frac L4(5c_1+c_3)\sum q$ with $5c_1+c_3=\frac{32}{3\pi}+\frac{8\pi}{3L^2}$ (NS) and $\frac{32}{3\pi}-\frac{16\pi}{3L^2}$ (R). The cubic ones give $-\frac L{24}(29c_1+c_3)\sum q^3\to-\frac{11\pi^2}9\sum\mathsf p^3n^{-2}$. The R scalar is $n^2[(c_1^2+c_1c_3)_{\rm NS}-(c_1^2+c_1c_3)_{\rm R}]=\frac23+\frac{\pi^2}{72n^2}+O(n^{-4})$.
>
> **⟨2⟩QED.** On R, $nc_r=\frac12\cot\frac{\pi r}{4n}$, so the coefficient of $\zeta$ is $\frac12f(n)$, with $\zeta=-s$ on the bottoms. Use $3\cot x-\cot3x=\frac8{3x}+\frac8{15}x^3+O(x^5)$. The quadratic case is PR108.7.

**⟨1⟩3.** Item 4 holds.

**Proof.** Let $\Omega,\xi_0,\xi_\pi,\xi_{0\pi}$ be the NS lists with no particle, one particle of offset $\frac12$ on either branch, and both, and $\mathcal N(X)=\operatorname{Re}[\langle\xi_{0\pi},X\xi_{0\pi}\rangle-\langle\xi_0,X\xi_0\rangle-\langle\xi_\pi,X\xi_\pi\rangle+\langle\Omega,X\Omega\rangle]$ with fine vectors on the left. Diagonals of quadratic operators are affine in the occupations, so $\mathcal N(X(u))=0$, and $\mathcal N(\mathsf dv)=0$ as in PR114.5. By ⟨2⟩2 the mixed difference at size $n$ is $-4\sin k\sin l(\cos k-\cos l)^2=-4\sin^2\frac\pi{2n}$ at $k=\frac\pi L$, $l=\pi-k$. The coarse energies are $0$, at most $\pi$ twice and at most $2\pi$, so $|\mathcal N(X)|\le(1+2(1+\pi)^3+(1+2\pi)^3)|X|_3\le530|X|_3$.

**⟨1⟩QED.** Steps 1–3.

**Consequences.** After tuning by $\frac8{3\pi}w_1$ the R splitting keeps $\frac{\pi^3}{240}(n^{-3}-m^{-3})$, which no shared coefficient cancels at two steps, and two opposite movers keep $-4\pi^2\mathsf p\mathsf p'(n^{-2}-m^{-2})$; both are summable. Item 4 is relative to quadratic densities ($u=-q_0$ removes everything) and to first order.

## 5. The cost of moving the density

**Inputs.** $u_1=-i(\gamma_0\gamma_1-\gamma_2\gamma_3)$ and $h_{(t)}=h_0+(e^t-1)(-i\gamma_0\gamma_1)+(e^{-t}-1)(-i\gamma_2\gamma_3)=h_0+tu_1+O(t^2)$. In PR108 (1), $\operatorname{Pf}A=e^te^{-t}-1=0$, so $\mu(h_{(t)})=0$ and $d\mu_{h_0}(u_1)=0$.

**Output PR114.7.**

1. Let $V\Omega_m=\Omega_n$ at $h_0$ and $n\ge\max(4,2m)$. If $\|(X(u_1)+\mathsf dv)\Omega_m\|\le y$, then $|v|_3\ge\|v\Omega_m\|\ge0.09\sqrt n-y/(5n)$.
2. Let $h,h'$ lie in a smaller ball with $\mu=0$ and $v_+=v_-$. There are even Gaussian unitaries $\mathsf Q_j=\exp\sum_ia_{i,j}$, from one rule at all sizes and on both seams, with translation-covariant terms $\|a_{i,j}\|\le C\|h'-h\|$ and stretched-exponential tails, such that if $V$ has defect $\delta$ at $h$, then $V'=\mathsf Q_nV\mathsf Q_m^*$ has defect at most $C(\delta+m^{-4/5})$ at $h'$. These changes telescope along a tower.
3. For any Hermitian even word $u$ and fixed-range even density, filter on $K_l$ alone at $\Omega_l=\omega N_l$ and put $A_l=-s_l(\dot D_l(u))$. Then $A_l^*=-A_l$ is a sum of cell terms of norm at most $2C_0\|u\|/\omega$, $v_l=A_lV_l-V_lA_{l-1}$ satisfies $V_l^*v_l+v_l^*V_l=0$, and exactly
$$
 X_l(u)+\mathsf d_lv_l=R_l(\dot D_l(u))V_l-V_lR_{l-1}(\dot D_{l-1}(u))+A_lE_l-E_lA_{l-1}.                                           \tag{6}
$$
For each $B>0$ the cell terms are within $O_B(N_l^{-B})$ of skew-adjoint terms of width $O_B((\log N_l)^{s_0})$ cells; with these, $v_l$ stays exactly tangent and (6) holds up to $O_B(N_l^{3-B})$ in operator norm.

**⟨1⟩1.** Item 1 holds.

**Proof.** $S_n(u_1)=-i\sum_x\cos(\frac{\pi x}2)\gamma_x\gamma_{x+1}$ creates from $\Omega_n$ the pairs of positive momenta with $k+k'\in\{\frac\pi2,\frac{3\pi}2\}$, with amplitudes $2|\sin\frac{k-k'}2|$ and energies $4\sqrt2n\cos\frac{k-k'}2\in[4n,4\sqrt2n]$. So $\Phi_n=\dot D_n(u_1)\Omega_n$ has $\|\Phi_n\|^2=2n^2(n-\csc\frac\pi{2n})$. As $X(u_1)\Omega_m=\Phi_n-V\Phi_m$ and $(\mathsf dv)\Omega_m=D_nv\Omega_m$, pairing with $\Phi_n/\|\Phi_n\|$ gives $4\sqrt2n\|v\Omega_m\|\ge\|\Phi_n\|-\|\Phi_m\|-y$. Since $\frac1n\csc\frac\pi{2n}$ decreases, $\|\Phi_m\|\le2^{-3/2}\|\Phi_n\|$ and $\|\Phi_n\|\ge0.83n^{3/2}$.

**⟨1⟩2.** Item 2 holds.

> **⟨2⟩1.** With $\varsigma=w(h')/w(h)$ and $Y_j=\mathsf Q_j^*D_j(h')\mathsf Q_j-\varsigma D_j(h)$, $\|Y_j1_{\le\mathsf K}(D_j)\|\le C(1+\mathsf K)^3j^{-2}$ and $\|Y_j(1+D_j)^{-1}\|\le C$.
>
> **Proof.** Run PR109.1 ⟨1⟩3–4 with reference $h$; it uses only zero mass and the margins of the ball, and the logarithm of the symbol is Gevrey of size $C\|h'-h\|$. Both energies are diagonal on the low lines, where by PR108.1 (3) the increments of $Y_j$ are $O(|\mathsf p|^3j^{-2})$, as are the R references. Other modes cost at least $cj$, differ by $O(j)$ and keep their number.
>
> **⟨2⟩2.** $\|(1+D_n)1_{>\mathsf K}(D_n)V(1+D_m)^{-3}\|\le C(\delta+\mathsf K^{-2})$.
>
> **Proof.** On inputs above $\mathsf K/2$ use $D_nV=E+VD_m$. Below, $Z=1_{>\mathsf K}V1_{\le\mathsf K/2}$ solves $D_nZ-ZD_m=1_{>\mathsf K}E1_{\le\mathsf K/2}$ across a gap $\mathsf K/2$, so $Z$ and $D_nZ$ have weighted norms at most $2\delta/\mathsf K$ and $2\delta$.
>
> **⟨2⟩QED.** The defect of $V'$ is conjugate to $\varsigma E+Y_nV-VY_m$. Split $Y_nV$ at $\mathsf K=n^{2/5}$.

**⟨1⟩3.** Item 3 holds.

**Proof.** $[D_l,A_l]=-(1-R_l)\dot D_l(u)$ by PR114.1 on endomorphisms of $K_l$. Insert $D_lV_l=E_l+V_lD_{l-1}$ in $\mathsf d_l(A_lV_l-V_lA_{l-1})$. Each cell term, with one scalar of the ground subtraction, costs $C_0\Omega_l^{-1}\cdot2N_l\|u\|$. As $u$ is Hermitian, $s(Y)^*=-s(Y^*)$ makes $A_l$ skew, which gives tangency for $A_l$ and for skew parts of any approximants. For the width, truncate the time integral at $C_B(\log N_l)^{s_0}/N_l$ by the Gevrey tail and apply R22 Lemmas 1–2 with a buffer of that many cells; the microscopic times are $N_l$ times the scaled ones. Summing $O_B(N_l^{-B})$ over $N_l$ cells and using $\|D_j\|\le Cj^2$ gives the error in (6).

**⟨1⟩QED.** Steps 1–3.

**Decision.** For a **prescribed** change $u_1$ no solution of $X_l(u_1)+\mathsf d_lv_l=O(1)$ is bounded uniformly in size, in either norm. This says nothing about a right inverse with the density free. At first order PR114.5 forces only the mass direction, at size $|X|_3/N_L$.

**The right cost.** For towers $(h,V)$ and $(h',V')$,
$$
 \|h'-h\|+\inf_{\mathsf Q}\Big(\mathsf a(\mathsf Q)+\sup_l|V'_l-\mathsf Q_lV_l\mathsf Q_{l-1}^*|_3\Big),
$$
over even local unitaries $\mathsf Q_l$ from one rule with generators of norm $\mathsf a(\mathsf Q)$ per cell, modulo unitaries commuting with the energies. Item 2 lifts this to $|\cdot|_3$ for quadratic densities with $\mu=0$, $v_+=v_-$. Item 3 does not: $\|A_l\|$ is extensive, so $A_lE_l$ is only $O(n|E_l|_3)$, and the residual below frequency $\omega n$ is not estimated.

## 6. Local Gaussian maps are rigid

**Inputs.** A step as in PR108.3 and $h^\#,H_j$ as in PR114.3, **with no condition on the speeds**. $V$ is *Gaussian with collar $\mathsf w$ and one rule*: on each full seam space $V\gamma(g)=\gamma(v_\varepsilon g)V$ with $v_\varepsilon$ real isometries; $v_\varepsilon(y,x)=0$ unless $y/4n$ and $x/4m$ are within angular distance $\mathsf w$; on each arc shorter than $\frac12$, $v_+=v_-$ after moving the seam away. Vacancy insertion followed by even Gaussian circuits qualifies ([F7.2 step 2](../ising-punctures.md#2-a-single-physical-step)); translation covariance is not assumed. Put $\mathsf t=\delta+\mathsf w+m^{-1}$; $V^\#$ is the exact synthesis of PR109.2 for $h^\#$.

**Output PR114.8.** There are $\mathsf t_0,C$ such that for $\mathsf t\le\mathsf t_0$ there is a unitary $\mathsf C$, scalar on each puncture of $K_m$, with
$$
 \|(V-V^\#\mathsf C)P_m(\mathsf K)\|\le C(1+\mathsf K)^{11/2}\,\mathsf t\quad(\mathsf K\le m^{1/2}),\qquad |V-V^\#\mathsf C|_3\le C\,\mathsf t^{6/11}.        \tag{7}
$$
in the weight of $h^\#$, and by PR114.3 ⟨1⟩4 the second bound also holds in the supplied weight. Hence if every map of a tower qualifies with $\mathsf t_l=\delta_l+\mathsf w_l+N_{l-1}^{-1}\le\mathsf t_0$, then $h^\#$ and $V'_l=V^\flat_l\mathsf C_l$, with $V^\flat_l$ the circuits of [PR109.3](ising-repair.md#3-circuits-joint-preparation-and-survival), form a tower with one density, $\|h^\#-h\|\le C\delta_L/N_L$, collars $C(\log N_l)^2/N_l$, defects $|\cdot|_3\le CN_l^{-2}$ in the weight of $h^\#$, $|V'_l-V_l|_3\le C\mathsf t_l^{6/11}$ in either weight, and the gap, heat, preparation and survival of PR109.3.

Let $g^j_{\sigma,p}=R_jg^{0,j}_{\sigma,p}$, $\sigma\in\{0,\pi\}$, with $g^{0,j}_{0,p}(x)=(4j)^{-1/2}e^{2\pi ipx/4j}$, $g^{0,j}_{\pi,p}=(-1)^xg^{0,j}_{0,p}$, $p\in\mathbb Z+\frac12$ (NS) or $\mathbb Z$ (R), $|p|\le j/16$, $R_j$ the rotation of PR109.1. Their energies are $2\pi v_+p$ and $-2\pi v_-p$ up to $C|p|^3j^{-2}$, and $\overline{g_{\sigma,p}}=g_{\sigma,-p}$. $\mathsf M_j$ multiplies by $e^{2\pi ix/4j}$.

**⟨1⟩1.** $\|v_\varepsilon\mathsf M_m-\mathsf M_nv_\varepsilon\|\le C\mathsf t$ and $\|\mathsf M_jg^j_{\sigma,p}-g^j_{\sigma,p+1}\|\le C/j$.

**Proof.** Cut the circle into arcs of length between $\mathsf w+\frac1m$ and twice that. Only equal or adjacent arcs are coupled, and on each such pair the phase is constant up to $C\mathsf t$; sum three block diagonals. The second claim is exact for $g^0$, and the symbol of $R_j$ is Lipschitz.

**⟨1⟩2.** In NS, for $(1+|p|)^3\le cm^2$, $v_-g^m_{\sigma,p}=y_{\sigma,p}g^n_{\sigma,p}+z_{\sigma,p}g^n_{\bar\sigma,q}+O((1+|p|)^3\delta)$, where $(\bar\sigma,q)$ is the unique mode of the other branch with energy within $1$ of that of $(\sigma,p)$, and $z=0$ if none exists.

**Proof.** By PR114.3 ⟨1⟩1, $V$ maps an eigenvector of $H_m$ at $e$ into levels of $H_n$ within $1$ of $e$ up to $C(1+e)^3\delta$, and $V\Omega_m=c\Omega_n+O(\delta)$. For positive energy $V\gamma(g)\Omega_m=c\gamma(v_-g)\Omega_n+O(\delta)$, whose one-particle part is the positive part of $v_-g$. Its negative part is $O(\delta)$ since $\gamma(v_-\bar g)V\Omega_m=V\gamma(\bar g)\Omega_m=0$. Conjugate for negative energy.

**⟨1⟩3.** There are signs $s_\sigma$ with $v_-g^m_{\sigma,p}=s_\sigma g^n_{\sigma,p}+O(\mathsf t(1+|p|)^4)$.

**Proof.** Apply ⟨1⟩1 to ⟨1⟩2 at $p$ and compare with ⟨1⟩2 at $p+1$. Raising both offsets changes the energy difference by $\pm2\pi(v_++v_-)$, above $11$, so $g_{\bar\sigma,q+1}$ is not the partner of $(\sigma,p+1)$. Hence $|z_{\sigma,p}|,|y_{\sigma,p+1}-y_{\sigma,p}|=O(\mathsf t(1+|p|)^3)$. Reality of $v_-$ gives $y_{\sigma,-1/2}=\overline{y_{\sigma,1/2}}$, so $y_{\sigma,1/2}=\pm1+O(\mathsf t)$. Sum the increments.

**⟨1⟩4.** ⟨1⟩3 holds in R for $|p|\le m^{1/2}$ with the same signs, zero modes included, and $s_0=s_\pi$.

> **⟨2⟩1.** Take smooth $\varphi_i$ forming a partition of unity, supported in charts shorter than $\frac12$ with a fixed margin exceeding the collar. In a chart use one lift $\theta$ of the angle and move both seams outside it. Then $\varphi_ig^R_{\sigma,p}=\psi_ig^{NS}_{\sigma,p-1/2}+O(\frac1j)$ with $\psi_i=\varphi_ie^{i\pi\theta}$ extended by zero, the same chart and multiplier at both sizes.
>
> **Proof.** In this gauge the free carriers at offsets $p$ and $p-\frac12$ differ by $e^{i\pi\theta}$, and the symbol of $R_j$ is Lipschitz.
>
> **⟨2⟩2.** $v_+g^m_{\sigma,p}=s_\sigma g^n_{\sigma,p}+O(\mathsf t(1+|p|)^4)$.
>
> **Proof.** By the common rule $v_+=v_-$ on $\varphi_ig^R$, whose image stays in the chart. Expand $\psi_i=\sum_r\hat\psi_i(r)\mathsf M^r$, use $\mathsf M^rg_q=g_{q+r}+O(|r|/j)$ and ⟨1⟩3 for $|r|\le m^{1/4}$; the rest costs $O(m^{-2})$, and $\sum_r|\hat\psi_i(r)|(1+|r|)^4<\infty$. Return by ⟨2⟩1 and sum over $i$.
>
> **⟨2⟩QED.** Let $\zeta_j=i\gamma(g_{0,0})\gamma(g_{\pi,0})$ with the transported zero plane; it equals $-s$ on the bottom of $\mathrm R_s$ at every size by the continuous transport of PR109.2. By ⟨2⟩2, $V\zeta_m=s_0s_\pi\zeta_nV+O(\mathsf t)$. $V$ maps the bottom of $\mathrm R_s$ to that of $\mathrm R_s$ up to $O(\delta)$, the next level being $5$ higher. So $s_0s_\pi=1$.

**⟨1⟩5.** The band estimate in (7) holds.

**Proof.** Let $\mathfrak A$ be generated by the $\gamma(g^m_{\sigma,p})$ with $|p|\le\mathsf K$, $\mathsf n\le4\mathsf K+4$ modes closed under conjugation. Other modes cost more than $\mathsf K$, and $\mathfrak A$ is a full matrix algebra, so every unit $\xi\in P_m(\mathsf K)$ on a seam is $A\Omega^\varepsilon_m$ with $\|A\|=1$, $\Omega^\varepsilon_m$ the even reference. Let $VA=\phi(A)V$, $V^\#A=\phi^\#(A)V^\#$, $s=s_0$, $\alpha_s:\gamma\mapsto s\gamma$. $V^\#$ sends $g^m_{\sigma,p}$ to $g^n_{\sigma,p}$, so by ⟨1⟩3–4 $v_\varepsilon$ and $sv^\#_\varepsilon$ differ on the span by $\epsilon\le C\sqrt{\mathsf n}(1+\mathsf K)^4\mathsf t$. If $\epsilon\le\frac12$ a real rotation of rank $\le2\mathsf n$ and size $C\epsilon$ maps one image to the other, and its Clifford lift is within $C\mathsf n\epsilon$ of $1$. So $\|\phi(A)-\phi^\#(\alpha_sA)\|\le C(1+\mathsf K)^{11/2}\mathsf t$ on $\mathfrak A$, and $V\xi=c_\varepsilon V^\#\alpha_s(A)\Omega^\varepsilon_m+O((1+\mathsf K)^{11/2}\mathsf t)$. For $s=-1$, $\alpha_s$ is conjugation by the parity, so $\mathsf C=c_\varepsilon$ times a power of the parity.

**⟨1⟩QED.** Sum ⟨1⟩5 over dyadic bands up to $\mathsf K=\mathsf t^{-2/11}\le m^{2/11}$ and use $\|(1-P_m(\mathsf K))\Delta\|\le\mathsf K^{-3}$. The supplied weight follows by PR114.3 ⟨1⟩4 with $|x_m|\le28\delta$. For the tower, PR108.3 and PR109.1 give the density. By PR109.3 the circuits implement $V^\#_l$ up to one-body error $O(N_l^{-A})$, $A>5$, and a phase per seam. Choose the seam phases of the circuit lift $V^\flat_l$ to agree with those of $V^\#_l$, so $\|V^\flat_l-V^\#_l\|=O(N_l^{1-A})$ and $V^\flat_l\mathsf C_l$ is within $O(N_l^{1-A})$ of $V^\#_l\mathsf C_l$. $\mathsf C_l$ commutes with the energies.

**Meaning.** For this class the factor $X$ of PR109.4 is, on bands and up to the error in (7), a phase per puncture. The shift by one Majorana gives $s_0=-s_\pi$ but exchanges $\mathrm R_\pm$, so it is excluded.

## 7. Interacting towers (conditional)

**Inputs.** [PR113.6](density-repair.md#6-levels-of-the-interacting-chain), conditional on its inputs (A), (B), at $X=1$. It compares the levels of $D_n(h_0+p)$ with those of the quadratic reference $h^\#(p)$, $\mu(h^\#(p))=0$, on three blocks: $\mathrm{NS}_+$, $\mathrm{NS}_-$ and all of R. Write $\chi$ for its exponent $\kappa(1)$, $N_E$ for its cluster bound at $E=\max(4,\mathsf K+3)$, and $r_n=n^{-2}+n^{-\chi/(2N_E)}$.

**Output PR114.9 (conditional on PR113 (A), (B)).** Fix $\mathsf K$ and $p$ with $c_*(p)=0$, and let $\kappa\in(0,1]$ be at most the least gap between distinct limiting levels of $h^\#(p)$ below $\mathsf K+2$ in each block. There are $m_0,c,C$ depending on $\mathsf K,p,\kappa$ such that for $m\ge m_0$ and every puncture-preserving isometry $V$ with $|E|_3\le\delta\le c$ there is a puncture-preserving isometry $V'$ with $\|V'-V\|\le C\delta$, $\|(D_nV'-V'D_m)P_m(\mathsf K)\|\le Cr_n$ and $|D_nV'-V'D_m|_3\le C(\delta+r_n)$. The same holds with $r_n=n^{-2}+n^{-\chi/4}$.

**⟨1⟩1.** In each block the levels of $D_j(h_0+p)$ below $\mathsf K+2$ lie within $Cr_j$ of the limiting levels of $h^\#(p)$, for either choice of $r_j$.

**Proof.** The reference levels below $E$ are within $O(j^{-2})$ of their limits (PR108.1 at $\mu=0$). PR113.6 item 2 matches single levels in order within $Cj^{-\chi/(2N_E)}$ and puts all other levels above $E-\frac12$. For the second rate apply [PR113.5](density-repair.md#5-from-power-sums-to-clusters-of-levels) item 1 with a cluster radius below the separations of distinct limiting values, allowed for large $j$ by PR113.6 item 1, and $\varphi(z)=(\frac14\log z-L_*)^2$ on the cluster with limit $L_*$. The reference sum is $O(j^{-4})$, the actual sum is within $O(j^{-\chi/2})$ of it, and every term is nonnegative. The ground shift costs $O(j^{-\chi/2})$ by PR113.6 ⟨1⟩2.

**⟨1⟩2.** In each puncture PR114.2 item 2 applies with intervals of half-width $Cr_m$ about the limiting values below a cutoff $\mathsf K_*\in(\mathsf K,\mathsf K+1)$ off them.

**Proof.** In each NS parity use its own limiting values. At zero reference mass every R list has both zero-mode choices at one energy, so use the R values in both R parities, whatever the interacting multiplicities. By ⟨1⟩1 the intervals cover the band through $\mathsf K_*$ and are separated from other levels by $\kappa/2$ for large $m$. A value carrying coarse levels in a parity carries fine ones there too, since $\|(1-Q_j)VP_j\|<1$ (PR114.2 ⟨1⟩1) makes $Q_jVP_j$ injective.

**⟨1⟩QED.** Apply PR114.2 item 2 and use $P_m(\mathsf K)\le P_m(\mathsf K_*)$.

This is a band statement, nonlocal and not uniform in $p$ (PR114.4). For fixed $c_*(p)\ne0$, PR113.6 does not apply at unbounded sizes, and moving the density to $h-c_*w_1$ needs a comparison of band projections, which is open.

## 8. Scope

Requirements: (a) tangent to isometries, then isometries, modulo genuine gauge; (b) a physical collar; (c) one density at every size; (d) control in $|\cdot|_3$ with full output. These are not the four analytic tests of PR1.

| Result | Class | (a) | (b) | (c) | (d) |
|---|---|---|---|---|---|
| PR114.1 filter | every tower | up to $2C_1\Omega^{-2}\lvert E\rvert_3^2$, weight on both sides | approximate, only as $\Omega\to\infty$ | unchanged | yes |
| PR114.3 | quadratic, equal speeds, any isometries | yes | **no** | yes | defect in the weight of $h^\#$ only; map distance in either weight |
| PR114.5 | any even word, first order at $h_0$ | up to the defect of $V^0$ | no | yes | fixed input bands |
| PR114.7 (2) | quadratic, $\mu=0$, equal speeds | yes | stretched tails | yes | yes |
| PR114.7 (3) | any Hermitian even word | tangent, exactly | width $(\log N)^{s_0}$ up to $N^{-B}$ | yes | **no** |
| PR114.8 | quadratic, local Gaussian maps | yes | yes | yes | defect in the weight of $h^\#$; map distance in either |
| PR114.9 | interacting, conditional on PR113 (A), (B) | yes | no | yes | $Cr_n$ on fixed input bands, $C(\delta+r_n)$ globally |

Only PR114.8 meets all four for a repair of supplied maps, for its Gaussian class. It is a rigidity theorem, not a homotopy, and its rate $\frac6{11}$ is not optimised. Unequal-speed densities still fail test (III) of PR1 ([PR108.9](refinement-complex.md#6-the-relative-deformation-complex), [PR110.2](ising-wave.md)).

**Failed attempts.** (i) Filtering the local operator $D_n-\iota(D_m)$, $\iota$ the embedding of $V$: its terms are of order $n$ per cell, so the generator is of order $n/\Omega$ per cell. (ii) $\Omega=n^\theta$: the collar vanishes, but no way was found to make the polar part of $R(V)$ local.

**Open.**

- *Conjecture.* Non-Gaussian local maps are rigid up to a finite group: a local near-symmetry of bounded vacuum energy tends to an internal symmetry of the limit. PR114.8 proves this for maps sending Majoranas to Majoranas.
- A lift of (6) to $|\cdot|_3$; second order in the coupling; the state comparison of §7; local maps for an interacting chain; a linear rate in (7); a repair with both defect weights in PR114.3.

**For a general fusion category** one needs a first approximate tower, the finite list of density directions that defects force, uniform separation of low levels, and a classification of local near-symmetries commuting with the energy; §6 gets the last from the linear action on Majoranas, which has no general analogue.

## 9. References and diagnostics

Repository results used: [PR95](refinement-energy.md), [PR97](filter-tradeoff.md), [PR108](refinement-complex.md), [PR109](ising-repair.md), [PR111](ising-quartic.md), [A13](../annulus-cocycle.md), [F7](../ising-punctures.md), [R22](../time-filter.md). The primitive (1) is the standard Fourier solution of $DX-XD'=E$; its bound is proved in PR114.1 ⟨1⟩1, so no external theorem is used.

**Diagnostics.** [`scripts/homotopy_check.py`](../../scripts/homotopy_check.py) (one thread, about one second) tests PR114.1 item 2 on random matrices, (4) on all lists at $n=2,4$ with the sign of $\zeta$, $f$, the residue $\frac{\pi^3}{240}$, the $n^{-2}$ terms of (5), the rates in PR114.5 ⟨1⟩2–3 for random words and PR114.7 ⟨1⟩1. It proves no estimate.
