# Which coefficients must be tuned for a quadratic Ising density to pass all four PR1 tests, and can a finite measurement bound them?

*20 December 2026. PR110, by GPT-6.2 Sol. Section 5 and the step divisions adopted from the referee are by Opus 5.5. [Review](../reviews/reconstruction/ising-wave.md).*

**Short answer.** Near the solved density, tune the mass, the speed difference and one real coefficient of the local density. A lattice divergence changes the last coefficient while preserving every ring energy. If the scaled mass is bounded, the first two harmonics of each sign at one size $n$ bound all three coefficients in their respective scaled units, up to $O(n^{-1})$. A joint gap at that size bounds the scaled mass, so one ring already locates a nearby passing density. The full PR1 conclusion uses the preparation result [PR109](ising-repair.md).

## 1. The two-momentum symbol

**Inputs.** Use the operator-norm ball in the real space $\mathcal P_k$, $k\ge2$, of [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring), its four punctures and its mass $\mu$. A cell contains four Majoranas. Take $h_0$ from [PR95 (11)](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width) with $r_0=1$, and use the even-size schedule and the common unit subtraction of [PR1 §1](principle.md#1-the-underlying-data). Write $h=-\frac i2\sum_{a,b=0}^{k-1}\sum_{s,t=0}^3(c_{ab})_{st}\gamma_{4a+s}\gamma_{4b+t}$ with $c_{ba}=-c_{ab}^{\mathsf T}$ real. Define
$$
 t_h(\kappa,\kappa')=-2i\sum_{a,b=0}^{k-1} c_{ab} e^{i(b\kappa'-a\kappa)}.
$$

**Output PR110.1.** There is an analytic real coefficient $b(h)$ on a ball about $h_0$. On $\mu=0$, in fixed chiral phases, the matrix of $t_h$ between the two low lines has linear part
$$
 \frac{\kappa+\kappa'}2
 \begin{pmatrix}v_+&0\\0&-v_-\end{pmatrix}
 +b(h)(\kappa-\kappa')J,
 \qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.                 \tag{1}
$$
The error is at most $C(|\kappa|+|\kappa'|)^2$ in a fixed neighbourhood of zero, uniformly in the ball. Here $v_\pm=w\pm a$ of PR108.8. The tuple $(\mu,v_+-v_-,b)$ vanishes at $h_0$ and has independent differentials. If $w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$, then $w_3=w_1\otimes1-1\otimes w_1$ changes $b$ with derivative $-2$ at $h_0$ while preserving the cyclic energy in every puncture.

**⟨1⟩1.** The symbol has the symmetries $t_h(\kappa,\kappa')^*=t_h(\kappa',\kappa)$ and $t_h(-\kappa,-\kappa')=-\overline{t_h(\kappa,\kappa')}$, and $t_h(\kappa,\kappa)=T_h(\kappa)$.

**Proof.** Substitute the real block identities in the defining sum and use the definition of $T_h$ in PR108.1. Thus the first jet is $T_h(0)+\kappa R_h+\kappa'R_h^{\mathsf T}$ with $R_h=-2\sum_{a,b}a c_{ab}$ real.

**⟨1⟩2.** There is an analytic orthonormal low frame $U_h(\kappa):\mathbb C^2\to\mathbb C^4$ near zero, with $U_h(0)$ real and the image of $U_h'(0)$ in the high plane. Its restricted symbol is
$$
 U_h(\kappa)^*t_h(\kappa,\kappa')U_h(\kappa')
 = i d(h)J + \frac{\kappa+\kappa'}2 B_h + b(h)(\kappa-\kappa')J
       + O((|\kappa|+|\kappa'|)^2),                              \tag{2}
$$
where $|d(h)|=|\mu(h)|$ and $B_h=\operatorname{diag}(a+\widetilde w,a-\widetilde w)$ with $\widetilde w$ real analytic and positive near one.

> **⟨2⟩1.** The low Riesz projection $P_h$ of PR108.1 step ⟨1⟩2 has real range at zero, and the compressed $T'_h(0)$ has two simple real slopes.
>
> **Proof.** The reality identity of ⟨1⟩1 makes the two-dimensional cluster conjugation invariant at zero and the derivative real symmetric. At $h_0$ the two real unit eigenvectors of the compression are $e_+=(1,1,1,1)^{\mathsf T}/2$ and $e_-=(1,-1,1,-1)^{\mathsf T}/2$ with slopes $+1,-1$. Indeed the corresponding folded strand waves $e^{i\kappa s/4} e_{\pm,s}$ have energies $\pm4\sin(\kappa/4)$ by [F7.1 step ⟨1⟩1](../ising-punctures.md#1-the-dictionary-on-the-four-components). Take the real normalised projections of $e_\pm$ onto the continued simple lines as the columns of $U_h(0)$.
>
> **⟨2⟩2.** The frame and the coefficients of (2) are analytic on a uniform neighbourhood and the linear coefficient on the diagonal has trace $2a$.
>
> **Proof.** Set $U_h(\kappa)=P_h(\kappa)U_h(0)(U_h(0)^*P_h(\kappa)U_h(0))^{-1/2}$ for real $\kappa$. Differentiating $P^2=P$ shows that the frame derivative at zero has image orthogonal to the low plane. As $T_h(0)$ preserves both planes, these frame derivatives do not contribute to (2). The symmetric part of $U_h(0)^* R_h U_h(0)$ is $B_h/2$, and the antisymmetric part is $b(h)J$ by dimension two. The trace derivative of the restricted $T_h$ is $2a$ by PR108.1 step ⟨1⟩2. Its value at zero is imaginary skew with eigenvalues $\pm|\mu|$ by PR108.1 (1). Bounds on second derivatives follow by compactness in a smaller ball and angle interval.
>
> **⟨2⟩QED.** The frame from ⟨2⟩2 and the eigenvectors from ⟨2⟩1 give (2).

**⟨1⟩3.** Equation (1) holds in genuine chiral eigenvectors at $\mu=0$.

**Proof.** In (2) on the diagonal divide by $\kappa$ and extend through zero. The result is analytic, equals $B_h$ at zero and has simple eigenvalues. The corresponding unit eigenvectors are the coordinate vectors in the frame at zero and differ from them by $O(|\kappa|)$. Normalised projections of the coordinate vectors give phases satisfying $u_\sigma(-\kappa)=\overline{u_\sigma(\kappa)}$, by the reality of $T_h$ and the conjugation symmetry of the frame. The eigenvector change affects only the quadratic error since the constant term vanishes. The slopes equal $v_+,-v_-$ by PR108.1 (3) at $\mu=0$. The off-diagonal term has just one real degree of freedom.

**⟨1⟩4.** The coefficient $b(h_0)$ is zero, and $w_3$ leaves $T_h$ unchanged and has $d b_{h_0}(w_3)=-2$.

**Proof.** The antisymmetric first jet in (2) is the low compression of $(R_h-R_h^{\mathsf T})/2=-\sum_{a,b}(a+b)c_{ab}$. A bond $(x,x+1)$ has upper-right entry $-(-1)^x/2$ in the basis $e_+,e_-$ before the factor $-(a+b)$. In PR95 (11) the $x=1,2$ bonds have $a+b=0$. The $x=3,4,5$ bonds contribute $1/2,-1,1/2$ to the sum before its overall minus sign. Translating a local word by one cell multiplies its symbol by $e^{i(\kappa'-\kappa)}$. Thus a divergence multiplies the shorter symbol by $1-e^{i(\kappa'-\kappa)}$ and has zero diagonal for all momenta, the telescoping of PR108.6 step ⟨1⟩1 on both signed seams. For $w_1$, $e_+^*t_{w_1}(0,0)e_-=2i$. The factor $i(\kappa-\kappa')$ gives $-2$. The frame depends only on $T_h$, so a divergence changes $b$ affinely with slope given by the same compression in the frame of $h$.

**⟨1⟩QED.** By PR108.8–9, $d\mu(w_1)=2$, $d\mu(p_2)=0$ and $d(v_+-v_-)(p_2)=4$ for $p_2=-i\sum_{s=0}^3\gamma_s\gamma_{s+2}$. The differentials of $\mu$ and $v_+-v_-$ vanish on $w_3$, since $T_{w_3}=0$. With ⟨1⟩4 the differential of $(\mu,v_+-v_-,b)$ on the columns $w_1,p_2,w_3$ is triangular with diagonal $2,4,-2$. The reference slopes and ⟨1⟩4 give the required zeros.

## 2. Energy modes and the wave test

**Inputs.** Keep §1 on $\mu=0$. Let $P_n(K)$, $E_{m,n}$ and $\Omega_n$ be those in [PR1 §§1–2](principle.md#2-a-criterion-for-any-unitary-input). Use the two signed Fourier grids and the Fock description in PR108.1 items 2–4 and F7.1. Here $a_0,t_0>0$ are the heat times, and $v>0$ is a candidate frequency per harmonic.

**Output PR110.2.** Test (II) holds with one constant for $K\ge1$, all integer harmonics and all four punctures. Test (III) holds precisely when $v_+=v_-$ and $b=0$, with $v=2\pi v_+$. At those values the damped wave residual at each fixed $m\ne0$ and the damped first harmonics are $O_{m,a_0,t_0}(n^{-1})$. At either second harmonic $2\sigma$ the damped norm tends to $\pi v_\sigma e^{-4\pi a_0 v_\sigma}$. This last assertion assumes $b=0$ and allows unequal speeds.

**⟨1⟩1.** The scaled one-body commutator of a harmonic has block $n\,t_h(\kappa,\kappa')$ when $\kappa-\kappa'=2\pi m/n$ modulo $2\pi$ and is zero otherwise. For distinct normalised creator waves $f_p,f_r$ with cell offsets $p,r$, the vacuum pair coefficient is $n u_p^*t_h(\kappa_p,-\kappa_r)\bar u_r$ if $p+r\equiv m\pmod n$, where $u_p,u_r$ are their internal unit vectors.

**Proof.** For $\gamma(f)=\sum_x f_x\gamma_x$, the CAR give $[h,\gamma(f)]=\gamma(-2i c f)$ on the local support. Insert the normalised signed Fourier waves $n^{-1/2}e^{i\kappa j}u$ into the translated matrices. The $j$ sum gives the momentum constraint, and the factor $n$ comes from PR1. The subtraction is scalar. For a creator $c_p=\gamma(f_p)/\sqrt2$, use $[c_p c_r,c_r^*]=c_p$, with order $p,r$ for the coefficient. Let $C$ be the one-body commutator matrix. Normal ordering on each full seam gives a scalar and the coefficients $\langle f_p,C\bar f_r\rangle$ of $c_pc_r$, $\langle f_p,Cf_r\rangle$ of $c_pc_r^*$ and $\langle\bar f_p,Cf_r\rangle$ of $c_p^*c_r^*$, with the two pair sums over unordered pairs. Their momentum constraints are $p+r\equiv m$, $p-r\equiv m$ and $-p-r\equiv m$ modulo $n$. On the R zero plane at $\mu=0$ use the creator $c_0=\gamma(u)/\sqrt2$ with $u=(f_++if_-)/\sqrt2$, where $f_\pm$ are the real unit waves at $\kappa=0$ along the two columns of $U_h(0)$. Then $u^{\mathsf T}u=0$, so this is one fermion mode, and both $u$ and $\bar u$ have momentum zero.

**⟨1⟩2.** Test (II) holds.

> **⟨2⟩1.** At $m=0$ or $m\equiv0\pmod n$ the claim holds, and it also holds whenever $K\ge c_0 n$ for any fixed $c_0>0$.
>
> **Proof.** At zero the compressed norm of $D_n$ is at most $K$. At other aliases $|m|\ge n$. For all nonzero $m$ use $\|E_{m,n}\|\le n^2\|h\|$ from PR1.
>
> **⟨2⟩2.** One can fix $c_0>0$ so that for $K<c_0n$ and large $n$ every leg of a monomial surviving the two cutoffs lies in the low patch with $|p|\le CK$ or in the R zero plane.
>
> **Proof.** PR108.1 gives nonnegative seam bottoms eventually, high costs $\ge c n$, and low costs $\ge c|p|$. Choose $c_0$ small enough for (2) on the low patch in §1. Compress the normally ordered quadratic of ⟨1⟩1. Monomials with a leg of larger cost vanish, since an annihilator must find its input occupied and a creator must find its output occupied.
>
> **⟨2⟩3.** The scalar term is zero at a nonalias.
>
> **Proof.** Its contractions pair equal one-body momentum indices of the translation-invariant covariance, including on the zero plane.
>
> **⟨2⟩4.** For $K<c_0n$ and $m$ nonalias there are $O(1+K)$ active matrix entries, each at most $C(1+K)$.
>
> **Proof.** By ⟨2⟩2 there are $O(1+K)$ possible row momenta. At fixed harmonic a row momentum determines the column modulo $2\pi$, and the internal dimension is bounded. Equation (2) at $d=0$ bounds each scaled entry of the three kinds in ⟨1⟩1 by $C(1+K)$.
>
> **⟨2⟩QED.** Each normally ordered monomial in normalised creators and annihilators has norm at most one. By ⟨2⟩3 there is no scalar. Sum ⟨2⟩4 and apply ⟨2⟩1 in its cases. This gives $C(1+K)^2$ at nonaliases. For the finitely many smaller sizes $n\ge2k$ excluded by the seam-bottom estimate, enlarge $C$ using the full norm bound of ⟨2⟩1.

**⟨1⟩3.** For fixed $m\ne0$, high vacuum pairs cost at least $c n$ and have total damped norm at most $C n^{3/2}e^{-a_0 c n}$.

**Proof.** Only pairs are created from the NS vacuum by ⟨1⟩1. Call a pair high if either leg is outside the low plane or outside a fixed low angle patch of radius less than $1/2$. PR108.1 gives the energy lower bound. There are at most $C n$ pairs by the momentum constraint and each coefficient is at most $Cn$ by the defining sum for $t_h$. Pair states are orthogonal. The same estimate, times two, applies to the wave residual.

**⟨1⟩4.** For low vacuum pairs one has $p+r=m$ for all large $n$. The same-branch coefficient and energy, for $\operatorname{sgn}p=\operatorname{sgn}r=\sigma$, are
$$
       \sigma\pi v_\sigma(p-r)+O_m(n^{-1}),\qquad
       2\pi v_\sigma |m|+O_m(n^{-2}).                          \tag{3}
$$
For an opposite-branch pair ordered with $p>0>r$, the coefficient is $2\pi m b+O((|p|+|r|)^2/n)$ and the energy is at least $c(|p|+|r|)$.

**Proof.** The low patch excludes aliases for fixed $m$ eventually. Positive low modes use the $+$ line at positive $p$ and the $-$ line at negative $p$ by (1). At $-\kappa_r$ the conjugate of the creator lies on the same analytic line by §1 step ⟨1⟩3. Insert (1) in the pair coefficient from ⟨1⟩1. For the same branch $|p|+|r|=|m|$ gives bounded offsets and then (3) from PR108.1 (3). For opposite branches use the off-diagonal part of (1) and PR108.1 (2). Each unordered pair is counted once in a chosen order.

**⟨1⟩5.** The first harmonics detect $b$, and at $b=0$ the two second harmonics detect the two speeds separately.

**Proof.** At $m=\sigma$ use the mixed pair of offsets $\sigma 3/2,-\sigma/2$. Its coefficient has modulus $2\pi|b|+O(n^{-1})$ and its energy is bounded, so the first-harmonic vanishing of (III) forces $b=0$. Two distinct half-integer offsets of the same sign cannot sum to $\pm1$. At $m=2\sigma$ the only unordered same-branch pair has offsets $\sigma/2,3\sigma/2$. By (3) its coefficient has modulus $\pi v_\sigma+O(n^{-1})$ and its energy tends to $4\pi v_\sigma$. The first requirement of (III) on this pair forces $v=2\pi v_\sigma$, since the fixed positive-time exponential is injective.

**⟨1⟩6.** The densities $h_0+\lambda w_3$ for fixed small $\lambda\ne0$ have identical $D_n$ to $h_0$, and their damped first harmonics have a strictly positive limit at each $a_0>0$.

**Proof.** The divergence calculation in §1 step ⟨1⟩4 gives $b=-2\lambda$ and the same diagonal symbol. For $m=1$ the opposite-branch pairs are $p=j+3/2,r=-j-1/2$ for integers $j\ge0$. At $m=-1$ reverse the signs and swap the ordering to put the positive offset first. By step 4, every such coefficient tends in modulus to $4\pi|\lambda|$ and its energy tends to $2\pi(2j+2)$ by PR108.1 (3). The squared damped coefficients are dominated by $C(1+j)^4e^{-c a_0(1+j)}$ by step 4. Step 3 removes the high pairs and step 5 excludes same-branch pairs. The limiting squared norm by dominated convergence is $(4\pi\lambda)^2\sum_{j\ge0}e^{-8\pi a_0(j+1)}>0$.

**⟨1⟩QED.** At $b=0$ the opposite-branch damped norm is $O(n^{-1})$ by summing $C n^{-2}(|p|+|r|)^4 e^{-2 a_0 c(|p|+|r|)}$ over the whole half-grid with $p+r=m$. The series is finite and also bounds the residual with the extra multiplier bounded by two. Steps 3–4 control all other pairs. When both speeds agree, the same-branch wave error is $O_m(n^{-2})$ by the mean value theorem applied to (3). Step 5 gives necessity and identifies the limiting second-harmonic norm. All limits are at fixed $m,a_0,t_0$ with uniform bounds in the stated ball.

## 3. A finite measurement

**Inputs.** Keep §1 off or on $\mu=0$, fix $a_0,t_0>0$ and $0\le X<\infty$, and take even $n$ large with $|x_n|=|n\mu(h)|\le X$. On the unit use $F_m=e^{-a_0D_n}E_{m,n}\Omega_n$. Define $\tau_n(h)$ as the infimum over $v>0$ of the maximum of $\|F_{\pm1}\|$ and the four norms $\|(e^{-t_0 D_n}-e^{-t_0 v|m|}) F_m\|$ for $m=\pm1,\pm2$.

**Output PR110.3.** There are $C_X,N_X<\infty$ depending only on the ball, $k,X$ and the fixed heat times such that
$$
       |x_n|+|v_+-v_-|+|b(h)|\le C_X(\tau_n(h)+n^{-1})
                        \qquad(n\ge N_X).                       \tag{4}
$$
The speeds on the massive side are the analytic extensions in PR108.8. Inequality (4) also bounds the speed and improvement without an additive scaled-mass term on the right.

**⟨1⟩1.** For a fixed nonzero offset $p$ let $M_p=i x J+2\pi p B_h$, with $x=n d(h)$, so $|x|=|x_n|$. In the frame of §1 the scaled low matrix differs from $M_p$ by $O_p(n^{-1})$. The corresponding positive creator has energy $\lambda_p+O_p(n^{-1})$, and its frame coordinates differ by $O_p(n^{-1})$, after a phase, from the positive unit eigenvector of $M_p$. Here
$$
                    \lambda_p=2\pi a p+\sqrt{(2\pi\widetilde w p)^2+x^2}.
$$

**Proof.** Apply (2) on the diagonal. The separation of the two eigenvalues of $M_p$ is at least $4\pi\widetilde w|p|$ and they have opposite signs in the ball. Weyl's inequality bounds the energy error. Project the perturbed unit eigenvector onto the other eigenspace using its residual in $M_p$, divide by the separation minus the energy error and align the phases. This gives the vector bound. The negative-momentum frame is the conjugate of the positive-momentum frame by its projection formula.

**⟨1⟩2.** Both first harmonics together bound $|x_n|+|b(h)|$ up to $O_X(n^{-1})$.

> **⟨2⟩1.** Use $L=\operatorname{diag}(1,i)$, $G=\operatorname{diag}(1,-1)$ and $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Choose a real unit top eigenvector $z_p$ of $L^*M_p L=2\pi a p\,1+2\pi\widetilde w p G-x H$. The pair of offsets $p,r$ with $p+r=m$ has coefficient, up to a phase and an error $O_X(n^{-1})$ at fixed offsets,
> $$
>       \tfrac12(\lambda_p-\lambda_r) z_p^{\mathsf T}Gz_r
>            + 2\pi i m b\, z_p^{\mathsf T}H G z_r.              \tag{5}
> $$
>
> **Proof.** By §2 step ⟨1⟩1 and (2) the leading matrix at $(p,-r)$ is $(M_p+M_{-r})/2+2\pi m bJ$. The incoming vector is $\overline{Lz_r}=LGz_r$. Since $(L^*M_{-r}L)G=-G(L^*M_r L)$ and $L^*JL=iH$, contraction gives (5). The bounded offsets and $|x|\le X$ bound the scaled compressed symbol, so the $O(n^{-1})$ vector errors of ⟨1⟩1 give the stated coefficient error.
>
> **⟨2⟩2.** For each witness $p=\sigma3/2,r=-\sigma/2$ the absolute value of $z_p^{\mathsf T}HGz_r$ is bounded below by $c_X>0$, and $|z_p^{\mathsf T}G z_r|\ge c_X|x|$. At least one sign has $|\lambda_p-\lambda_r|\ge c_X$.
>
> **Proof.** For $x\ne0$, write $z_s=(\cos(\phi_s/2),\sin(\phi_s/2))^{\mathsf T}$ where $\phi_s$ is the polar angle of $(2\pi\widetilde w s,-x)$, taking both angles in the same open half-plane. Set $\alpha_j=\arctan(|x|/(j\pi\widetilde w))$ for $j=1,3$. The two absolute values are $\cos((\alpha_1+\alpha_3)/2)$ and $\sin((\alpha_1-\alpha_3)/2)$ respectively. The former has positive minimum for bounded $X$ and slopes near one. The difference $\alpha_1-\alpha_3$ is the integral of $|x|/(u^2+x^2)$ over $[\pi\widetilde w,3\pi\widetilde w]$, hence at least $c_X|x|$. At $x=0$ the eigenvectors are the two coordinate vectors, giving the same bounds. The two signed energy differences are $\Delta\pm4\pi a$, where $\Delta=\sqrt{(3\pi\widetilde w)^2+x^2}-\sqrt{(\pi\widetilde w)^2+x^2}\ge c_X$ by rationalisation.
>
> **⟨2⟩QED.** The real and imaginary parts in (5) bound the mass and improvement separately using ⟨2⟩2. The selected pair energies are bounded above by a constant depending on $X$ by ⟨1⟩1, so their heat factors are bounded below. Projection on each witness and the $O_X(n^{-1})$ coefficient error give $|x_n|+|b(h)|\le C_X(\max_\sigma\|F_\sigma\|+n^{-1})$.

**⟨1⟩3.** The two second harmonics bound $|v_+-v_-|$ by $C_X(\tau_n+n^{-1})$.

> **⟨2⟩1.** There is $x_*>0$ such that at $|x|\le x_*$ both same-branch witnesses of the second harmonics have a uniformly positive damped weight for all large sizes.
>
> **Proof.** For $m=2\sigma$ use $p=\sigma3/2,r=\sigma/2$. At $x=0$ the leading real part in (5) has modulus $\pi(\widetilde w+\sigma a)$, uniformly bounded below. The simple eigenlines of $M_p,M_r$ vary uniformly continuously in $x$ on the compact parameter set. Thus the modulus of that part stays bounded below for $|x|\le x_*$, also after the finite-size error for $n\ge N_X$. Use the bounded witness energies of ⟨1⟩1 for the damping.
>
> **⟨2⟩2.** On $|x|\le x_*$ the difference of the two second-harmonic witness energies controls the speed difference up to $O_X(n^{-2})$.
>
> **Proof.** Let $W_\sigma$ be the pair energy in ⟨2⟩1. From PR108.1 (3), sum the two offsets on each branch and subtract. The square root terms cancel and $W_+-W_-=8\pi a+O_X(n^{-2})$, with $v_+-v_-=2a$.
>
> **⟨2⟩QED.** For each $v>0$ the two second-harmonic residuals bound $|e^{-t_0 W_\sigma}-e^{-2t_0v}|$ by ⟨2⟩1. Sum the two absolute differences to bound $|e^{-t_0 W_+}-e^{-t_0 W_-}|$. The mean value theorem on the bounded witness-energy interval gives the bound on $|W_+-W_-|$. Apply ⟨2⟩2 and take the infimum over $v$. If $|x|>x_*$, the bound on $|x|$ in step 2 and boundedness of the speed difference give the claim with a larger constant.

**⟨1⟩QED.** Add steps 2–3. The lower bounds are on fixed, finite NS pairs for all sufficiently large $n$. The infimum need not be attained.

## 4. The passing surface and repair

**Inputs.** Keep §1, [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input), [PR109 §§2–3](ising-repair.md#2-first-power-comparison-and-the-full-output-defect) and [PR108.3](refinement-complex.md#3-the-two-sided-defect). Take $h$ in a closed ball $\mathcal B_1$ about $h_0$ of radius $\rho_1=\rho_1(k)>0$, chosen in step ⟨1⟩2. For the repair take a supplied tower satisfying PR108.3 with $L\ge2$, base gap $g$, defects at most $\delta\le\delta_0$ and $\tau_{n_L}\le\tau$ at the fixed heat times. The lower size and upper defect thresholds may be tightened, uniformly in depth and maps.

**Output PR110.4.** Using PR109 for (I), the densities passing all four PR1 tests are exactly $\mu=v_+-v_-=b=0$ near $h_0$. They form a real analytic submanifold of codimension three. Their two damped second harmonics have a uniform positive lower bound for large sizes at each fixed $a_0>0$, and the reconstructed ray charges are $c_+=c_-=1/2$. Under the tower hypotheses there is a fixed $h^*=h-c_1 w_1-c_2 p_2-c_3 w_3$ on this surface with
$$
                  \|h^*-h\|\le C(\delta/n_L+\tau+n_L^{-1}).     \tag{6}
$$
Constants are independent of depth, base size and supplied maps. The corrected density admits the new towers of PR109. On an infinite supplied tower with the base gap of PR108.3 and defects at most $\delta_0$, vanishing residuals $\tau_n(h)$ along any sequence of even sizes tending to infinity imply that $h$ itself is on the surface.

**⟨1⟩1.** The passing condition and the charges hold.

> **⟨2⟩1.** A fixed $\mu\ne0$ violates the joint gap on every unbounded even schedule.
>
> **Proof.** The lower R bottom $\ell_n$ tends to zero by PR108.1 (4), since $y_n\to\infty$. By PR108.2 it is an eigenvalue in a puncture other than the unit, on the same subtraction.
>
> **⟨2⟩2.** At $\mu=0$ the joint gap holds for large even $n$.
>
> **Proof.** The R bottoms are $\ell_n=w\pi/4+O(n^{-2})$. The NS unit zero is simple and the NS increments are at least $\min(0.9\pi,0.9n)$ by PR108.1 (2).
>
> **⟨2⟩3.** At $\mu=0$ the lowest energies in the three nonunit punctures are bounded above.
>
> **Proof.** Both R punctures have bottom $\ell_n$ because of the zero increment. The odd NS puncture contains the state with the single offset $1/2$.
>
> **⟨2⟩4.** At $\mu=0$, $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le C/s$ for $0<s\le1$ and large even $n$.
>
> **Proof.** In each full seam space the heat trace is the seam heat factor times $\prod_j(1+e^{-s\epsilon_j})$ for scaled creator costs $\epsilon_j$. The seam factors are at most one eventually. There are at most a fixed number of low modes per unit offset interval with $\epsilon_j\ge c|p|$, one possible zero increment and $O(n)$ high modes with costs $\ge c n$, as in §2. Hence $\sum_j\log(1+e^{-s\epsilon_j})\le\sum_je^{-s\epsilon_j}\le C(1+\sum_{j\ge1}e^{-scj}+n e^{-scn})\le C'/s$. Adding the two seam traces costs $\log2$.
>
> **⟨2⟩5.** On the passing surface the two damped second harmonics have positive uniform lower bounds.
>
> **Proof.** The limiting second weights of PR110.2, with uniform $O_{a_0}(n^{-1})$ errors from its proof, give a lower bound of half the minimum of $\pi v_\sigma e^{-4\pi a_0 v_\sigma}$ on the closed ball for large sizes.
>
> **⟨2⟩6.** Near $h_0$ the densities passing all four tests are exactly $\mu=v_+-v_-=b=0$, a real analytic submanifold of codimension three.
>
> **Proof.** By ⟨2⟩1 a passing density has $\mu=0$. At $\mu=0$ use ⟨2⟩2–⟨2⟩4 for spectral control, PR109.3 for (I) on all large even sizes and PR110.2 for (II) and the precise condition for (III). The differential in PR110.1 and the real analytic implicit function theorem give the surface.
>
> **⟨2⟩QED.** By ⟨2⟩6 the reconstruction of PR1 applies on the surface. In [PR1 (7)](principle.md#3-one-positive-time-comparison), with $v=2\pi v_\sigma$, substitute the square of the limiting weight in ⟨2⟩5 along any extraction. Each charge is $2(\pi v_\sigma)^2/(2\pi v_\sigma)^2=1/2$.

**⟨1⟩2.** Put $\Delta=v_+-v_-$. There is $\rho_1>0$ depending only on $k$ such that for every $h\in\mathcal B_1$ the corrections along $w_1$, then $p_2$, then $w_3$ exist and end on $\mu=\Delta=b=0$. Their costs are bounded by $C|\mu|$, $C(|\mu|+|\Delta|)$ and $C(|\mu|+|\Delta|+|b|)$ respectively, evaluated on the original density. All the words stay in one ball on which PR110.1–PR110.3 and PR109 hold.

> **⟨2⟩1.** There is a closed ball $\mathcal W$ about $h_0$ of radius $r\le\rho_0$, depending only on $k$, on which PR110.1–PR110.3 and PR109 hold, $d\mu(w_1)\ge1$, $d\Delta(p_2)\ge2$ and $db(w_3)\le-1$.
>
> **Proof.** The three derivatives at $h_0$ are $2$, $4$ and $-2$ by PR110.1. They are continuous. Each of the cited results holds on some ball depending only on $k$.
>
> **⟨2⟩2.** Let $f$ be one of $\mu,\Delta,b$ and $u$ the corresponding word. If $h'\in\mathcal W$ and $\|h'-h_0\|+|f(h')|\,\|u\|\le r$, there is a real $c$ with $f(h'-cu)=0$, $|c|\le|f(h')|$ and $h'-cu\in\mathcal W$.
>
> **Proof.** On the segment $|c|\le|f(h')|$ the word stays in $\mathcal W$. By ⟨2⟩1 the function $c\mapsto f(h'-cu)$ is monotone there with slope at least one in modulus. The intermediate value theorem gives the zero.
>
> **⟨2⟩3.** The second correction preserves $\mu=0$. The third preserves $\mu=\Delta=0$.
>
> **Proof.** $T_{p_2}(0)=0$ by cancellation of the four displacement-two bonds in the zero-momentum block, and $\mu$ depends only on $T_h(0)$. The word $w_3$ has zero diagonal symbol, and $\mu,\Delta$ depend only on $T_h$.
>
> **⟨2⟩QED.** On $\mathcal W$ the functions are Lipschitz and vanish at $h_0$, so their values at $h$ are at most $C\rho_1$. Apply ⟨2⟩2 three times. The successive distances to $h_0$ and the next values are each at most $C'\rho_1$. Take $\rho_1$ with $C'\rho_1$ small compared with $r$. The Lipschitz bounds give the costs, and ⟨2⟩3 puts the final word on the surface.

**⟨1⟩3.** The estimate (6), the new towers and the infinite-tower consequence hold, uniformly in the data of the supplied tower.

> **⟨2⟩1.** $|\mu|\le28\delta/n_L$ and $|v_+-v_-|+|b|\le C_1(\tau+n_L^{-1})$.
>
> **Proof.** The first bound is PR108.3 at the last step. Reduce $\delta_0$ to at most $1/28$, so $|x_{n_L}|\le1$, and take the lower size at least $N_1$ of PR110.3 at $X=1$. Apply (4).
>
> **⟨2⟩2.** Equation (6) holds, and also $|c_1|\le C(\tau+n_L^{-1})/n_L$.
>
> **Proof.** By ⟨2⟩1 and step 2, $c_1$ costs $O(\delta/n_L)$ and each later coefficient costs $O(\tau+n_L^{-1}+\delta/n_L)$. Multiply by the fixed word norms. For the second bound use $|x_{n_L}|$ in (4).
>
> **⟨2⟩3.** The same $h^*$ on all large even sizes passes the four tests and has a new common bank with summable full-output generator errors and physical collars for the stated size ratios.
>
> **Proof.** By step 2, $h^*$ lies on the surface of step 1 and in the ball of PR109. Apply PR109.2–3, using its canonical even schedule for (I). This uses the corrected unit subtraction in all punctures and a common speed.
>
> **⟨2⟩4.** On an infinite supplied tower with the base gap of PR108.3, vanishing residuals along even sizes tending to infinity put $h$ on the surface.
>
> **Proof.** PR108.3 first gives $\mu=0$, so $x_n=0$ at every even size. Then (4) along the sequence gives $v_+-v_-=b=0$. Its sizes need not be sizes of the tower.
>
> **⟨2⟩QED.** Combine ⟨2⟩2–⟨2⟩4. The constants come from the ball, $k$, $X=1$ and the heat times.

**⟨1⟩QED.** Steps 1–3 give the classification, quantitative repair and infinite-tower consequence with one fixed range-$k$ word. The proximity statement concerns the density, with a newly constructed family of maps.

## 5. One ring suffices in this sector

**Inputs.** Fix $k\ge2$ and the ring data of §1, fix $a_0,t_0>0$, use $\tau_n(h)$ from §3 and take $h\in\mathcal B_1$ of PR110.4. Fix $g\in(0,1]$ and one even size $n$. Suppose $D_n(h)$, acting on the four punctures together, has a simple unit zero and all its other eigenvalues are at least $g$. No refinement map is supplied.

**Output PR110.5.** There are $N_g,C_g<\infty$, depending only on the ball, $k$, $g$, $a_0$ and $t_0$, such that for $n\ge N_g$ some density $h^*=h-c_1w_1-c_2p_2-c_3w_3$ on the passing surface of PR110.4 satisfies
$$
                  \|h^*-h\|\le C_g(\tau_n(h)+n^{-1}).                \tag{7}
$$

**⟨1⟩1.** For even $n\ge2k$ with $n^2\ge2C_k/g$, the joint gap at $n$ gives $|x_n|\le X_g=1.01\sqrt2\log(4/g)$.

**Proof.** By PR108.2 and PR108.1 (4), $g\le\ell_n\le(\pi w/2)e^{-y_n/\sqrt2}+g/2$. Thus $y_n\le\sqrt2\log(4/g)$ since $\pi w<4$. PR108.1 item 2 gives $|x_n|=wy_n$ and $w\le1.01$.

**⟨1⟩2.** $|x_n|+|v_+-v_-|+|b(h)|\le C_g(\tau_n(h)+n^{-1})$ for $n\ge N_g$.

**Proof.** Apply PR110.3 with $X=X_g$, which depends only on $g$, and take $N_g$ at least $N_{X_g}$, $2k$ and $(2C_k/g)^{1/2}$.

**⟨1⟩QED.**

**Proof.** The corrections of PR110.4 step ⟨1⟩2 are defined on all of $\mathcal B_1$ and end on $\mu=v_+-v_-=b=0$. Their costs are at most $C(|\mu|+|v_+-v_-|+|b|)$, and $|\mu|=|x_n|/n\le|x_n|$. Insert ⟨1⟩2 and the fixed word norms to obtain (7). The classification in PR110.4 says that $h^*$ passes all four tests.

In this sector the density is therefore found without a tower. The joint gap bounds the scaled mass and the wave residual does the rest. For a supplied tower satisfying PR108.3 the refinement defect gives a second bound, on the mass alone. A necessary order for the additive $n^{-1}$ is not shown.

## References and scope

The signed CAR dictionary is F7.1 and the low spectral estimates are PR108.1. The solved density and local preparation input at the reference are PR95 §§4–5. [PR14 §1](families.md#1-a-family-on-both-sides-of-loop-value-two) gives another two-speed failure, and PR108.9 gives the explicit tilt in this sector. The sufficiency half of the classification, the ray charges and the new towers in PR110.4 use PR109, and so does the last sentence of the proof of PR110.5. The necessity half, the surface, (4), (6), (7) and the infinite-tower corollary do not. Closeness of the supplied maps is open here, as are all perturbations that are not quadratic.

## Diagnostics

[Small signed Fourier checks](../../tests/test_ising_wave.py) probe the divergence, the two second-harmonic weights and the separation in (5). The power bounds are from the symbol and energy estimates.
