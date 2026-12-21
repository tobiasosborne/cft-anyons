# What does the local energy create on the interacting critical Ising ring?

*20 December 2026. PR116, by GPT-6.3 Astra. Based on 4cba1e3. [Sol review](../reviews/reconstruction/energy-insertion.md) · [Opus check](../reviews/reconstruction/energy-insertion-opus.md).*

**Short answer.** On the tuned surface the energy creates the two stresses with their physical slopes and one spatial derivative of the mass field. Equations (14)–(15) give the vacuum estimate (V), the separate signed estimate (V_×) and two calibrated witnesses. The proofs below are proposed and await independent review.

The two marked vertices are held fixed in space and time. Stop the integration while their separation is large in the remaining cutoff units but the total remaining interaction on the cylinder is already small. In full NS the spatial momentum gap controls the last Gaussian even on a cylinder of scaled length $100\log n$. The zero harmonic first removes the relevant term and then identifies the linear terms by its thermal variance. Pairing with the specified mass word fixes the sign.

**Conventions.** Use [PR112 §1](mass-flow.md#1-densities-traces-and-kernels), $k\ge2$ fixed, real trace-zero even Hermitian $p$ in a sufficiently small closed ball about zero, $c_*(p)=0$, $h=h_0+p$, $L=4n$, even $n\ge2k$. Use the actual word with the fixed origin of [PR95 (11)](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width), stencil parameter one. Use the signed cell translates $T^j$ of [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring) and the subtraction, $D=D_n$, $E_\ell=E_{\ell,n}$ and $\Omega=\Omega_n$ of [PR1 §1](principle.md#1-the-underlying-data). Write
$$
 W_\ell(a)=\sum_{j=0}^{n-1}e^{2\pi i\ell j/n}T^ja,\qquad
 w=w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3),\qquad
 v_\pm=v(h^\#)\pm t(h^\#)
$$
from [PR113.1 (1)](density-repair.md#1-a-quadratic-chain-for-every-small-jet). The ground lies in $\mathrm{NS}_+$. Use full NS, with **ordinary trace**, for the thermal calculation. Write $\langle A\rangle_u=\operatorname{Tr}(e^{-uD}A)/\operatorname{Tr}e^{-uD}$ and
$$
 C_u(A,B;s)=\frac{\operatorname{Tr}(e^{-(u-s)D} A^*e^{-sD}B)}{\operatorname{Tr}e^{-uD}}
 -\overline{\langle A\rangle_u}\langle B\rangle_u,\qquad 0<s<u .
$$
Translation kills the means at fixed nonzero harmonic for $n>|\ell|$. Inner products are linear in the second argument. All statements on a smaller ball use thresholds uniform there. The smallness choices precede the fixed harmonic and positive heat times.

## 1. Removing the thermal ends

**Inputs.** [PR113.3–4](density-repair.md#3-the-tuned-gap-at-fixed-temperatures) with $g=1/2$, using PR112.6, .8a, .10. Let $A,B$ be even operators on NS of nonzero harmonic modulo $n$. Write $C_\infty(A,B;s)=\langle A\Omega,e^{-sD}B\Omega\rangle$.

**Output PR116.1.** If $u\ge u_0\ge1$, $0<s<u_0$, then
$$
 |C_u(A,B;s)-C_\infty(A,B;s)|
 \le C e^{-g(u-u_0)}
 \sqrt{C_{u_0}(A,A;s) C_{u_0}(B,B;s)}.                         \tag{1}
$$
There is also a bound $C\|A\|\|B\|e^{-g(u-s-1)}$ for $u-s\ge1$. Thus a bounded warm insertion suffices even on an arbitrarily short logarithmic window. Below we also obtain a longer NS window.

**⟨1⟩1.** $1\le Z_u=\operatorname{Tr}e^{-uD}\le C$ and $Z_u-1\le Ce^{-g(u-1)}$ for $u\ge1$.

**Proof.** Sum the excited weights using the gap and $Z_1$ from the inputs.

**⟨1⟩2.** In $Z_u C_u$, the sum with the initial level excited costs at most $e^{-g(u-u_0)}Z_{u_0}$ times the square root in (1).

**Proof.** Take a $D$ eigenbasis. The weights on a pair of initial and intermediate levels $(x,y)$ are $e^{-(u-s)x-sy}$. For $x>0$ remove $e^{-(u-u_0)x}$ and apply Cauchy–Schwarz to the two matrices at $u_0$.

**⟨1⟩3 (QED).** Both estimates hold.

**Proof.** The $x=0$ sum is $C_\infty$, bounded in modulus by $Z_{u_0}$ times the same square root. Divide by $Z_u$ and use steps 1–2. Alternatively bound the row sum at each initial level by $\|A\|\|B\|$ and sum the excited weights at $u-s$. The insertion preserves parity, so the ground calculation uses only $\mathrm{NS}_+$.

## 2. Two fixed marks in the connected integral

**Inputs.** Use [PR112.1–5](mass-flow.md#3-connected-integration-with-four-anchor-classes), in particular (1)–(15), the high field $H$, shell $G_r(Z_j)$, leg smoothing $\mathcal P_R$ and the plane-only subtraction for the background. Use PR112.6 (17)–(19) on the tuned chart, also complexified on a small transverse ball. Write $r=r_j=r_0\delta^j$, $R=\delta r$, $\theta=\log 2/\log(1/\delta)$. The choices of $h',\delta$ in PR112 can be made with the additional absolute slack below. The independence of the physical input from this choice is addressed in §6.

At $z_i=(4x_i,t_i)$ insert a translated local even word $a_i$, **with positive sign**, by multiplying the integrand by $1+\lambda_i a_i(\psi)$, $\lambda_i^2=0$, with commuting $\lambda_i$. Use distinct times modulo $\beta$ for two marks. At each step keep the background recursion PR112 (12). The coefficients of $\lambda_i$ and $\lambda_1\lambda_2$ in the connected output are smoothed on the same remaining legs, **without** changing the Gaussian for these coefficients. Denote the one-mark kernels by $S_i$ and the two-mark kernel by $U$. A one-mark scalar is factored out permanently. Retain the two-mark scalar additively in $U$. Take $U=0$ initially. Positions of all external legs are offsets from the first mark present. A plane one-mark kernel centred at zero is transported by cell and time translations. On the torus include the signs on individual legs when reducing offsets. Use the torus distance for a torus diameter.

For a fixed integer $M\ge4$ use
$$
 \rho(t)=(1+t)^4(1+\eta t)^{M-4},\qquad 0<\eta\le1 .
$$
Use this in place of the fourth power in PR112 (1) and also in its torus version. Write $w_r$ for the resulting background norm at leg weight $h'$ (omit scalars). For either kind of marked kernel use
$$
 N_r(F)=\sum_{b\ {\rm even}}(h')^b r^{b/2}
                  \int \rho(r\,\operatorname{diam})\,d|F_b| .          \tag{2}
$$
Include **all marks present** in the diameter. There is no integration over marks. A superscript $0$ on a norm means unweighted in position. Norms for a single step before smoothing use leg weight one on output.

**Output PR116.2.** On a sufficiently small ball the following assertions hold, with $c$ independent of $\delta,M$ and $C_\delta$ independent of $M$ after choosing $\eta=\eta(M,\delta)$. Constants $C_M$ may depend on all fixed choices.

1. With $w_r$ the larger of the plane and torus background norms,
$$
 w_{r_j}\le C_\delta |p|2^{-j}.
$$
2. In one shell, before smoothing, the linear map on one marked vertex $F$ (one or both marks) costs at most $c+C_\delta w_r$ in (2). The part containing background vertices costs $C_\delta w_r$. The contribution from two separate marked vertices costs at most $C_\delta N_r(S_1)N_r(S_2)$. These bounds include unweighted versions. For the linear map, changing the background with the covariance fixed gives a bound $C_\delta$ times the background difference times $N_r(F)$, in like norms. For projected plane inputs with one mark, the error from changing the integral to the torus instead of projecting its result costs at most $C_M(rd)^{-M} N_r(F)$ in the unweighted norm. For background alone the analogous cost is $C_M(rd)^{-M}w_r$.
3. At all executed indices there are $A_0,C$ independent of $M$ such that for unit words $|a_i|\le1$,
$$
 \max_i\{N_r(S_i), N_r(S_i^T)\}+ N_r(U^T)\le C r^{-A_0}.              \tag{3}
$$
Here and below superscript $T$ on kernels means torus. The high step has the corresponding bounds at output scale $r_0$, with unweighted errors $C_M d^{-M}$ for background and one mark. At any finite stop the normalized connected correlation is obtained by adding the terminal expectation of $U^T$ to the terminal connected correlation of the two $S_i^T$, in the remaining interacting measure, whenever its normalization is nonzero and the analytic continuation in step 6 applies.

**⟨1⟩1.** The inputs of PR112.3 have the increased moments with bounds uniform in $M$ except in the winding estimate.

**Proof.** $\rho$ is submultiplicative on sums. For fixed $M$, as $\eta\downarrow0$ the additional terms in the polynomial go to zero coefficientwise. For the tree lines use PR112.2 (5) with arbitrary decay, also [PR111.5 §2 ⟨1⟩2](ising-trace.md#2-scales-and-covariance-bounds) for $H$. This bounds the additional scaled moments in the integral and supremum by finite constants times the additional coefficients, uniformly in scale. For a torus line use the image sum with torus distance no larger than each lifted distance, and separated summation in the supremum. The smoothing envelopes and their first two derivatives have the same property by PR112.4 ⟨1⟩3, uniformly for the fractional translates there. Choose $\eta$ so the extra contributions are at most the respective original bounds, also on the fixed bare supports and for shifts of scaled length at most four. The $M$-power winding estimate allows constants depending on $M$. For distance below $d/2$ use decay $M+3$ in the image sum, and otherwise use the two supremum bounds, to get
$$
 |C^T(z,z')-C(z,z')|\le C_M r(rd)^{-M}\rho(r|z-z'|).
$$

**⟨1⟩2.** The tree estimate of item 2 holds.

> **⟨2⟩1.** One rooted vertex loses the background factor $r^{-2}$ on both input and output.
>
> **Proof.** In PR112.3 ⟨1⟩1–3 root the tree at the marked vertex. Its legs are integrated relative to its specified mark, with no free base. All other bases are integrated as there. With $D_0$ the sum of input arities, the total scale factor with $m$ vertices is $r^{D_0/2-2(m-1)}$ by PR112 (9) with output power $r^{b/2}$. The outgoing diameter, including marks, is bounded by the sum of input diameters and tree line lengths. Use step 1 on tree lines, and the unchanged Pfaffian on remaining legs. This includes a root with both marks. An isolated scalar just persists.
>
> **⟨2⟩2.** For two separately fixed vertices the total scale factor is $r^{D_0/2-2(m-2)}$.
>
> **Proof.** On the tree path joining them take one edge in the weighted supremum $C_\delta r$. Its deletion gives two rooted trees. Integrate their free bases as in substep 1. This replaces one $C_\delta/r$ by $C_\delta r$. The deleted edge still pays its part of the diameter weight.
>
> **⟨2⟩3 (QED).** The series and differences have the indicated bounds.
>
> **Proof.** Relative to PR112.3 ⟨1⟩3 the changed factorial for fixed labels costs at most $m^2$. The isolated single-vertex term needs only the absolute Pfaffian constant and leg choices. Use the geometric series with the reserved leg weight and a smaller background radius for all other terms. A difference of backgrounds marks one more vertex in this summation. The same argument without weights applies throughout.

**⟨1⟩3.** The one-mark and background winding bounds hold.

**Proof.** For one mark keep its lift fixed. Unfold just tree lines as in PR112.3 ⟨1⟩4, shifting only free bases. The character powers cancel by evenness at each vertex, including the reduction signs of surviving fields. Thus the only change is the remaining Pfaffian on these lifts. Interpolate it as in PR112.3 ⟨1⟩5. The pair differentiated uses step 1, with its weight paid once by the diameters and the tree path. The output here is unweighted. The number of choices costs at most $D_0^2$, absorbed by the same leg reserve. An isolated scalar gives zero difference. For background use exactly the free root prescription there.

**⟨1⟩4.** Smoothing and the background bounds are valid with the stated order of constants.

> **⟨2⟩1.** Smoothing an arity $b$ costs at most $B^b$ in measure from $r$ to $R$ before leg and scale powers, with $B$ absolute. The plane background remainder bound of PR112.4 (11) keeps its $c\delta$.
>
> **Proof.** Use the product of the incoming weight and the weights for each leg displacement, then step 1. For the Taylor gains of PR112.4 ⟨1⟩3–4 at incoming diameter $D_0'$ use the same short-displacement proof for $RD_0'\le1$ with step 1's derivative bounds. For $RD_0'>1$, the separate values and the subtracted first-order term cost at most $C\rho(RD_0')\le C'\delta^4\rho(rD_0')$, using just the first factor of $\rho$ for the gain. This also covers the arity-four repeated-flavour subtraction. Sum the leg weights exactly as in PR112.4 ⟨1⟩5.
>
> **⟨2⟩2.** The torus background is compared to the projected plane background in the increased weight with a gain $(rd)^{-4}$.
>
> **Proof.** Pay the outgoing $\rho$ on lifted diameters and line lengths in step 3. Use the pair estimate $C_\delta (rd)^{-4}(1+r|z-z'|)^4$ times $r$ from PR112.2, and the stronger weight $\rho(t)(1+t)^4$ on its path. This latter weight has a fixed eighth power in place of four. Use this stronger weight for the plane background. First reserve absolute smoothing constants for eight moments. For the chosen $\delta$ reserve tree constants for eight moments. Then choose $\eta$ by step 1 to handle both weights. The long-displacement gain of substep 1 still uses just four. The projected plane-to-torus error then has input weight $\rho(t)(1+t)^4$ and output weight $\rho$. For a torus background already differing from the projection, use the Lipschitz bound in $\rho$ directly.
>
> **⟨2⟩3 (QED).** Item 1 follows.
>
> **Proof.** With these constants the three inductions (14)–(15) of PR112.5 apply, estimating the plane in $\rho(t)(1+t)^4$ and its torus error in $\rho$. Choose $\delta$ sufficiently small for those absolute inequalities and $h' B\sqrt\delta<1$, then shrink the background ball. The combined torus bound uses $(rd)^{-4}\le1$. All these choices can be made with constants independent of $M$ by step 1.

**⟨1⟩5.** The growth in (3) is at most a fixed power.

**Proof.** For the high step all bare arities are at most $4k$. As in PR112.5 ⟨1⟩1 absorb any fixed output leg weight in the radius for each background vertex. At most two marked words cost a fixed additional factor. Use steps 1–4 at scale one with fixed output scale $r_0$. On a shell the scale and leg factors after smoothing cost $(h' B\sqrt\delta)^b$ for marks, including one for scalars. Hence the single-mark bounds grow at worst as $C_1^{j+1}$ and the double-mark bound satisfies $u_{j+1}\le C_1(u_j+C_1^{2j+2})$ with $C_1\ge2$ independent of $M$. Sum this inequality and use $r_j=r_0\delta^j$.

**⟨1⟩6 (QED).** The connected rule is the stated terminal formula.

**Proof.** Use the ordered integrals of PR112.1 ⟨1⟩3 with the extra vertices fixed at their distinct times, all other ties still null. Evenness gives the commuting mark convention. Wick colouring and the background Gaussian change of PR112.7 ⟨1⟩3 are identities over this two-variable nilpotent algebra. The Gaussian change depends only on the background. Each remaining leg, also at a marked vertex, sees $P_R=1$ on the retained band. The coefficient of $\lambda_1\lambda_2$ in the log of the normalized final integral is the expectation of $U^T$ plus the covariance of the two one-mark terms, by multiplication in this algebra. For continuation use the **unnormalized** identity (25) coefficientwise, with the marks still present. The preterminal sums converge by steps 2–5, and the terminal top coefficient is polynomial as in PR112.7 ⟨1⟩4. Thus on a connected tuned chart through zero with the steps available the identities agree by analytic uniqueness. At an invertible last covariance with nonzero terminal expectation one can divide. No log of a marked matrix trace has to be continued.

## 3. The one-mark jet at two independent momenta

**Inputs.** Apply §2 on the tuned plane to a bounded marked word $a$, with coefficients holomorphic on the transverse chart of PR112.6 ⟨1⟩3 (a fixed word is allowed). For a single mark now use $j$ as the scale index. For its output $S_j$ at $r=r_j$ define
$$
 A_{\nu\mu}(Q_1,Q_2)
 =\int \exp\left(i\nu y_{1,x}+i\mu y_{2,x}
             +iQ_1\cdot y_1+iQ_2\cdot y_2\right)\,d(S_j)_2(y_1,y_2),
 \qquad Q_i=(q_i,\omega_i),\quad \nu,\mu\in\{0,\pi\}.                 \tag{4}
$$
This uses the antisymmetric coefficient measure, **no** additional $1/2$. Let $c_j+L_j$ be its constant and homogeneous linear Taylor terms at zero. For such tensors write $Q_r[c+L]$ for the marked quadratic with Fourier evaluation (4) equal to $(c+L)P_r(Q_1)P_r(Q_2)$ on the two patches, zero elsewhere. Define $F_j=S_j-Q_r[c_j+L_j]$.

**Output PR116.3.** There is a holomorphic constant tensor $c_\infty(a)$ and, if $c_\infty(a)=0$, a limiting linear tensor $L_\infty(a)$. With $\gamma=\theta/2$ one has
$$
 \begin{array}{ll}
 N_r(S_j-Q_r[c_\infty])\le C r^{1+\gamma} &\text{always},\\
 N_r(S_j-Q_r[L_\infty])\le C r^{2+\gamma} &\text{if }c_\infty=0 .
 \end{array}                                                       \tag{5}
$$
The second tensor is holomorphic where the vanishing holds identically on the chart. All tensors are alternating in the two combined indices. For Hermitian words at real couplings the constant is imaginary, and the linear coefficients in $q_i,i\omega_i$ are real.

**⟨1⟩1.** At scale $r$, $|c|+r|L|\le C N_r(S)/r$ and $N_r(Q_r[c+L])\le C r(|c|+r|L|)$. Changing a one-mark kernel without scalar and of zero first jet from $r$ to $R$ by smoothing costs $c'\delta^3$ from leg weight one to $h'$.

> **⟨2⟩1.** The jet bounds and reality hold.
>
> **Proof.** The moments in (4) are bounded by (2). Invert the separate cutoff factors, using the envelope and its derivatives as in §2 ⟨1⟩4. The reality of PR112.3 ⟨1⟩6 applies with all times relative to the mark by the same pairing count. In arity two the measure conjugates to minus its time reflection. The node phases are real. This gives the two reality assertions.
>
> **⟨2⟩2.** At arity two the relative gain before scale powers is $C\delta^2$.
>
> **Proof.** Expand the **product** of the two leg envelopes to first order in the four components of the two offsets from the mark, leaving both node phases unchanged. The two Taylor terms integrate to zero by (4). For $RD_0'\le1$, where $D_0'$ includes the mark, the integrated remainder in the outgoing weight costs $C(RD_0')^2$ by the scaled second derivatives of the product. For $RD_0'>1$ use the separate estimates in §2 ⟨1⟩4 / ⟨2⟩1. Both are bounded by $C\delta^2\rho(rD_0')$.
>
> **⟨2⟩3 (QED).** The total gain is $c'\delta^3$.
>
> **Proof.** The scale power adds a factor $\delta$ in substep 2. At arity four subtract the product with all envelopes centred at the mark. There are only two outgoing functions at that centre, hence the alternating product is zero. One derivative gives $C\delta$ as in PR112.4 ⟨1⟩3, and the scale power adds $\delta^2$. For $b\ge6$ use $(h' B\sqrt\delta)^b\le (h' B)^6\delta^3$. The same bounds hold if the jet is first subtracted at scale $r$, by substep 1.

**⟨1⟩2.** Put $f_j=N_r(F_j)$, $X_j=|c_j|+r|L_j|+f_j/r$ and $w_j=w_{r_j}$. For constants $C$ absolute on the terms without background and $C_\delta$ on the others,
$$
 \begin{split}
 |c_{j+1}-c_j|+r|L_{j+1}-L_j|
    &\le C f_j/r+C_\delta w_j X_j,\\
 f_{j+1}&\le C\delta^3 f_j+C_\delta\delta^3 r w_j X_j .           \tag{6}
 \end{split}
$$

**Proof.** In the isolated marked vertex, a quadratic jet survives unchanged apart from a dropped scalar and the new cutoffs. Indeed $P_r P_R=P_R$ and the shell contraction removes both fields or neither. All remaining isolated terms come from $F_j$ and cost $C f_j$ before smoothing. The terms with background cost $C_\delta w_j r X_j$ by PR116.2 item 2 and step 1. Take their jets before smoothing since $P_R=1$ near zero. For the residual use step 1 after subtracting their jets at scale $r$. The high-step initial $X_0$ is bounded by the fixed high estimate.

**⟨1⟩3.** $X_j\le C$, and $|c_\infty-c_j|+r|L_j|+f_j/r\le C2^{-j}$.

**Proof.** With $Y_j=r|L_j|+f_j/r$, (6) gives $Y_{j+1}\le\frac14Y_j+C_\delta w_j X_j$ by choosing $\delta$ small once. Sum this geometric recursion and the constant increments of (6) to obtain $X_j\le C_\delta(1+\sum_{i<j} w_i X_i)$. Iteration bounds the right side by $C_\delta\prod_{i<j}(1+C_\delta w_i)$, bounded by item 1 of §2. Reinsert this bound into the $Y$ recursion to get $Y_j\le C2^{-j}$. The constant increments now have a summable tail of this order. The convergence is locally uniform on the complex chart, hence holomorphic. Apply step 1 to get (5)'s first estimate.

**⟨1⟩4.** If $c_\infty=0$, then $f_j=O(r^{2+\gamma})$, $c_j=O(r^{1+\gamma})$ and $|L_j-L_\infty|=O(r^\gamma)$.

> **⟨2⟩1.** Given $X_j\le C r^\alpha$ for $0\le\alpha\le1-\gamma$, one has $f_j\le C' r^{1+\alpha+\theta}$ and $|c_j|\le C' r^{\alpha+\theta}$.
>
> **Proof.** $w_j\le C r^\theta$. Divide the second inequality (6) by $R^{1+\alpha+\theta}$. The coefficient on the preceding ratio is at most $C\delta^{1-\gamma}<1/2$ by a fixed small choice, since $\delta^{-\gamma}=\sqrt2$. Sum the geometric recursion. In (6) sum constant increments backwards using the zero limit.
>
> **⟨2⟩2.** The hypothesis of substep 1 advances to $\alpha'=\min(\alpha+\gamma,1-\gamma)$.
>
> **Proof.** The linear increments are $O(r^{\alpha+\theta-1})$. Sum forwards from $L_0$. Multiplication by $r_j$ gives $O(r_j^{\alpha'})$ since $\alpha'<1$ and $\alpha'<\alpha+\theta$, also when the sum costs $j$. Combine with substep 1.
>
> **⟨2⟩3 (QED).** The three rates in step 4 follow.
>
> **Proof.** Start at $\alpha=0$ by step 3. After finitely many advances use substep 1 at $1-\gamma$. This gives the claimed bounds on $f_j,c_j$, and now the linear increments are $O(r^\gamma)$, giving the limit and its tail by summation.

**⟨1⟩5 (QED).** Both assertions on the marked jet hold.

**Proof.** The second estimate of (5) follows from steps 1 and 4. All constants are uniform on the specified bounded inputs. If the constant vanishes identically, the linear convergence is locally uniform also for complex couplings. The alternation and reality pass from (4) and step 1 to the limits.

## 4. Stop before the last spatial scale

**Inputs.** Use §§2–3. Assign to a mark $a$ degree $\Delta=1$ with polynomial $J_a=c_\infty(a)$, or degree $\Delta=2$ with $J_a=L_\infty(a)$ when $c_\infty(a)=0$. This degree counts two fields and, for degree two, one derivative. For estimates on a complex chart assume any required vanishing there. Set
$$
 \epsilon=\gamma/32,\quad
 r=r_j\ \text{the last scale at least } n^{-1+\epsilon},
 \quad 4\le u\le B_0\log n,\quad
 \min(s,u-s)\ge s_0>0
$$
for arbitrary fixed $B_0,s_0>0$. Take the marks at $(4x_1,ns),(4x_2,0)$, $x_i$ any cell indices. Let $T_0=I/2-a(p)$, $H_0'=2\sigma_3-b_{\rm RG}(p)$ where $a(p),b_{\rm RG}(p)$ denote the **slope matrices** of PR112.6. Use the Fourier covariance in PR112 (3) with symbol
$$
                 C^{\rm lin}_r=\chi_r(i\omega T_0+q H_0')^{-1}.      \tag{7}
$$
The cutoff does not occur inside this inverse.

**Output PR116.4.** Write $d_*=\Delta_1+\Delta_2\le4$. The connected ordered thermal correlation (later word first, with the means subtracted) of the two words, multiplied by $n^{d_*}$, differs from the same multiple of the connected Gaussian evaluation of $\Pi Q_r[J_{a_i}]$ under (7) by $O_{s_0,B_0}(n^{-\gamma/2})$, uniformly also in the spatial positions. The estimate holds on a smaller complex tuned chart by analytic continuation, using the ordered bilinear pairing there (continue the adjoint word from real data). No positivity of a complex Gibbs state is used.

**⟨1⟩1.** At the stop the unweighted errors between torus and projected plane kernels for the background and each single mark, and $N_r^0(U^T)$, are $O_{s_0}(n^{-10})$ with a fixed sufficiently large $M$.

> **⟨2⟩1.** With $e_i$ the unweighted background error in the scale norm of PR112 (1) and $d_i$ the larger single-mark error in (2), one has up to the stop
> $$
> e_{i+1}\le C_1 e_i+C_M(r_i d)^{-M},\quad
> d_{i+1}\le C_1 d_i+C_1 r_i^{-A_0} e_i+C_M r_i^{-A_0}(r_i d)^{-M},
> $$
> with $C_1,A_0$ independent of $M$.
>
> **Proof.** The background Gaussian and subtracted jet are identical on the two sides. Use PR116.2 item 2 and (3), first changing inputs, then comparing projected inputs. The smoothing cost is bounded in the unweighted norms by §2 ⟨1⟩4, allowing the fixed $\delta^{-2}$ background factor. The high errors are $O_M(d^{-M})$.
>
> **⟨2⟩2 (QED).** A fixed high moment gives all three errors in step 1.
>
> **Proof.** $d=4n$, $n^\epsilon\le nr\le\delta^{-1}n^\epsilon$, and $j\le C\log n$. Replacing $(r_i d)^{-M}$ by $n^{-\epsilon M}$ and $r_i^{-A_0}$ by $n^{A_0}$, sum the first recursion and then the second. Both cost at most $C_M n^{A_1-\epsilon M}$ with $A_1$ independent of $M$. The double mark has torus diameter at least $ns_0$ at every external configuration, so (3) gives $C_{M,s_0} n^{A_0-\epsilon M}$ in the unweighted norm. Fix $M$ with $\epsilon M>10+\max(A_0,A_1)$. The moment constants and radii of §§2–3 were uniform in this choice.

**⟨1⟩2.** The terminal grid covariance $C_r^T(Z_j)$ has absolute Fourier mass $\le Cr$ and point-field Pfaffian bound $(K\sqrt r)^{2l}$ on $2l$ fields with $K\le h'$. The same holds for (7).

**Proof.** Both NS patches have $|q|\ge\pi/(4n)$, independently of time. By (17), $|m_j|\le C r^{1+\theta}$ and $nr^{1+\theta}=o(1)$. The small complex slopes and this mass perturb the free inverse form relatively by less than $1/2$ at every label for all large $n$. On an occupied dyadic annulus of radius $t\lesssim r$ the multiplier costs $C/t$ and the normalized count is $\le Ct^2$, since $tn\gtrsim1$ and $u\ge4$. Sum down to the last label. Use the Gram argument of PR112.2 ⟨1⟩3, reserving this absolute constant in $h'$ before choosing $\delta$. The grouped preterminal Gaussian factors of PR112.7 (25) are exponentials of holomorphic annular differences. At the stop the NS spatial gap makes the terminal inverse form invertible on the complex chart, so its Gaussian normalization is nonzero. For complex data the ordered thermal ratio is taken with the common scalar ground subtraction cancelled.

**⟨1⟩3.** Replacing the terminal interacting expectation by the Gaussian at $Z_j$ and using just the two plane jets costs, **before** multiplication by $n^{d_*}$,
$$
 C\left[n^{-10}+r^{d_*}\left(r^\gamma+u(nr)^2r^\theta\right)\right].       \tag{8}
$$

> **⟨2⟩1.** Each term with $l$ terminal background vertices in an unnormalized expectation costs at most $(C u(nr)^2r^\theta)^l/l!$ times the product of the unweighted marked norms.
>
> **Proof.** Bound the Pfaffian for the whole field list by step 2. Each background costs at most its area $4un^2$ times $r^2 w_r$, as in PR112.8 ⟨1⟩4. Use §2 item 1. No mark base is summed.
>
> **⟨2⟩2.** The unmarked terminal expectation equals $1+O(u(nr)^2 r^\theta)$ and is nonzero.
>
> **Proof.** Sum substep 1, using $u(nr)^2r^\theta=O_{B_0}((\log n)n^{2\epsilon-(1-\epsilon)\theta})=o(1)$. The grouped preterminal Gaussian factors of PR112.7 (25) and the terminal normalization are nonzero by step 2 and §2 ⟨1⟩6, which justifies division for the physical trace and the marked rule.
>
> **⟨2⟩3 (QED).** The bound (8) holds.
>
> **Proof.** By step 1 and (5) each marked norm is $O(r^{\Delta_i})$ and its difference from the projected jet costs $O(r^{\Delta_i+\gamma}+n^{-10})$. Drop $U^T$ by step 1, use substeps 1–2 on the two-mark expectation and the product of one-mark expectations, and change the kernels by bilinearity. This gives (8).

**⟨1⟩4.** For the two jets the change to (7) costs at most
$$
 C r^{d_*}\left(nr^{1+\theta}+r^2\right).
$$

**Proof.** First change to $\chi_r[i\omega(I/2-\chi_r a)+2\sin q\,\sigma_3-\chi_r q b_{\rm RG}]^{-1}$ and linearize the sine. The inverse identity, (17) and step 2 give relative bounds $C(nr^{1+\theta}+r^2)$ in units of $1/|(q,\omega)|$. The further change removing $\chi_r$ inside the inverse is supported on $r\le |(q,\omega)|\le2r$. On this annulus it is a smooth symbol with rescaled derivatives of every fixed order bounded in units of $1/r$. In the connected quadratic pairing only cross lines occur. On each end $P_r=1$ on the support, and the jet is a polynomial of degree $\Delta_i-1$ on the two frequencies. Expand it into monomials. Each line with $l$ momentum factors costs $C r^{1+l}$ by the count of step 2. An annular difference line with those factors costs at most $C_{N,s_0}r^{1+l}(nr)^{-N}$ for every fixed $N$, by Fourier integration by parts and the image sum as in PR112.2 ⟨1⟩2, since the mark times are separated even modulo the period. Choose $N\epsilon>3$. This proves the claimed bound with constants allowed to depend on $s_0$.

**⟨1⟩5 (QED).** The claimed scaled error holds.

**Proof.** Multiply (8) and the last bound by $n^{d_*}$. The term $nr^{1+\theta}$ in ⟨1⟩4 is bounded by $u(nr)^2r^\theta$ since $nr\ge1$ and $u\ge4$. The largest powers are bounded by $C_{B_0}n^{4\epsilon}(r^\gamma+(\log n)n^{2\epsilon} r^\theta+r^2)$, which is $O(n^{-\gamma/2})$ by the choice of $\epsilon$. All estimates used the fixed distance from the time diagonal only.

## 5. From two independent frequencies to the physical modes

**Inputs.** Use PR116.4, and choose the real orthogonal diagonalization, continued holomorphically using transpose,
$$
 O^t T_0^{-1/2} H_0' T_0^{-1/2} O=\operatorname{diag}(4v_+,-4v_-),
 \qquad O(0)=I,\qquad F=T_0^{-1/2}O/2 .
$$
This exists by PR113.1 (1) and the two separated simple eigenvalues, using the normalized projections of the coordinate vectors. Let $\sigma,\tau\in\{+,-\}$, $z,z'\in\mathbb Z+1/2$. Set $\lambda_\sigma(z)=2\pi\sigma v_\sigma z$. Use independent fermions with creators at $(\sigma,z)$ for $\sigma z>0$, positive energy $\lambda_\sigma(z)$, number operators $N_{\sigma,z}$ and total energy $\mathcal H=\sum_{\sigma z>0}\lambda_\sigma(z)N_{\sigma,z}$. Write $d_{\sigma,z}$ for this creator if $\sigma z>0$, otherwise for the annihilator of $(\sigma,-z)$. Define
$$
 \begin{split}
 Q_{\sigma,z}&=(-\pi z/2,\,-i\lambda_\sigma(z)),\\
 V^a_{\sigma\tau}(z,z')&=2\sum_{\nu,\mu} F_{\nu\sigma} F_{\mu\tau}
                         (J_a)_{\nu\mu}(Q_{\sigma,z},Q_{\tau,z'}),\\
 \mathcal A_\ell(a)&=\tfrac12\sum_{\sigma,\tau,\ z+z'=\ell}
               V^a_{\sigma\tau}(z,z') :d_{\sigma,z}d_{\tau,z'}: .     \tag{9}
 \end{split}
$$
Colons order the creators on the left with the fermionic sign and drop the vacuum contraction. Only connected correlations of these expressions are used, defined by finite cutoffs followed by their limits. Let $C^{\rm f}_u$ use $\mathcal H$ and the ordinary Fock trace in place of $D$ and the NS trace.

**Output PR116.5.** For fixed integer $\ell$, including zero, and Hermitian words at real parameters, with the indicated analytic continuation, uniformly on the window of §4,
$$
 C_u(n^{\Delta_1-1}W_\ell(a_1),n^{\Delta_2-1}W_\ell(a_2);s)
 = C^{\rm f}_u(\mathcal A_\ell(a_1),\mathcal A_\ell(a_2);s)
          +O_{\ell,s_0,B_0}(n^{-\gamma/2}).                         \tag{10}
$$
The tensors are alternating and satisfy $V^a_{\sigma\tau}(-z,-z')=-\overline{V^a_{\sigma\tau}(z,z')}$ at real data. In degree one $V^a_{+-}=i m(a)$, with $m(a)$ real and no same-flavour entry. In degree two there are real $u_\sigma(a),b_1(a),b_2(a)$ with
$$
 V^a_{\sigma\sigma}=\sigma\pi u_\sigma(a)(z-z'),\qquad
 V^a_{+-}=2\pi\big(b_1(a)z+b_2(a)z'\big).                         \tag{11}
$$
At the free point $m(w)=2$, $c_\infty(h_0)=0$, $u_\pm(h_0)=1$ and $b_1(h_0)=b_2(h_0)=0$.

**⟨1⟩1.** In scaled coordinates $X=x_i/n$, $t=t_i/n$ for mark centres, the cross lines in (7) equal $n^{-1}$ times the two-flavour line (12) with the cutoff at scale $nr$.
$$
 \sum_\sigma F_{\nu\sigma}F_{\mu\sigma}
 \frac1u\sum_{p'\in\mathbb Z+1/2,\ W\in(2\pi/u)(\mathbb Z+1/2)}
 \frac{e^{i(2\pi p' X+Wt)}}{iW+\lambda_\sigma(p')}.
                                                                    \tag{12}
$$
Here $X,t$ are differences, the cutoff is $\chi((\pi p'/2,W)/(nr))$, and each factor of $q$ or $i\omega$ in the jets acts on its own endpoint by the corresponding multiplier with $q=\pi p'/(2n)$, $\omega=W/n$ on the first endpoint and opposite on the second.

**Proof.** The node phases at the mark centres are one. Formula (4) includes the phases on the offsets from each centre. In PR112 (3) the prefactor is $1/(4un^2)$, the inverse in (7) gives $n$ and the change of basis at each end is $2F$. One momentum factor per derivative uses another $1/n$. This accounts for $n^{-d_*}$ on the two cross lines and the two jets together.

**⟨1⟩2.** Removal of the cutoff in the scaled lines with any fixed number $l$ of momentum factors costs $C_{N,l,s_0}(nr)^{-N}$ for every fixed $N$.

**Proof.** Telescope with differences of cutoffs on annuli at successive doubled radii $T\ge nr$. The continuum inverse transform of a term costs $C_{m,l}T^{1+l}(1+T|(X,t)|)^{-m}$ by rescaling and integration by parts. The denominator is bounded away from zero in scaled annular units also for complex slopes near the real free ones. Sum signed images at periods $1,u$, using the time distance $\ge s_0$ and $u\ge4$. For example, reserve $(1+Ts_0)^{-N-2-l}$ and sum the remaining decay of order four. Sum the geometric tail. This also proves smooth convergence away from the time diagonal and identifies the limit by its distributional Fourier coefficients, since against a smooth periodic or twisted test the coefficients are absolutely summable after the test factor.

**⟨1⟩3.** For $0<t<u$ the uncut time series in (12) at fixed $p'$ is $e^{-\lambda_\sigma(p')t}/(1+e^{-u\lambda_\sigma(p')})$. The resulting space series and its derivatives converge absolutely and uniformly for $\min(t,u-t)\ge s_0$.

**Proof.** Integrate this function against $e^{-iWt}/u$ to obtain $1/(u(iW+\lambda_\sigma(p')))$. For negative real part of $\lambda$ write the function as $e^{\lambda(u-t)}/(1+e^{u\lambda})$. Both signs cost $C e^{-c s_0 |p'|}$ and differentiation adds only powers of $|p'|$. These coefficients identify the smooth limit of step 2.

**⟨1⟩4.** Formula (9) computes the connected products of the two limiting lines.

> **⟨2⟩1.** The one-flavour series of step 3 is the ordered contraction of fields $\sum_z e^{-2\pi izX}d_{\sigma,z}$ at the two points in the indicated Fock trace.
>
> **Proof.** At the later time the annihilator for $p'$ with $\sigma p'>0$ has phase $e^{2\pi ip' X}$, time factor $e^{-\lambda_\sigma(p')t}$ and unoccupied probability $(1+e^{-u\lambda_\sigma(p')})^{-1}$. The creator gives the term with index $-p'$ by the occupied probability. Finite products give Wick's rule by PR111.5 §1 ⟨1⟩2. Connected subtraction leaves the two cross pairings only, so dropping vacuum contractions within a marked quadratic changes nothing.
>
> **⟨2⟩2.** On each $d_{\sigma,z}$ the replacements are $nq=-\pi z/2$ and $ni\omega=\lambda_\sigma(z)$.
>
> **Proof.** Use the spatial phase and the derivative of the Euclidean time factor away from coincidences in substep 1. The derivative acts at the endpoint in question. Thus all first derivatives, including time derivatives, are evaluated at the arguments in (9). With the coefficient convention (4), collecting two orders into an alternating pair gives $2J_a$ on the ordered pair. This is the factor 2 in (9).
>
> **⟨2⟩3 (QED).** The Fourier projections give the stated connected product.
>
> **Proof.** At a single spatial Fourier projection, $z+z'=\ell$ by the creator phases. In the discrete average the condition is modulo $n$. An alias at fixed $\ell$ has at least one absolute offset $\ge(n-|\ell|)/2$. Its contribution is exponentially small by step 3, summing over both lines. Thus (9) follows for the Fourier correlation. All the sums after connected subtraction are absolutely convergent by step 3.

**⟨1⟩5.** The reality assertions and free values hold.

**Proof.** Use §3 and real $F$. Alternation gives (11) and the constant skew form. The stated conjugation with alternation gives $\mathcal A_\ell(a)^*=\mathcal A_{-\ell}(a)$ at finite cutoff. At $p=0$, $F=I/\sqrt2$, and the two bare quadratics only acquire cutoffs and scalars. A bond $-i\gamma_x\gamma_{x+1}$ contributes $i(-1)^x$ to $V_{+-}$ at zero momenta by (4), giving $2i$ for $w$. For $h_0$ the five weights at $x=1,\ldots,5$ are $(1/2,1,1,1,1/2)$. Their alternating sum and alternating first moment vanish, so both the mixed constant and mixed linear terms vanish by expanding the two spatial phases. The equal-flavour linear contribution per bond of weight one is $\sigma\pi(z-z')/4$. The weights sum to four. These signs agree with [PR110.1 ⟨1⟩4 and PR110.2 ⟨1⟩4](ising-wave.md#2-energy-modes-and-the-wave-test).

**⟨1⟩6 (QED).** Equation (10) follows.

**Proof.** The left side of (10) is the double discrete Fourier **average** of the scaled correlation of §4. Use steps 1–4 with $N\epsilon>\gamma$ in step 2 and the adjoint convention of step 5. Uniformity on smaller complex charts follows from the same estimates with the first insertion at harmonic $-\ell$.

## 6. The zero harmonic fixes three of the four linear coefficients

**Inputs.** Use PR116.5 twice for $h$, first at degree one. Use the actual spectral estimates PR113.3, .4, .6, .7 with their inputs PR112.6, .8, .9, .10. All conclusions below are on a smaller ball independent of $n,u,\ell$.

**Output PR116.6.** On $c_*=0$ the energy mark satisfies
$$
 c_\infty(h)=0,\qquad
 u_\sigma(h)=v_\sigma,\qquad b_1(h)=b_2(h)=:b(p).
                                                                    \tag{13}
$$
In particular there is no independent mixed time derivative in the physical modes. The coefficients $m=m(w)$ and $b$ are real analytic in the tuned parameters, $m(0)=2$, $m\ge1$ and $b(0)=0$. Thus (10) with (9), (11), (13) gives the finite-temperature insertion estimates for $E_\ell$ and $W_\ell(w)$, including their cross term. At zero harmonic the scalar subtraction is understood in the connected product.

**⟨1⟩1.** At fixed $u\ge4$ the full NS thermal variance of $D$ tends to the variance of $\mathcal H$.

**Proof.** Fix the real tuned parameter. By PR108.1 (2)–(3) and item 3 the NS reference spectrum in each fixed bounded interval with endpoints off the limiting spectrum converges with multiplicities to the subset sums of the increments of §5, in their two parities. Only bounded offsets enter since each low increment costs at least $c|z|$ and all high ones cost at least $cn$. Apply PR113.6 item 2 with $X=1$ and any fixed energy threshold strictly larger than the interval by at least two. This transfers the convergence to both NS parities after the common subtraction. The tails of the three sums with factors $1,D,D^2$ above $K$ cost at most $\sup_{x>K}(1+x+x^2)e^{-(u-1)x}$ times the trace at one, uniformly bounded by PR113.4. The Fock trace at one is finite by $\sum_{\sigma z>0}e^{-\lambda_\sigma(z)}<\infty$. Let $K$ tend to infinity through nonlevels. Divide by the traces, each at least one.

**⟨1⟩2.** $c_\infty(h)=0$.

**Proof.** The connected product of $W_0(h)$ with itself is $n^{-2}\operatorname{Var}_u D$, since $W_0(h)=S_n(h)$. Its limit is zero by step 1. In (10) at degree one, $\ell=0$ and $s=u/2$, the coefficient from the vacuum to the pair $(+,1/2),(-,-1/2)$ is $i m(h)$. Its positive squared contribution divided by the finite Fock partition function is a lower bound for the connected product. Indeed at finite cutoff this is the spectral sum for the centred operator, whose off-diagonal entries are unchanged. Pass to the limit by §5. Thus $m(h)=0$, which implies the tensor vanishes since $F$ is invertible. This holds for all small real transverse parameters. Holomorphy in §3 gives the same vanishing on a smaller complex chart by Taylor expansion on the real slice. Hence the degree-two estimate is available for $h$ there.

**⟨1⟩3.** $b_1(h)=b_2(h)$.

**Proof.** Apply (10) at degree two and $\ell=0$ to $h$. The physical connected product equals $\operatorname{Var}_u D$ at all $0<s<u$. Hence its Fock limit is independent of $s$. At $s=u/2$ take the centred second difference of the Fock correlation at spacing $0<t<u/2$. Every spectral term with energy change $y-x$ is multiplied by $2(\cosh(t(y-x))-1)\ge0$. At finite cutoff the vacuum to the same pair as in step 2 has coefficient $\pi(b_1-b_2)$ by (11) and nonzero energy change. Taking the cutoff to infinity shows this coefficient is zero. The surviving mixed linear coefficient multiplies $z+z'$ for all signs of the offsets. In particular a separate time derivative, proportional on this pair to the nonzero sum of the two excitation energies at zero spatial transfer, cannot contribute independently.

**⟨1⟩4.** For unequal speeds one has $u_\sigma(h)=v_\sigma$.

> **⟨2⟩1.** The zero-mode variance identity reduces to
> $$
> \sum_{\sigma=\pm}\big(u_\sigma(h)^2-v_\sigma^2\big) f(v_\sigma,u)=0,
> \quad f(v,u)=\sum_{j\ge0}
>  (2\pi(j+1/2))^2\frac{e^{-2\pi uv(j+1/2)}}{(1+e^{-2\pi uv(j+1/2)})^2}.
> $$
>
> **Proof.** The mixed coefficient at transfer zero vanishes by step 3. In (9) the two same-branch orders at $(z,-z)$ for $\sigma z>0$ give $2\pi u_\sigma(h)|z|N_{\sigma,z}$. Step 1 and (10) equate its summed variance with that of $\mathcal H$. The occupations are independent Bernoulli variables of means $(1+e^{u\lambda_\sigma(z)})^{-1}$ by the product trace. Sum their variances.
>
> **⟨2⟩2 (QED).** The two coefficients are the positive speeds.
>
> **Proof.** First take the size limit at each fixed $u$ as above. Then let $u\to\infty$. Since $f(v,u)\sim\pi^2 e^{-\pi uv}$, by summing the geometric tail with quadratic weights, the slower branch has zero coefficient, then also the faster. Both $u_\sigma$ are positive near zero by PR116.5 and continuity.

**⟨1⟩5.** Unequal speeds are dense, and the tuning and ordered speeds here agree with the original PR112–113 choices even if the integration constants were refixed.

> **⟨2⟩1.** The derivative of $v_+-v_-$ along the tuned $p_2=-i\sum_{x=0}^3\gamma_x\gamma_{x+2}$ direction is four.
>
> **Proof.** PR112.6 ⟨1⟩1,5 give zero mass and time jets at first order for $p_2$. In (10) of PR112 each diagonal receives $-2\sin(2q)$ from the four bonds in the exponent, and the off-diagonal terms cancel by the alternating sum. Thus the spatial slope changes by $-4I$, giving $+8I$ in the derivative of the matrix diagonalized in §5. By PR113.1 (1) the two speed derivatives are $2,-2$. Shrinking the chart keeps the difference derivative nonzero.
>
> **⟨2⟩2.** The tuned set and the ordered speeds coincide on the smaller chart for any two such choices.
>
> **Proof.** For each choice PR113.3 gives the uniform gap on the tuned set, while PR113.7 forces its failure at each fixed parameter off the tuned set as $n\to\infty$. Thus the tuned sets agree in the common ball, and PR112.6's translation law even fixes the correction near zero. The two lowest $\mathrm{NS}_-$ levels converge as a multiset to $\{\pi v_+,\pi v_-\}$ by the bounded-level argument of step 1 and closeness to unit speeds. This fixes the unordered speeds. Their difference is analytic and its sign on a small open subset is fixed for both choices by substep 1. Equality there extends to the connected real transverse chart by analytic uniqueness.
>
> **⟨2⟩3 (QED).** The identification holds on the whole tuned chart.
>
> **Proof.** Apply substep 1 and continuity to extend step 4 across equal speeds. Substep 2 relates this computation to the stated input data.

**⟨1⟩6 (QED).** Equation (13) and the calibration hold.

**Proof.** Combine steps 2–5 with PR116.3 and PR116.5, restricting the ball to keep $m(w)\ge1$. The signed normalization here is the positive-imaginary creation amplitude of the mass probe at the free origin. The continuation of its sign uses its own nonvanishing estimate. No sign has been inferred from the energy autocorrelation.

## 7. The two vacuum measures and their signed pairing

**Inputs.** Use PR116.1, .5–6 and fix $\ell\ne0$. For each unordered pair of distinct half-integers $z+z'=\ell$ put
$$
 x(z,z')=2\pi(v_{\operatorname{sgn}z}|z|+v_{\operatorname{sgn}z'}|z'|).
$$
Choose either order on an equal-sign pair and positive offset first on a mixed pair. Define amplitudes in the order mass probe, energy,
$$
 (a_W,a_E)(z,z')=
 \begin{cases}
 (0,\ \sigma\pi v_\sigma(z-z')) & \operatorname{sgn}z=\operatorname{sgn}z'=\sigma,\\
 (i m,\ 2\pi\ell b) & z>0>z'.
 \end{cases}
$$
Use $W=W_\ell(w)$, $E=E_\ell$.

**Output PR116.7.** For $A,B\in\{W,E\}$ and fixed $s_0>0$, uniformly for $s_0\le s\le\log n$,
$$
 \langle A\Omega,e^{-sD}B\Omega\rangle
 =\sum_{z+z'=\ell}^{\rm unordered}
       \overline{a_A(z,z')} a_B(z,z')\, e^{-s x(z,z')}
       +O_{\ell,s_0}(n^{-\gamma/2}).                              \tag{14}
$$
This includes any prescribed compact positive time interval eventually. The same estimate holds after one derivative at zero on any real analytic tuned curve through the origin, with a curve-dependent constant. The three choices supply distinct data.

- **(V)** takes $A=B=E$, with measure $\sum |a_E|^2\delta_{x(z,z')}$.
- **(V_×)** takes $A=W,B=E$, with leading value $-2\pi i\ell m b\sum_{z>0>z',\ z+z'=\ell} e^{-s x(z,z')}$.
- The independent probe estimate takes $A=B=W$ with weight $m^2$ on the mixed pairs.

**⟨1⟩1.** At $u=100\log n$ the right side of (10) before its error differs from the pair sum by $O_{\ell,s_0}(n^{-10})$, also on a smaller complex chart with the analytic continuation of the displayed coefficients.

**Proof.** In §5 ⟨1⟩3 the factor with positive real energy changes from $e^{-\lambda s}/(1+e^{-u\lambda})$ to $e^{-\lambda s}$ with error $\le C e^{-c u|p'|}e^{-c s|p'|}$, and the negative-energy factor costs $C e^{-c(u-s)|p'|}$. Here $c=4$ is allowed by shrinking the chart. The estimates sum with any fixed powers of the offsets since $|p'|\ge1/2$. Apply them to the two cross lines. The limit keeps precisely the two creators at the earlier mark. By (9), (11), (13) the coefficient of their ordered product is $a_B$ and the later matrix entry is $\overline{a_A}$ at real data. The two-particle states in the prescribed ordering are orthonormal by the CAR. Continue those products analytically for complex data.

**⟨1⟩2.** On real data the physical thermal expression differs from the vacuum expression by $O(n^{-40})$ on the same interval.

**Proof.** Apply the second estimate of PR116.1 with the bare bounds $\|E\|\le Cn^2$, $\|W\|\le Cn$ and $u-s\ge99\log n$. This uses the NS extension in §4 beyond any particular constant in the trace window of PR112.8.

**⟨1⟩3.** The derivative of the thermal-to-vacuum error at the origin is $O(n^{-2})$.

> **⟨2⟩1.** On a fixed small real parameter interval on the curve, both expressions have second derivative bounded by $C n^8(1+\log n)^2$.
>
> **Proof.** For $K=nS_n(h)$, $\|K'\|+\|K''\|\le Cn^2$. The orthogonal ground projection $P$ has $\|P'\|\le Cn^2$, $\|P''\|\le Cn^4$ by twice differentiating the resolvent integral on a circle of radius $g/2$ centred at the current simple eigenvalue. The projection derivatives have bounded rank by differentiating $P^2=P$. The bottom derivative is $\operatorname{Tr}PK'$ by the eigenvalue equation, giving $\|D'\|\le Cn^2,\ \|D''\|\le Cn^4$. For the vacuum expression use $\operatorname{Tr}P A^*e^{-sD}B$ and differentiate the heat by its ordered integral, with all heats contractions. In the thermal numerator after at most two derivatives there are at most four heat factors of total length $u$, one of length at least $u/4$. Its trace norm is bounded by step 1 of §1 and the others have norm at most one. Bound the operator insertions and their derivatives through order two by $Cn^2$ each. The same estimate without the two insertions bounds the partition function derivatives of orders $j=1,2$ by $C n^{2j}(1+\log n)^j$. Divide using $Z_u\ge1$. The means vanish identically.
>
> **⟨2⟩2 (QED).** The end correction has the stated derivative bound.
>
> **Proof.** Take the forward difference with step $n^{-12}$. The error from step 2 after division is $O(n^{-28})$. The Taylor remainder after division is $O(n^{-4}(1+\log n)^2)$ by substep 1.

**⟨1⟩4 (QED).** All three comparisons follow.

**Proof.** Apply (10), (13) and steps 1–2. For the derivative apply Cauchy's formula on a fixed smaller complex curve disc to the thermal comparison and step 1, then use step 3. This order of operations needs no complex spectral projection at a size-independent radius.

## 8. Two phase-independent witnesses

**Inputs.** In §7 take $\ell=1$. Fix $j=0,1$ and set $I_j=(4\pi(j+1)-1,4\pi(j+1)+1)$. Let $P_{j,n}$ be the spectral projection of $D$ in $I_j$ in the $\mathrm{NS}_+$ momentum block of $W_1$ relative to the ground. That block uses the cell character of the insertion acting on the ground, with the same translation convention as §5. Put
$$
 G_{j,n}(A,B)=\langle P_{j,n} A\Omega,P_{j,n} B\Omega\rangle,\qquad
 M_{j,n}=\sqrt{G_{j,n}(W,W)},\qquad
 B_{j,n}=\frac{i\,G_{j,n}(W,E)}{M_{j,n}} .
$$

**Output PR116.8.** After a fixed decrease of the ball, for both witnesses, with $\theta'=\gamma/8>0$ and all sufficiently large even $n$,
$$
 \begin{split}
 \operatorname{rank}P_{j,n}&=1,\qquad M_{j,n}= m+O(n^{-\theta'})\ge\tfrac12,\\
 G_{j,n}(W,E)&=-2\pi i m b+O(n^{-\theta'}),\qquad
 B_{j,n}=2\pi b+O(n^{-\theta'}).                                  \tag{15}
 \end{split}
$$
The three scalar comparisons hold also for first derivatives at zero along the curves of §7. This identifies (13) with the signed convention $\lim_n B_{0,n}/(2\pi)$. The same $\theta'$ works in (V) and (V_×) with errors $O(n^{-2\theta'})$.

**⟨1⟩1.** There is just one level in each indicated momentum window. All levels in either window lie in its central half, including for the limiting Fock comparison. The momentum projections have constant rank along the tuned path from zero.

> **⟨2⟩1.** The full $\mathrm{NS}_+$ windows are separated from the other levels by fixed gaps.
>
> **Proof.** At the origin the limiting levels are $2\pi$ times sums of an even number of positive half-integer absolute offsets. The distinct sums differ by at least one. Through energy $8\pi+4$ only a fixed finite set of offsets can occur by PR108.1 item 2. Use PR108.1 (3) at $\mu=0$ and PR113.6 item 2 with $X=1$, $E>8\pi+6$. For a sufficiently small speed perturbation and then uniformly large $n$, levels of sums $2,4$ lie within $1/2$ of the two centres, and every other level is outside both windows at distance at least one. This argument also holds along $tp-c_*(tp)w$, $0\le t\le1$, by PR113.2 item 3 after decreasing the ball.
>
> **⟨2⟩2 (QED).** The two momentum ranks are one.
>
> **Proof.** The ground is simple by PR113.3 and its discrete translation character is constant by continuity. The separated projections commute with the fixed translation, so the ranks in each character are continuous integers. At the origin the high band and aliases are excluded near these energies. For two distinct half-integer offsets of total 1 and absolute sum $2$ or $4$ the only possibilities are $(j+3/2,-j-1/2)$ respectively. Four or more distinct offsets have absolute sum at least four, with equality only on $\{\pm1/2,\pm3/2\}$ of total zero. Use PR110.2 ⟨1⟩1 for the transfer convention. Thus the relevant ranks are one. This reasoning requires no identification of individual eigenvalues among crossing levels in different momenta.

**⟨1⟩2.** A bounded-degree linear combination of the comparisons (14) isolates each window, with power accuracy. One may use the same combination for first derivatives at zero, holding its coefficients fixed at that point.

> **⟨2⟩1.** Fix $a=\gamma/512$, $t=a\log n$, and a fixed $K$ with $a(K-30)>20$ and $K/(2\pi)$ a half-integer strictly between integers. In the harmonic block choose all actual levels below $K$ and in (14) all pair energies below $K$. Their total count is bounded independently of $n,p$.
>
> **Proof.** PR113.4 bounds the number below $K$ by $e^K\operatorname{Tr}e^{-D}$. The pair energies grow at least linearly with absolute offsets. At the origin the boundary $K$ is separated by a fixed gap for large $n$ by the free dispersion (3) of PR108.1, since the free even sums are integral. No uniform gap at $K$ away from the origin is required.
>
> **⟨2⟩2.** At the given $n,p$ there exists a polynomial $P(z)=\sum_{l=0}^{L_0}p_l z^l$, of uniformly bounded degree and coefficient sum $\le C_K(1+t)^3e^{30t}$, such that $f(x)=e^{-t x}P(e^{-x})$ has value one on the two target energies (actual and limiting), value zero at every other selected energy, and derivative zero at every selected energy.
>
> **Proof.** Form $Q(z)$ as the product of $(z-e^{-x})^2$ over all selected nontarget energies. On the interval $e^{-I_j}$ its magnitude is bounded below by a positive constant depending on $K$ by step 1. Its derivatives through order three and coefficient sum are bounded by $C_K$. Interpolate $z^{-t}/Q(z)$ in value and first derivative at the two target nodes by a polynomial of degree at most three. For coincident nodes one value and derivative suffice. Newton divided differences up to order three are bounded by the supremum of the corresponding derivatives divided by the factorial, by repeated Rolle's theorem and continuity for repeated nodes. On this interval the derivative bounds are $C_K(1+t)^3 e^{30t}$. The Newton factors have coefficient sum at most two each. Multiply the interpolant by $Q$ to obtain $P$.
>
> **⟨2⟩3.** In the combination $\sum_l p_l C_\infty(A,B;t+l)$ and its limiting counterpart, the discarded tails cost $O(n^{-2})$, also with a first derivative at the origin.
>
> **Proof.** For values, each physical tail with intermediate energy at least $K$ costs at most $C n^4 e^{-tK}$ before the coefficient sum. In the limiting series the polynomial weights and their derivatives, including time factors, cost at most $C_K(1+t+L_0)e^{-tK}$ by keeping one heat unit for the tail sum. For the physical derivative take the spectral projection $Q_>$ onto the tail in the fixed momentum block at zero. Its derivative has norm $\le C_K n^2$ by the gap at $K$, using the complementary bounded-interval contour and §7 ⟨1⟩3. In $Q_> e^{-(t+l)D} Q_>$, differentiating either projection leaves the other projection to provide $e^{-(t+l)K}$. Differentiating the exponential leaves both projections, giving the same exponential times $(t+l)\|D'\|$ by the ordered integral. The ground projection derivatives and mark derivatives cost at most another factor $C n^2$ relative to the crude $C n^4$ product bound, as in §7. Thus the physical derivative costs at most $C_K n^6(1+t+L_0)e^{-tK}$. Sum with substep 2 and use substep 1.
>
> **⟨2⟩4 (QED).** The two spectral products are isolated with power accuracy.
>
> **Proof.** Apply (14) at $s=t+l$ for $0\le l\le L_0$, eventually all in $[1,\log n]$. The combined error costs $C_K(1+t)^3 n^{30a-\gamma/2}=O(n^{-\gamma/4})$. By substeps 2–3 the result compares $G_{j,n}(A,B)$ with the indicated pair product. For derivatives at zero, freeze the polynomial built there. On each isolated eigenspace at the origin, $f$ differs from its assigned constant by $O((x-x_0)^2)$ near its eigenvalue $x_0$. Under a small real curve perturbation at this fixed $n$, the eigenvalues move by $O_n(|\lambda|)$ in curve parameter $\lambda$, by the operator norm bound on the change. The spectral theorem gives an $O_n(\lambda^2)$ operator error relative to that constant times the continued cluster projection. This argument uses the entire eigenspace and also covers degeneracies. Hence the combination differentiates the desired cluster product, up to the tail derivative already bounded. The finite limiting list has the same property.

**⟨1⟩3 (QED).** The signed comparisons (15) follow.

**Proof.** Step 2 gives the limits $m^2$ and $-2\pi i m b$ for the two products with the indicated power errors. Take a positive square root and divide using $m\ge1$, with the same operations on the derivative comparisons. For a unit vector $\phi$ on the line satisfying $\langle\phi,W\Omega\rangle=iM_{j,n}$ one has $\langle\phi,E\Omega\rangle=B_{j,n}$. Thus the pairing gives the signed coefficient in the specified phase without choosing eigenvectors. Equations (14)–(15) give the asserted common exponent.

## Scope

Equations (14)–(15) test the supplied tuned word. For example, (15) gives $|b(p)-B_{j,n}/(2\pi)|\le C n^{-\theta'}$ with uniform constants, while (V) alone loses the sign. These estimates concern a fixed model in the limit and also have explicit powers for finite-size testing on the tuned ball. No search for a nearby density passing all of PR1 is included. There is no estimate here for a varying scaled mass, the joint all-energy bound (II), preparation (I), or local refinement maps. The thermal calculation uses the full NS ordinary trace. The vacuum conclusions use only its even ground and parity-preserving insertions.

The new arguments are the marked estimates in §§2–5, the two uses of the conserved zero mode in §6, and the signed extraction in §§7–8. All constants are existence bounds. No numerical diagnostic or first-order matching assumption is used.
