# Can we bound the energy modes of the actual uniform cup chain?

*18 December 2026. R32. Argument by the GPT-6.3 Astra prover, developed and written up by the GPT-6.3 Astra coordinator. [Review record](reviews/cup-mode-bound.md).*

**Question.** Does a Fourier mode of the symmetric local energy have a bounded full output on every finite energy window? The obstruction in [R21](flux-obstruction.md) concerns higher control and a vanishing first moment. Here we allow a bounded, nonvanishing first moment.

**Idea.** Use reflection in space twice. First vary the strength of one column at a time in a positive transfer matrix. A shared vertical edge gives a bounded correction to the static covariance. Then insert the conserved current at the first nonzero imaginary-time frequency. The continuity equation turns these two estimates into a bound with half a power of energy to spare.

## 1. Two susceptibilities

**Inputs.** Use the uniform cups of [A48 §§2–3](charged-heat.md) under its buffered crossing hypothesis, $\mathcal D>1$, on the direct sum of the $K_{z,N}$ with one copy per simple puncture. Take $N\ge6$ and use [R14 §§1–2](flux.md) at $a=-1$,
$$
  h_j=-U_{2j}-\tfrac12(U_{2j-1}+U_{2j+1}),\qquad q_j=i[h_j,h_{j+1}],
  \qquad S=\sum_j h_j,\qquad D=N(S+\Lambda_N).
$$
Here $-\Lambda_N$ is the common ground reference. The Temperley–Lieb relations in each puncture follow from [G5](alternating.md) on any segment containing the tested bonds and [A2](annulus-lattice.md) for translates. Set $T=N$, $\langle A\rangle=\sum_z d_z\operatorname{Tr}_z(e^{-D} A)/\sum_z d_z\operatorname{Tr}_z e^{-D}$ for block diagonal operators. For $X=h,q$ write $X(p)=\sum_j e^{ipj}(X_j-\langle X_j\rangle)$, $p=2\pi m/N$. Set $u=4\sin^2(p/2)$ and $\nu_n=2\pi n/T$. Define
$$
   \chi_X(p,n)=\frac{1}{2N}\sum_{\epsilon=\pm1}\int_0^T
   \cos(\nu_n t)\langle e^{tS} X(-\epsilon p)e^{-tS} X(\epsilon p)\rangle\,dt ,
   \qquad
   c_X(r,n)=N^{-1}\sum_{p} e^{-ipr}\chi_X(p,n),
$$
summing over the $N$ momenta once. Constants below are independent of $N,m$ unless indicated.

**Output R32.1.** With $F(p)=N^{-1}\langle[h(-p),[S,h(p)]]\rangle$,
$$
\begin{split}
       0\le\chi_h(p,0)&\le C(N^{-2}+u),\qquad
       0\le\chi_q(p,1)\le C u,\\
       0\le F(p)&\le C u(N^{-2}+u).
\end{split}                                                           \tag{1}
$$

**⟨1⟩1.** $\chi_X(p,n)\ge0$ decreases with $|n|$, and
$$
               F(p)=u\chi_q(p,0)
                   =u\chi_q(p,n)+\nu_n^2\chi_h(p,n).                  \tag{2}
$$

> **⟨2⟩1.** In an orthonormal energy basis in each puncture put $\Delta=S_b-S_a$ for the eigenvalue difference, and $w_a=d_z e^{-D_a}/\sum_y d_y\operatorname{Tr}_y e^{-D}$. The weight on $|X(p)_{ba}|^2$ before averaging over the two signs and dividing by $N$ is
> $$
>             (w_a-w_b)\Delta/(\Delta^2+\nu_n^2)
> $$
> for $\Delta\ne0$, and $T w_a\mathbf1_{\{n=0\}}$ otherwise.
>
> **Proof.** Integrate $w_a e^{-t\Delta}\cos(\nu_n t)$ and use $w_b=w_a e^{-T\Delta}$ within each block. This gives positivity and monotonicity.
>
> **⟨2⟩2.** The corresponding weight in $F$ for $h$ is $(w_a-w_b)\Delta$. Also $\Delta^2|h(p)_{ba}|^2=u|q(p)_{ba}|^2$.
>
> **Proof.** Expand the double commutator and interchange $a,b$ in the second term. This is even in $p$ by adjoints. The second assertion follows from $[S,h(p)]=-i(e^{ip}-1)q(p)$ by R14.
>
> **⟨2⟩QED.** Insert the two identities into each summand, including the zero differences.

**⟨1⟩2.** $F(p)=u f_N(u)$ with $|f_N|+|f_N'|\le C$ on $[0,4]$.

**Proof.** The double commutator per cell has only boundedly many relative positions by nearest-neighbour locality and has uniformly bounded coefficients by the local norms. Take its even part in $p$. Each $\cos(rp)$ for these fixed offsets is a fixed polynomial in $1-u/2$. The value at zero is zero. Divide that polynomial by $u$.

**⟨1⟩3.** For $r\ne0$, $c_h(r,0)\ge-C\mathbf1_{\{r=\pm1\}}$.

> **⟨2⟩1.** On the turned unit space of [A52.2](turned-ring.md) take $M\ge3$ rows, $\epsilon=T/M$, $x=\epsilon/d$ and
> $$
>   W(t)=\prod_{\ell=1}^M(P_\ell+xt1),\qquad
>   B(t)= W(t)^{1/2}(\eta\eta^*+\epsilon dt1)^{\otimes M}W(t)^{1/2}.
> $$
> Use $P=\mu^*\mu$ and $\eta$ as in A52.2. For $Z(\mathbf t)=\operatorname{Tr}\prod_{j=1}^N B(t_j)$, the mixed derivative $\partial_j\partial_k\log Z$ at all $t_i=1$ is nonnegative for $j\ne k$.
>
> **Proof.** At that point $B=B(1)$ is strictly positive and the identical first derivatives are self-adjoint. In the two differentiated slots insert $C=B'(1)-(\partial_j\log Z)B$. The mixed log derivative is then $\operatorname{Tr}(C B^{r-1} C B^{N-r-1})/Z$ with $r=k-j$ taken in $1,\ldots,N-1$. The numerator is a Hilbert–Schmidt norm squared. The log uses a local branch at a positive number.
>
> **⟨2⟩2.** Turn back. Up to the constant $1/\mathcal D$, $Z$ is the $d_z$-weighted sum of original traces. On a horizontal link $j$ the row factor is $1+\epsilon t_j U_{2j}$. At a cell between links with parameters $s,t$ the vertical factor is $a\eta\eta^*+b1$, where
> $$
>             a=x\sqrt{st},\qquad b=\sqrt{(1+xs)(1+xt)}-a .
> $$
>
> **Proof.** Apply [A60.1 (1)](cup-pressure.md) to the diagram, using A52.2 steps 1–2. The two adjacent halves of $W$ commute since the projections $P_\ell$ commute. On each edge their product has eigenvalues $a$ on $1-P_\ell$ and $a+b$ on $P_\ell$, so it is $a1+bP_\ell$. The absent link gives the pair of leaves and the present link the identity in the original vertical reading. This gives the displayed factor. The other links are unchanged apart from $t_j$.
>
> **⟨2⟩3.** At fixed $N$, one original row is $1+\epsilon L(\mathbf t)+O_N(\epsilon^2)$ including all derivatives up to order two at $\mathbf1$, where
> $$
>   L(\mathbf1)=-S,\qquad \partial_j L(\mathbf1)=-h_j,\qquad
>   \partial_j\partial_k L(\mathbf1)=
>   \begin{cases}
>    (\eta\eta^*-1)/(4d)&\text{on the shared cell if adjacent},\\
>    0&\text{if distinct and nonadjacent}.
>   \end{cases}
> $$
>
> **Proof.** At $s=t=1$, $\partial_t a=x/2$, $\partial_t b=0$, $\partial_s\partial_t a=x/4$ and $\partial_s\partial_t b=-x/(4(1+x))$. Use $U_{2j-1}=\eta\eta^*/d$ and expand the row product.
>
> **⟨2⟩4.** For distinct $j,k$, the limit of $T^{-1}\partial_j\partial_k\log Z$ is $c_h(k-j,0)+\langle\partial_j\partial_k L(\mathbf1)\rangle$.
>
> **Proof.** Multiply the $M$ rows in the finite-dimensional algebra of Taylor polynomials at $\mathbf1$ truncated after degree two. Telescoping against the exponential gives an $O_N(M\epsilon^2)$ error, since the partial product norms are bounded at fixed $N,T$. Thus values and both derivatives converge to those for $e^{TL(\mathbf t)}$ in the original reading. Differentiate the exponential by integrating a single insertion over its time interval, as follows also by its power series. Cyclicity makes the first log derivative $T\langle\partial_j L\rangle$. Differentiating again and dividing by $T$ gives the integrated centred correlation plus the mixed insertion. Translation invariance and interchange of the two insertions by $t\mapsto T-t$ identify that correlation with $c_h(k-j,0)$.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 and the uniform local bound on the shared-cell term. The row limit has been taken at fixed size.

**⟨1⟩4.** $c_q(r,1)\ge0$ for $3\le r\le N-3$.

> **⟨2⟩1.** The three-cell coupon for the centred current is invariant under the reflected adjoint of A52.2.
>
> **Proof.** The internal $U_o$ and two-cell $U_e$ are reflection invariant by the cyclic cups and vertices of [A47.1](torus-words.md). Thus reversal of three cells swaps the two symmetric energies. The map $A\mapsto(A^*)^\vee$ is conjugate linear and multiplicative. Swapping the two energies and conjugating $i$ preserve $i[h_j,h_{j+1}]$. The centering is real.
>
> **⟨2⟩2.** On the undisturbed $M$-row grid let $R$ be the positive turned unit transfer of A52.2. Let $B_\ell$ be the turned strip of three columns with this coupon at row cut $\ell$, $0\le\ell<M$. With $B_*=\sum_\ell e^{2\pi i\ell/M} B_\ell$,
> $$
>      \operatorname{Tr}(B_*^* R^{r-3} B_* R^{N-r-3})\ge0 .
> $$
>
> **Proof.** The powers are positive. Split them in halves to obtain a squared Hilbert–Schmidt norm. The adjoint strip puts the same coupon at the same row cut by A52.2 step 3 and ⟨2⟩1. One may use the same turned seam between insertion heights, since the transverse seam can pass inside a row layer away from all row cuts. The turned unit has trivial full winding.
>
> **⟨2⟩3.** Average this expression for the two frequency signs and the two orders of the strips, divide by the empty turned trace and multiply by $T/M^2$. The result tends to $c_q(r,1)$ at fixed $N$.
>
> **Proof.** By A52.1 and A60.1 the expansion is the normalised dimension-weighted two-insertion sum in original time with cosine of the row difference. The two orders average $r,-r$. Cyclicity reduces the double sum to a sum over one time difference with weight $T/M$. At fixed $N$ the original row powers through any $l\le M$ differ from $e^{-l\epsilon S}$ by $O_N(M\epsilon^2)$ uniformly, by the same telescoping estimate as in step 3. Take the Riemann sum. The two coupons commute on a coincident row since their cells are disjoint.
>
> **⟨2⟩QED.** Take the limit of the nonnegative averages.

**⟨1⟩5.** The first two estimates of (1) hold.

**Proof.** $\chi_h(0,0)=\operatorname{Var}(S)=O(N^{-2})$ by A48.2, since $T/N=1$ and the normalised second moment of $D$ is bounded using the heat trace at $1/2$ and the unit ground. Also $\chi_q(0,1)=0$ by conservation in R14. At nonzero momentum $\chi_q(p,1)\le\chi_q(p,0)=f_N(u)\le C$ by steps 1–2. Thus every Fourier coefficient at this frequency is bounded. In each difference $\chi_X(p,n)-\chi_X(0,n)=\sum_r c_X(r,n)(\cos(pr)-1)$ drop the nonpositive contributions using steps 3–4. The remaining nonzero offsets have distance at most two and negative parts bounded by a constant. Use $1-\cos(pr)\le r^2 u/2$ for the short representatives.

**⟨1⟩QED.** In (2) take $p=2\pi/N$ and $n=1$. Here $\nu_1^2/u$ is bounded. Steps 1 and 5 give $f_N(u)\le C/N^2$ at this $u$. Step 2 then gives $f_N(u)\le C(N^{-2}+u)$ at every nonzero momentum. Apply (2), including $p=0$.

## 2. Full energy outputs and the current

**Inputs.** Use §1 with $\Pi_K=\mathbf1_{[0,K]}(D)$, $K$ fixed. Use ground subtraction in the energy and **no subtraction** in the current,
$$
        E_m=N\left(\sum_j e^{ipj}h_j+\delta_{m,0}\Lambda_N1\right),
             \qquad J_m=N\sum_j e^{ipj}q_j .
$$

**Output R32.2.** Uniformly in $N\ge6$, $m\in\mathbb Z$,
$$
   \|(1+D)^{1/2} E_m\Pi_K\|\le C_K(1+|m|)^2,\qquad
   \|(1+D)^{-1/2} J_m\Pi_K\|\le C_K(1+|m|).                            \tag{3}
$$
In the energy definition the subtraction is taken only at the actual integer zero. Along any ordered heat extraction a further extraction gives full norm limits of each energy mode on the finite energy span, simultaneously for all fixed modes. The current zero mode also has such limits.

**⟨1⟩1.** For an energy eigeninput $a$ with $D_a\le K$ and $p\ne0$ modulo $2\pi$,
$$
       \sum_b\frac{|X(p)_{ba}|^2}{1+|D_b-D_a|}\le C_K\chi_X(p,0),
               \qquad
       \sum_{|D_b-D_a|\ge1}|D_b-D_a|\,|h(p)_{ba}|^2\le C_K N^2 F(p).
$$

**Proof.** Take the positive sign of the momentum in §1 step 1. Writing $y=D_b-D_a$, the first weight after division by $N$ is $w_a(1-e^{-y})/y$ with continuous value at zero. The second after multiplication by $N^2$ is $w_a(1-e^{-y})y$. The weights dominate constant multiples of the claimed ones on the indicated ranges since $w_a$ is bounded below by A48.2 on this window.

**⟨1⟩2.** Equation (3) holds for these momenta.

**Proof.** On nonzero momenta the centering drops out. For energy, combine step 1 at $|y|<1$ and $|y|\ge1$ with $1+D_b\le 1+K+|y|$. The squared norm is bounded by $C_K(N^2\chi_h(p,0)+N^4F(p))$. For the current use $1+|y|\le(1+K)(1+D_b)$ and $\chi_q(p,0)=F(p)/u$. Apply (1) and $N^2u\le4\pi^2m^2$. Pass from eigeninputs to the whole window by its bounded rank from A48.2.

**⟨1⟩3.** $\|J_0\Pi_K\|\le C_K$.

**Proof.** Expand the adjacent brackets, using $[h_j,h_{j+1}]=-i q_j$, to get
$$
                  [E_m,E_n]=i N(e^{2\pi i m/N}-e^{2\pi i n/N})J_{m+n}.
                                                                         \tag{4}
$$
Compress at $m=1,n=-1$. The left side is bounded by step 2 on both inputs using $E_m^*=E_{-m}$. The coefficient is bounded away from zero. By R14 the current zero mode commutes with $D$, so its compression is its full action on this window.

**⟨1⟩QED.** Use $E_0=D$ and step 3. At nonzero multiples of $N$, $J_m=J_0$ and $E_m=D-N\Lambda_N1$, with $N|\Lambda_N|=O(N^2)$ by locality. This gives (3) including aliases. For each fixed energy mode the tail past output energy $L$ on the window has norm at most $C_K(1+|m|)^2/\sqrt{1+L}$. Use the bounded ranks and converging ordered coordinates of A48.3, extracting matrix entries on a countable diagonal. The tail bound gives full norms, and step 3 gives the same conclusion for $J_0$ by conservation.

**Scope.** The current estimate at nonzero momentum has the inverse square-root weight. There is no full norm limit asserted for that instantaneous current. The energy estimate allows a nonvanishing first moment in a tail escaping to infinite scaled energy. It does not impose a wave equation or determine the first harmonic on the vacuum.
