# What can a small product defect hide?

*17 December 2026. L88, by GPT-6.3 Astra. [Reviewed by GPT-6.2 Sol](reviews/filter-defect.md).*

**Question.** When can we discard the part of a product lost under projection? Two tests matter beyond the fixed words in [L79 §1](positive-lifts.md). How many projections intervene? Does a growing derivative act on the error?

**Context.** The filter composition rule below is the operator version of the stress identity in [Germano, (29)–(33), pp. 329–330](https://gibbs.science/les/handouts/germano_1992.pdf#page=6). For the fluid sign convention see [Eyink and Aluie, (3)–(5), pp. 4–5](https://arxiv.org/pdf/0909.2386#page=4). Both arguments below are self-contained.

## 1. Loss through successive projections

**Inputs.** Let $T_j:A_{j-1}\to A_j$ for $1\le j\le m$ be unital positive complex-linear maps of unital $C^*$-algebras satisfying $T_j(a)^*T_j(a)\le T_j(a^*a)$. Take $a,b\in A_0$ and a state $\omega$ on $A_m$. Write $a_0=a$, $a_j=T_j(a_{j-1})$, and likewise for $b$. Put $T=T_m\cdots T_1$, $S_j=T_m\cdots T_{j+1}$ with $S_m=1$ the identity map, and
$$D_F(a,b)=F(a^*b)-F(a)^*F(b).$$

**Output L88.1.** With $d_\omega(a)=\omega(D_T(a,a))$,
$$
 D_T(a,b)=\sum_{j=1}^m S_j D_{T_j}(a_{j-1},b_{j-1}),\qquad
 |\omega(D_T(a,b))|^2\le d_\omega(a)d_\omega(b).                        \tag{1}
$$
Each diagonal contribution is nonnegative. For isometric compressions and a vector state these contributions are squared leakage norms. Even uniformly small individual contributions need not give a small total as $m$ grows.

**⟨1⟩1.** The $j$th summand is $S_{j-1}(a_{j-1}^*b_{j-1})-S_j(a_j^*b_j)$, where $S_0=T$.

**Proof.** Expand the defect and use $S_jT_j=S_{j-1}$. Summing cancels every intermediate term in its original order.

**⟨1⟩2.** The scalar form $\omega(D_T(a,b))$ is positive semidefinite.

**Proof.** By the input inequality each diagonal term before transport is positive. Both $S_j$ and $\omega$ preserve positivity. The form is sesquilinear, so scalar Cauchy–Schwarz gives (1). For the ordinary product $ab$ insert $a^*$ in the first slot.

**⟨1⟩3.** For $T_j(x)=V_j^*xV_j$ with isometries $V_j:H_j\to H_{j-1}$, the $j$th diagonal contribution in a unit vector $\xi\in H_m$ equals
$$\|(1-V_jV_j^*)a_{j-1}V_j\cdots V_m\xi\|^2.$$

**Proof.** The single-step defect is $V_j^*a_{j-1}^*(1-V_jV_j^*)a_{j-1}V_j$. The remaining compression tests it on $V_{j+1}\cdots V_m\xi$.

**⟨1⟩4.** A chain of two-point averages has contributions at most $2/m$ and total tending to $1-e^{-2}$.

**Proof.** On $\mathbb C^2$ take $a=(1,-1)$ and each map to average the identity and the transposition with respective weights $1-1/(2m)$ and $1/(2m)$. Scalar variance gives the input inequality at both coordinates. Each map fixes constants and multiplies $a$ by $\lambda=1-1/m$. Thus each contribution is the constant $\lambda^{2(j-1)}(1-\lambda^2)$ and the sum is $1-\lambda^{2m}$.

**⟨1⟩QED.** Steps 1–2 give the exact sum and its state bound. Steps 3–4 identify the loss and disprove a bound tending to zero from the largest summand alone.

**Scope.** The maps in (1) run in the compression direction. A homomorphic observable refinement has zero defect identically. The Schwarz inequality on complex inputs is an explicit hypothesis here. The real one-observable test in L79 has different hypotheses.

## 2. A snapshot does not determine the direction of energy transfer

**Inputs.** Use the three-torus of period $2\pi$ with normalised spatial average $\langle\cdot\rangle$. For an integer $r\ge1$ let $F_r$ have Fourier multiplier $\prod_{j=1}^3(1-|k_j|/(2r))_+$. Write
$$
 \bar u=F_ru,\qquad \tau_{ij}=F_r(u_i u_j)-\bar u_i\bar u_j,\qquad
 \Pi=-\sum_{i,j}(\partial_j\bar u_i)\tau_{ij}.
$$
The data available to a deterministic predictor are $r$, the entire filtered velocity, the pointwise component squares $u_i^2$ and all Fourier mode energies $|\widehat u(k)|^2/2$ at time zero.

**Output L88.2.** At every $r$ two smooth unforced incompressible Euler solutions give identical data but opposite mean transfers $\langle\Pi\rangle=\pm1/16$. The sharp worst absolute error on this pair is $1/16$. At time zero the velocities are uniformly Hölder of exponent $1/3$ and $\|\tau\|_\infty=O(r^{-2/3})$. The signed mean transfer integrated over any time interval is $O(r^{-2/3})$, uniformly in the interval.

**⟨1⟩1.** The following are smooth solutions for all real times with constant pressure. Set $s=\pm1$, $A=r^{-1/3}$, $X=rx$, $Y=4ry$, $b=(1,-1/4,0)$, $e_z=(0,0,1)$, $\phi=sArt\cos(X+Y)$ and
$$
 u_s=A\big\{s b\cos(X+Y)+e_z[\sin(X-\phi)+\cos(Y+\phi)]\big\}.          \tag{2}
$$

**Proof.** The horizontal shear is divergence-free since $b\cdot\nabla(X+Y)=0$, and nothing depends on $z$. Along $\partial_t+u_s\cdot\nabla$, the derivatives of $X,Y,\phi$ are respectively $sAr\cos(X+Y)$, its negative and $sAr\cos(X+Y)$. Thus all three phases in (2) are transported unchanged.

**⟨1⟩2.** The two inputs agree at time zero and $\bar u_s=A e_z\sin X/2$.

**Proof.** Only the two horizontal components change sign, so both the component squares and the squared Fourier amplitudes agree. The multiplier kills the $Y$ and $X+Y$ modes and multiplies the $X$ mode by $1/2$.

**⟨1⟩3.** At time zero $\tau_{zx}=s A^2\cos X/4$ and $\Pi_s=-s\cos^2 X/8$.

**Proof.** Here $\bar u_x=0$. In $(\sin X+\cos Y)\cos(X+Y)$ the only term below the cutoff is $\cos X/2$, which the filter halves. The only nonzero resolved derivative is $\partial_x\bar u_z=Ar\cos X/2$. Multiply and use $rA^3=1$.

**⟨1⟩4.** The sharp error follows at each $r$.

**Proof.** Averaging Step 3 gives $-s/16$. Any common prediction has distance at least $1/16$ from one of these numbers. Zero attains that bound on the pair.

**⟨1⟩5.** The velocity increments at time zero are bounded by $C|h|^{1/3}$ and the stress is $O(A^2)$ at all times, with absolute constants.

**Proof.** At time zero the increment over $h$ is bounded by $CA\min(1,r|h|)$ by (2). Use $\min(1,q)\le q^{1/3}$. The one-coordinate convolution kernel is $(2r)^{-1}|\sum_{\ell=0}^{2r-1}e^{i\ell x}|^2$ by expanding the square. Each kernel is nonnegative of integral one in normalised measure. Their product therefore preserves constants and contracts the supremum norm. Apply this to (2) and the component products.

**⟨1⟩6.** The signed transfer on any time interval equals the drop of resolved energy.

**Proof.** Apply $F_r$ to the divergence form of Euler. It commutes with derivatives. Multiply the result by $\bar u$ and integrate by parts on the torus. The resolved convection averages to zero by incompressibility and the pressure is constant. The stress gives
$$\frac{d}{dt}\langle|\bar u|^2/2\rangle
 =\sum_{i,j}\langle(\partial_j\bar u_i)\tau_{ij}\rangle=-\langle\Pi\rangle.$$
Each endpoint energy is bounded by $CA^2$ by (2) and Step 5.

**⟨1⟩QED.** Steps 1–4 give the indistinguishable snapshots and the prediction bound. Steps 5–6 give the uniform estimates.

**Scope and diagnostic.** The missing datum is a signed cross-correlation with the shear. A gradient of size $r^{2/3}$ compensates the small stress. This example varies the smooth solutions with the filter scale. It gives no persistent cascade or anomalous dissipation for one flow, and does not address predictors with a history, additional phase information or a different filter. [Finite checks](../tests/test_filter_defect.py) compare both sides of the energy balance at time zero.
