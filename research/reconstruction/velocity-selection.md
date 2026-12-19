# Can five static measurements force one speed on every ring?

*19 December 2026. PR63, by GPT-6.3 Astra. [Review](../reviews/reconstruction/velocity-selection.md).*

## 1. The test without a velocity parameter

Use the finite reflection hypothesis [PR10 (R)](pressure.md#1-bonds-measurements-and-the-spatial-transfer), including its **symmetric** density $h_j=-B_j-(A_j+A_{j+1})/2$. Take all large even sizes and assume the simple unit ground has a uniform positive gap in the units $D_n=n(\Lambda_n-L_{1,n})$. [PR48 (U)](neutral-tests.md#2-a-criterion-in-the-reflection-setting) suffices. Work only in the unit puncture, with ground $\Omega_n$ and modes $E_{m,n}$ of [PR1 §1](principle.md#1-the-underlying-data). Let $R_n$ be the inverse of $D_n$ off the ground and zero on it. Put
$$
 M_{j,m,n}=\tfrac12\sum_{\pm}
        \langle E_{\pm m,n}\Omega_n,R_n^j E_{\pm m,n}\Omega_n\rangle .
$$
Use only
$$
  K_{2,n}=M_{1,2,n},\quad K_{3,n}=M_{1,3,n},\quad
  F_n=M_{3,1,n},\quad J_n=M_{3,3,n},\quad Q_n=M_{5,3,n}.
$$
Write $A_n=(32K_{3,n}-72K_{2,n})/5$. The following test uses **no fitted speed**.
$$
\begin{split}
 &F_n\to0,\qquad \liminf_n J_n>0,\\
 &\limsup_{n,n'\to\infty}
       \big[(A_n+A_{n'})(Q_n+Q_{n'})-(J_n+J_{n'})^2\big]\le0 .   \tag{1}
\end{split}
$$
The last upper limit takes the supremum over **all** even $n,n'\ge N$ before $N\to\infty$, including equal sizes.

**Result.** With the reflection and gap assumptions, (1) is equivalent to [PR1 (III)](principle.md#2-a-criterion-for-any-unitary-input) for some $v>0$ **and** the displayed nonvanishing requirement. The speed is unique and
$$
                       v=\tfrac13\lim_n\sqrt{J_n/Q_n}.            \tag{2}
$$
In the neutral criterion PR48.2 one can replace (III) by (1) without adding a hypothesis. The necessity of nonvanishing there uses the other tests. The proof of sufficiency for (III) itself needs neither preparation nor survival of charges.

These are ground measurements at spatial frequencies $1,2,3$ only. For each sign one can use linear solves on the orthogonal complement of the ground, taking at most three successive solves with the same positive operator. Indeed the odd inverse moments pair consecutive inverse powers. The higher spatial frequencies in the [PR34 profiles](ground-response.md#2-two-profiles-and-no-time-evolution) play no role in this test. Ordinary ground curvatures can contain a term proportional to $m^2$ from energies escaping to infinity. The particular difference in $A_n$ removes it. See the [controls](response-estimates.md).

The propagation argument of [R39](../three-harmonics.md) uses full energy outputs and a first moment bound specific to the cup proof. Here even the normalised second harmonic can have unbounded norm before filtering. The first moment bound will follow **after** taking limits, from a single temporal equality at the third harmonic. The spatial transfer in the proof may have negative eigenvalues.

## 2. Positive poles for the unit susceptibility

**Inputs.** Keep §1. For $m\ge0$ use the sign-averaged spectral measures on strictly positive energies
$$
   d\eta_{m,n}(e)=\frac1{2e}\sum_{\pm}
          d\|1_{(0,e]}(D_n) E_{\pm m,n}\Omega_n\|^2,\qquad
   C_{m,n}(s)=\int\frac{e^2}{e^2+s^2}\,d\eta_{m,n}(e)\quad(s\ge0).
$$
Use the zero measure for $m=0$. At a zero-momentum alias only a ground component is possible and is omitted. By [PR34.1 step 2](ground-response.md#1-inverse-energy-control) $\eta_{m,n}$ has mass at most $\pi^2\|A\|m^2$ for every $m,n$. Pass on any subsequence to simultaneous weak limits $\eta_m$ on $[g,\infty]$, with $g>0$ the unit gap. Use the same integrand, equal to one at infinity, for the limits $C_s(m^2)$. We use [PR10 T-A, T-B step 1](pressure.md), [A52.1](../turned-ring.md) and the spatial Fourier argument of [R39 §2](../three-harmonics.md#2-positive-divided-differences). For distinct nodes $[x_0,\ldots,x_k]F$ denotes the sum of $F(x_j)/\prod_{i\ne j}(x_j-x_i)$.

**Output PR63.2.** For each $s\ge0$ there is a finite positive measure $\rho_s$ on $[0,\infty)$ such that on all square nodes $x=m^2\ge4$
$$
                \frac{C_s(x)-x C_s(1)}{x-1}
                           =\int\frac{x}{x+t}\,d\rho_s(t).            \tag{3}
$$

**⟨1⟩1.** At fixed even $n$ and $s$, on nodes $X_m=n^2\sin^2(\pi m/n)/\pi^2$ for $0\le m<n/2$, the array $C_{m,n}(s)$ is a limit of arrays of the form
$$
     a+b X+w_*1_{X=0}+\sum_{t>0}\frac{w_t}{X+t}
                      -\sum_{b'>n^2/\pi^2}\frac{w'_{b'}}{b'-X} .     \tag{4}
$$
The sums are finite and all weights nonnegative. The affine part is unrestricted.

> **⟨2⟩1.** In the time mesh of T-A let $T$ be the microscopic time circumference, $M$ the number of periods, $h=T/M$, $k$ a temporal integer. Use the two lists $f_l=\cos(2\pi kl/M),\sin(2\pi kl/M)$ separately, $0\le l<M$. Put $t_{j,l}=1+u_j f_l$ near $u=0$. Multiply the $B_j$ terms of the heat gates by $t_{j,l}$ and the $A_j$ terms by $\sqrt{t_{j-1,l}t_{j,l}}$. The forward unit trace $Z_f(u)$ equals
> $$
>         \sum_w \frac{d_w}{\mathcal D}\operatorname{Tr}\prod_j S_{w,f}(u_j),
> $$
> where the same Hermitian column matrices occur at each site and $S_{w,f}(0)=S_w$ is independent of $f$.
>
> **Proof.** Split each turned internal layer in T-A into two positive half layers. Use $dP+h t_{j,l} S(A)$ and $dP+h t_{j,l} S(B)$ on the corresponding pairs before taking the internal square roots, with $P$ the cup projection. On each internal pair the half layers multiply to $dP+h\sqrt{t_{j-1,l}t_{j,l}}S(A)$ by $S(A)P=PS(A)=0$. This is T-B step 1 pair by pair. Each column has identical half layers at its two ends and Hermitian middle layer. Apply the inverse unit row of the turn as in T-A. The dependence is smooth at one even in a kernel, since the noncup square root is multiplied by $\sqrt{t_{j,l}}$.
>
> **⟨2⟩2.** At offsets $1\le r\le n-1$ the log derivative $\partial_0\partial_r\log Z_f(0)$ is a sum with nonnegative coefficients of
> $$
>                   \lambda^{r-1}\sigma^{n-r-1}
>                             +\sigma^{r-1}\lambda^{n-r-1}
> $$
> for real $\lambda,\sigma$. Use zero powers equal to one.
>
> **Proof.** Use a local log around the positive empty trace. Replace the two differentiated slots by $S_{w,f}'(0)-(\partial_0\log Z_f(0))S_w$. The real centering is common by translation, and expanding cancels the product of means. In an eigenbasis of each $S_w$ pair the two orders of the indices. The matrix entries multiply to absolute squares. The weights in ⟨2⟩1 are positive.
>
> **⟨2⟩3.** The spatial cosine transform of this Hessian has form (4).
>
> **Proof.** The offset zero contributes a constant. For a nonzero pair take $|\lambda|\le|\sigma|$ and put $z=\lambda/\sigma$. The common prefactor $\sigma^{n-2}$ is nonnegative. At $z=0$ only $r=\pm1$ contributes, giving an affine function. For $0<|z|<1$ extend $z^{-1}(z^r+z^{n-r})$ to $r=0$, changing only a constant in the transform. Its transform by geometric summation is
> $$
>     \frac{(1-z^n)(1-z^2)}
>           {z((1-z)^2+4z\pi^2 X/n^2)} .
> $$
> This gives the positive pole for $z>0$ and the negative term of (4) for $z<0$, where $b'=n^2(1-z)^2/(-4\pi^2 z)>n^2/\pi^2$. The cases $z=1,-1$ give the nonnegative zero indicator or an omitted staggered node up to constants. Two zero eigenvalues contribute nothing at large $n$.
>
> **⟨2⟩4.** Sum the two transforms for $f$ and divide by $T$. After the mesh limit at fixed $n,T,k$, this is the usual time cosine susceptibility of $h_j$ plus an affine function of $X$.
>
> **Proof.** In one forward period the generator has first variation $-f_l h_j$ and mixed second variation supported on equal or adjacent sites. The latter is affine after taking the spatial cosine transform. The mesh Taylor expansion through degree two agrees with a period exponential up to $O_n(h^2)$ including derivatives, uniformly at fixed $T,k$. Telescope the products in the finite Taylor algebra. Two first variations give the time-ordered insertions integrated over both times by Riemann summation, subtracting the product of the means in the log. This is the differentiation of [R32.1 step 3](../cup-mode-bound.md) with the two scalar lists retained. Their summed pair weight is $\cos(2\pi k(t-t')/T)$. By cyclicity reduce to the time difference modulo $T$ and cancel the free factor $T$. Spatial translation gives the factor $1/n$ in the pairing of the two opposite unscaled Fourier sums, averaged over signs as in R32.1 step 1.
>
> **⟨2⟩5.** Multiply by $n^2/2$ and let $T\to\infty$ at fixed $n$, with $2\pi k/T\to s/n$, using $k=0$ for $s=0$. The susceptibility part tends to $C_{m,n}(s)$.
>
> **Proof.** In the unit trace an ordered pair of energy levels with microscopic difference $\Delta\ne0$ contributes the weight
> $$
>           (p_i-p_j)\Delta/(\Delta^2+(2\pi k/T)^2)
> $$
> on the squared unscaled entry before the spatial factor, by direct integration with Gibbs probabilities $p_i,p_j$. Equal levels contribute $T p_i1_{k=0}$. At $m=0$ the thermally centred ground diagonal is $O_n(\exp(-Tg/n))$ by the scaled gap, so its contribution vanishes with the factor $T$. Translation kills it at every other tested mode. Excited diagonal weights vanish even after multiplication by $T$ by the fixed-size gap. Both ground orders remain, and the scaled difference is $e=n\Delta$ for the upward order. Thus $n^2/2$ times the sign average with spatial factor $1/n$ gives exactly the stated integral, as in R39.2 step 3. No gap in another puncture is used.
>
> **⟨2⟩QED.** The positive scalar rescalings preserve (4), and the affine correction can be subtracted. Take the two limits in this order on the finite list of nodes.

**⟨1⟩2.** For distinct square nodes $x,y\ge4$, put $D(x,y)=-[0,1,x,y]C_s$. For some finite positive measure $\nu$ on $[0,\infty]$,
$$
            D(x,y)=\int\frac{(t+4)(t+9)}{(t+x)(t+y)}\,d\nu(t)          \tag{5}
$$
where the kernel at infinity is one.

> **⟨2⟩1.** On finite nodes $0,X_1,X_m,X_l$ both families in (4) contribute nonnegatively to minus the third divided difference.
>
> **Proof.** A unit positive pole gives the reciprocal product of the four factors $t+X_j$. A unit negative term gives the reciprocal product of $b'-X_j$. This follows by polynomial division or the Lagrange formula. The indicator gives $1/(X_1 X_m X_l)$. The affine term drops out.
>
> **⟨2⟩QED.** Take arrays from step 1 within $1/n$ of the susceptibilities on the finite list. Weight each term by its contribution at $m,l=2,3$, using $t=0$ for the indicator and $t=\infty$ for the negative terms. Total mass stays bounded by convergence on the four reference nodes. Pass to a weak limit on the compactified interval. Ratios of contributions on any fixed list to those on the reference list converge uniformly to the kernel in (5), since $X_m\to m^2$ and the negative terms all have $b'>n^2/\pi^2$.

**⟨1⟩3.** Write $\phi(x)=[0,1,x]C_s=(C_s(x)-x C_s(1))/(x(x-1))$. Then
$$
                   \phi(x)=\int\frac{1}{x+t}\,d\rho_s(t)
$$
for a finite positive measure.

**Proof.** $C_s(0)=0$ and $C_s(x)=O(x)$ by the input bound. In particular $\phi(y)\to0$. Multiply (5) by $y-x$ to get $\phi(x)-\phi(y)$ and let $y\to\infty$ through larger squares. Monotone convergence excludes mass at infinity and gives the integral with $d\rho_s=(t+4)(t+9)d\nu$. The bound on $x\phi(x)$ and monotone convergence once more give finiteness.

**⟨1⟩QED.** Multiply step 3 by $x$. Step 3 removes the possible constant in (5) from the negative transfer spectrum using the growth bound.

## 3. Contact at infinity and the first finite moment

**Inputs.** Use the simultaneous limits in §2. Write $a_m=\eta_m(\{\infty\})$, and let $\eta_m^0$ denote the restriction to finite energy. Put $K(x)=\int d\eta_m^0$ and $M(x)=\int e^2 d\eta_m^0$ for $x=m^2$. Thus $M$ is the first energy moment of the squared output after taking the limit. Use finite propagation [L83 §2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets).

**Output PR63.3.** There is $a\ge0$ with $a_m=a m^2$. If $\eta_1^0=0$ and $M(9)<\infty$, then $M(x)=c x(x-1)$ on all square nodes with $c\ge0$.

**⟨1⟩1.** For $\delta>0$ put
$$
      b_m(\delta)=\int(1-\operatorname{sinc}(\delta e))\,d\eta_m(e),
      \qquad \operatorname{sinc}(u)=\sin(u)/u ,
$$
using zero sinc at infinity. For even real smooth $f,g$ on the spatial circle with separated supports,
$$
            \sum_{m\in\mathbb Z}\widehat f_m\widehat g_m b_{|m|}(\delta)=0
                                                                         \tag{6}
$$
for all sufficiently small $\delta$, uniformly for a fixed positive support clearance.

> **⟨2⟩1.** At finite size smear the energy by the sampled $f,g$ as in PR1. The ground expectation of the commutator of the first evolved to time $t$ with the second tends uniformly to zero for $|t|\le\delta$.
>
> **Proof.** Ignore scalars, which commute. The two smearings are supported within two cells of the given supports and cost at most $O_{f,g}(n^2)$ in operator norm. Apply L83.2 step 2 and its QED with disjoint collars. The exponential error absorbs both costs. This is the finite-size part of [R39.1 step 2](../three-harmonics.md#1-the-limiting-first-moment).
>
> **⟨2⟩2.** Integrate the commutator from $0$ to $u$ and then average $u$ over $[0,\delta]$. Its limit is $-2i$ times the left hand side of (6).
>
> **Proof.** By translation the two orders give opposite time phases and only modes equal modulo $n$ pair in the two output vectors. Evenness and reality give the same coefficient for either sign of the paired momentum. Grouping by residue gives the finite sum with $b$ computed from $\eta_{m,n}$, since the integrated and averaged sine is $(1-\operatorname{sinc}(\delta e))/e$. The zero-energy component cancels. To pass to the limit, first truncate both Fourier sums. At any pair $m,l$ the integrated term is bounded by $4(\eta_{|m|,n}(1)\eta_{|l|,n}(1))^{1/2}$ with $\eta(1)$ denoting total mass, by Cauchy–Schwarz. This is $O(|ml|)$ by §2, uniform even for aliases. Thus the tails with the Fourier coefficients vanish uniformly. On each fixed truncation all distinct residues separate eventually and weak convergence applies to the bounded continuous multiplier on the compactification.
>
> **⟨2⟩QED.** Use the two substeps. No estimate on the unaveraged limiting output was used.

**⟨1⟩2.** The escaping mass has the claimed form.

**Proof.** Let $\delta\downarrow0$ in (6). The coefficients tend to $a_{|m|}$ and are bounded by $C m^2$. The distribution with these coefficients is supported at zero. Indeed use even nonnegative approximate identities at zero for $f$ with a common clearance from a test $g$ supported off zero. Evenness suffices since the coefficients are even. The finite-jet argument of R39.1 QED gives an even polynomial in $m$ of degree at most two by the growth bound. Its constant term vanishes by $a_0=0$.

**⟨1⟩3.** Under the additional hypotheses define
$$
  H_s(x)=\frac{C_s(x)-x C_s(1)}{x-1}
        =\frac1{x-1}\int\frac{e^2}{e^2+s^2}\,d\eta_m^0(e)
                                                        \quad(x=m^2\ge4). \tag{7}
$$
Then $M(m^2)\le C(1+|m|)^4$.

**Proof.** Step 2 and $\eta_1^0=0$ give the equality in (7). By (3), $H_s(x)\le\max(1,x/9)H_s(9)$, comparing the kernels pointwise. Multiply by $s^2$ and let $s\to\infty$ using monotone convergence in (7). The right side after multiplication is bounded by $\max(1,x/9) M(9)/8$. Use the assumptions at zero and one.

**⟨1⟩QED.** Subtract $a_{|m|}$ from the coefficients in (6), permissible by step 2 for separated tests. Divide by $\delta^2$ and let $\delta\downarrow0$. Since $0\le1-\operatorname{sinc}(u)\le u^2/6$, step 3 gives domination after smearing, and the coefficients converge to $M(m^2)/6$. Repeat the point-support argument of step 2 with fourth-order growth. An even polynomial of degree at most four vanishing at $0,1$ has the stated form. Positivity gives $c\ge0$.

## 4. Two inequalities forcing propagation

**Inputs.** Use §§2–3 with $\eta_1^0=0$ and take $A,J,Q$ to be the limits of $A_n,J_n,Q_n$ on this extraction. These exist by the weak convergence on the compactification since the gap is uniform. Set $K_3=K(9)$ using only finite mass.

**Output PR63.4.** One has $A\ge K_3$, $A Q\ge J^2$. If $J>0$ and $A Q=J^2$, put $v=\sqrt{J/Q}/3$. For every $m\ge1$ the finite measure $\eta_m^0$ is supported at $vm$, with
$$
                      K(m^2)=\frac{K_3}{8}(m^2-1).                   \tag{8}
$$

**⟨1⟩1.** The two inequalities hold. Equality $AQ=J^2$ with $J>0$ gives $A=K_3$, and the third harmonic is supported at $3v$.

**Proof.** By §3 step 2, $A=(32K(9)-72K(4))/5$. Indeed the contact terms cancel. By (3) and (7), $H_0(9)\ge H_0(4)$, so $K(9)/8\ge K(4)/3$, giving $A\ge K_3$. The equality (7) itself uses just the contact identity and the vanishing first harmonic. Cauchy–Schwarz gives
$$
       J^2=\left(\int e^{-2}d\eta_3^0(e)\right)^2
            \le K_3\int e^{-4}d\eta_3^0(e)=K_3 Q .
$$
Here $e^{-2},e^{-4}$ are inverse powers of the energy variable. When $J>0$ equality in the chain forces $Q>0$, $A=K_3$ and constant $e^{-2}$ on the third measure, hence the asserted energy.

**⟨1⟩2.** Under this equality, set $C=K_3/8>0$. Then $H_0(x)=C$ for every square $x\ge4$, $M(x)=v^2 Cx(x-1)$ and the mass of $\rho_s$ is at most $C$.

**Proof.** Equality between the two static integrals at $4,9$ forces $\rho_0$ to be supported at $t=0$ by strict increase of $x/(x+t)$ for $t>0$. This gives (8). The third measure has finite second moment by step 1. Apply PR63.3 and evaluate its polynomial at nine. In (7) $H_s(x)\le H_0(x)$, so use (3) and $x\to\infty$ for the mass bound.

**⟨1⟩3.** For every $s>0$ and square $x\ge4$,
$$
                        H_s(x)\le C\frac{x}{x+s^2/v^2}.              \tag{9}
$$
Equality forces the asserted support at this $x$.

**Proof.** The probability measure $\eta_m^0/K(x)$ has mean squared energy $v^2 x$ by step 2. Use strict concavity of $r\mapsto r/(r+s^2)$ on $r\ge0$ in (7).

**⟨1⟩4.** Equality holds at $x=4$, and $\rho_s=C\delta_{s^2/v^2}$.

**Proof.** Extend $\rho_s/C$ to a probability by adding any missing mass at infinity, using zero kernels there. Under this law set $u=9/(9+t)$. Then
$$
       \mathbb E u=H_s(9)/C=\frac9{9+s^2/v^2},\qquad
       H_s(4)/C=\mathbb E\frac{4u}{9-5u}
                   \ge \frac{4\mathbb E u}{9-5\mathbb E u}
                   =\frac4{4+s^2/v^2}.
$$
Use (3), the pole of step 1 and strict convexity on $[0,1]$. Step 3 forces equality. The value of $u$ is therefore constant, and $t=s^2/v^2$ including exclusion of any mass at infinity.

**⟨1⟩QED.** Apply step 4 in (3) to give equality in (9) at every square node. Step 3 gives all supports, including both momentum signs by positivity. Use the first-harmonic input and (8) from step 2.

## 5. Fixing the speed across sizes

**Inputs.** Use §1 with just its reflection and unit-gap assumptions.

**Output PR63.5.** The criterion, uniqueness and replacement assertion in §1 hold.

**⟨1⟩1.** $F_n\to0$ means that the first finite measure vanishes on every extraction. For fixed $v>0$, PR1 (III) means that on every extraction all finite measures have the supports in §4 and the first vanishes.

**Proof.** $F_n$ integrates the inverse square against $\eta_{1,n}$, with zero at infinity and strictly positive values at finite energies. At each fixed $m\ne0$ the two squared wave errors averaged over signs integrate
$$
           e\,|\exp(-t e)-\exp(-tv|m|)|^2\exp(-2a e)
$$
against $\eta_{|m|,n}$. This is continuous with zero at infinity and its only finite zero is $v|m|$. The extra first-mode comparison has multiplier $e\exp(-2a e)$. The fixed nonzero modes are eventually free of ground components by [A2](../annulus-lattice.md). Use compactness in §2 on every subsequence and nonnegativity in each sign.

**⟨1⟩2.** Equation (1) gives a single speed on all extractions.

> **⟨2⟩1.** On each extraction the diagonal choice $n'=n$ gives $AQ\le J^2$ with $J>0$. Thus §4 applies.
>
> **Proof.** Use step 1, (1) and the inequalities of PR63.4.
>
> **⟨2⟩2.** The values of $J/Q$ on any two extractions agree.
>
> **Proof.** Pair their respective sizes in the last line of (1). The limit is
> $$
>            (A+A')(Q+Q')-(J+J')^2
>                     = QQ'(J/Q-J'/Q')^2
> $$
> by ⟨2⟩1. Both $Q,Q'$ are positive, so use the required upper bound.
>
> **⟨2⟩QED.** Boundedness and subsequential compactness give $\liminf Q_n>0$ and convergence of the ratio, since every convergent extraction has a positive denominator and the same ratio. Use (2), PR63.4 and step 1 to obtain (III). Nonvanishing of the third measure fixes the speed uniquely.

**⟨1⟩3.** Conversely (III) and $\liminf J_n>0$ give (1).

**Proof.** Step 1 gives the first null measure, and the third support gives $M(9)<\infty$. Use §3 and the wave supports to obtain $K(x)=c(x-1)/v^2$ on the positive square nodes, hence $A=K(9)$ by contact cancellation. On each extraction $J=A/(9v^2)$ and $Q=A/(9v^2)^2$. Thus the two-size expression has limit zero along every pair of convergent extractions, proving the upper limit statement by compactness.

**⟨1⟩4.** Under all four PR1 tests with §1 reflection, $\liminf J_n>0$.

**Proof.** Otherwise take a sequence with $J_n\to0$ and a further PR1 extraction. By [PR1 §§2–3](principle.md#2-a-criterion-for-any-unitary-input) at least one ray charge is positive and the corresponding second harmonic has strictly positive limiting heat-damped squared norm at its stated positive time. Its averaged finite mass is positive by the same multiplier argument as in step 1. The formula for $K$ in step 3 then gives positive third mass and positive $J$, a contradiction.

**⟨1⟩QED.** Steps 1–3 prove the assertions with the separate nonvanishing hypothesis. In PR48.2 use step 2 for sufficiency and steps 3–4 after the implication to PR1 for necessity.

**Limits.** The reflection and gap hypotheses do not by themselves imply (1). Equal-size tests alone in the proof identify the speed on each extraction where the third response survives. The independent pairs test that these speeds agree. No conclusion that the local preparation or order tests follow from this comparison is used.
