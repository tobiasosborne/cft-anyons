# Can a four-state ring bound the Haagerup puncture gap?

*19 December 2026. PR82, proposed.*

For the balanced cup exchange of PR76, the microscopic Haagerup $b$ gap is at least the smaller of $1/(2N)$ and the four-state twist response multiplied by $\log((1+d_\rho)/2)$. The four-state operator and its domain are explicit. Its untwisted matrix has a simple top eigenvalue, and its response is strictly positive at every fixed size. An inverse-circumference lower bound on the response remains open.

## 1. The two rings

**Inputs.** In $\mathcal H_3$, use the simple $\rho$ of dimension $d=(3+\sqrt{13})/2$, the invertible $\alpha$, and $b$ with $Fb=1\oplus\rho\oplus\alpha\rho\oplus\alpha^2\rho$ from [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) and [L26 §3](../central-blocks.md#3-haagerup). Use [PR76 §3 (2)](interaction-rigidity.md#3-equal-weights-and-the-path-on-the-whole-orientation) at $a=b=1$, with $V=\alpha\oplus\rho$, $u=V\oplus\bar V$, and sign operator $q$ of eigenvalues $\pm1/2$. The central label $b$ is distinct from the numerical coefficient in PR76. Put $D=1+d$. Let $R^+,R^-$ be the unnormalised cups on $V\bar V,\bar V V$, respectively, included in $u^2$. The heat bond is
$$
 T=R^+(R^-)^*+R^-(R^+)^*-q\otimes q .
$$
For every sufficiently large even $N$ put $M=2N$. Use the actual cyclic translates of A1–A2 and the common ground subtraction of [PR61 §§1, 3](interaction-seed.md#1-choosing-the-two-orientations). Write $L_{z,N}$ for the sum of heat bonds and $\Lambda_{z,N}$ for its top in puncture $z$. The superscript $0$ denotes restriction to $Q=\sum_i q_i=0$. Let $F^0_z(t)=\operatorname{Tr} e^{tL^0_{z,N}}$. Here $t$ is microscopic imaginary time.

For the auxiliary ring, take $\xi>1$ with $\xi+\xi^{-1}=D$ and put $w_1=\xi,w_2=\xi^{-1}$. On one site use the four orthonormal letters $|\sigma,j\rangle$ with $\sigma\in\{+,-\}$ and $j\in\{1,2\}$. Define
$$
 \widetilde R^+=\sum_j\sqrt{w_j}\,|+,j;-,j\rangle,\qquad
 \widetilde R^-=\sum_j w_j^{-1/2}\,|-,j;+,j\rangle .
$$
The untwisted heat generator $\widetilde L_N(0)$ sums the same formula as $T$ in these cups and in the diagonal sign operator, with ordinary periodic pairs. Write each site letter as $x_j^\sigma$ in the free group on $x_1,x_2$. Restrict to the subspace $\mathcal V_N$ spanned by the length-$M$ words reducing to the identity. Let $s|\sigma,j\rangle=\sigma\eta_j|\sigma,j\rangle$ with $\eta_1=1,\eta_2=-1$ and signs interpreted as numbers. On the wrapped pair $(M,1)$ conjugate the bond by $e^{i\theta s}$ on site $1$ to obtain $\widetilde L_N(\theta)$. Denote its top on $\mathcal V_N$ by $\lambda_N(\theta)$ and its heat trace there by $Z_N(t,\theta)$.

**Output PR82.1.** There is a common nonnegative measure on oriented loop geometries at every $N,t$, given by the auxiliary untwisted trace after a common scalar shift. Write $\mathbb E_{N,t}$ for its normalised expectation and $r$ for the number of essential purely spatial loops. Let $C_N=(2d)^M$ and $\mu=1-d^{-1}$. Then
$$
 \begin{aligned}
 \frac{F_1^0(t)}{Z_N(t,0)}
   &=\mathbb E_{N,t}\big[(D/2)^r\,1_{r>0}\big]+\epsilon_1,\\
 \frac{F_b^0(t)}{Z_N(t,0)}
   &=\mathbb E_{N,t}\big[(\mu/2)^r\,1_{r>0}\big]+\epsilon_b,
    \qquad |\epsilon_z|\le C_N\mathbb P_{N,t}(r=0),                 \tag{1}\\
 \frac{Z_N(t,\theta)}{Z_N(t,0)}&=\mathbb E_{N,t}[(\cos\theta)^r].     \tag{2}
 \end{aligned}
$$
The constant in (1) is independent of time. The auxiliary ring only enters the trace comparison.

**⟨1⟩1.** Both expansions have the same ordered exchange and diagonal events, with the same scalar coefficients and oriented cup-cap diagrams after resolving labels.

**Proof.** Add $1/4$ per fine bond in both rings, turning the diagonal part into $1/2$ times the mixed-sign projection. Expand the heat in ordered times of either this diagonal or an exchange at a bond. An exchange caps a mixed ordered pair and cups a pair of the opposite ordering, and a diagonal event preserves a mixed pair. Resolve each vertical leg by its simple type in the categorical ring and its tag $j$ in the auxiliary ring. The scalar event weight is $2^{-n_D}$ with $n_D$ the number of diagonal events. The remaining coefficients belong to the cups and caps. The categorical seam is the torus evaluation of [A52.1 steps 1–2](../turned-ring.md#1-changing-the-direction-of-the-trace), which applies to individual labelled coupons by A1–A2. At fixed size the ordered-time volume is $t^k/k!$ for $k$ events. With finitely many local labels and bounded cup coefficients this gives absolute convergence, also after the fixed finite-dimensional trace or the estimates below.

**⟨1⟩2.** An orientation of the geometry records the direction along each loop, upwards on a positive vertical leg and downwards on a negative one. A categorical type or an auxiliary tag is constant along its loop. The condition $Q=0$ is that the sum of the signed temporal winding numbers is zero.

**Proof.** A cap or cup joins vertical legs with opposite signs in the same type or tag, so it continues the directed loop and preserves the type or tag. The two arcs at an exchange have the reversed input and output sign patterns prescribed by $T$. A diagonal event enforces opposite signs on its two through strands. The signed intersection count of all oriented loops with a spatial slice is twice the sign charge of that slice. Its topological value is the sum of the signed temporal winding numbers. All local events preserve it.

**⟨1⟩3.** Every auxiliary local event preserves $\mathcal V_N$. All tag assignments on a geometry with $r>0$ lie in $\mathcal V_N$. On a compatible $Q=0$ geometry with $r=0$, at least the assignments with all essential tags equal lie in $\mathcal V_N$, with every contractible tag free.

> **⟨2⟩1.** The free word class at a cut is unchanged up to cyclic conjugacy when moving the cut. In particular identity reduction is independent of the cut.
>
> **Proof.** Every exchange replaces two adjacent inverse letters by two adjacent inverse letters. A seam replacement is the same operation on a cyclic word, so changes the root by at most conjugation. More generally, record the group letters at the intersections of the oriented loops with any transverse representative of the spatial cut. A generic deformation introduces or removes adjacent inverse letters at tangencies. Changing the starting point conjugates the product.
>
> **⟨2⟩2.** A geometry with $r>0$ admits a transverse cut of the same homology as the spatial cycle with empty intersection word.
>
> **Proof.** Disjoint essential simple curves on a torus have parallel primitive slopes. Take a parallel curve in a sufficiently narrow collar of one of the purely spatial loops, avoiding the finite set of other curves. Its homology represents the spatial cut. Apply ⟨2⟩1.
>
> **⟨2⟩3.** On a $Q=0$ geometry with $r=0$, when all essential tags equal $j$, the cut word reduces to the identity.
>
> **Proof.** Isotope the essential curves to disjoint parallel straight representatives and choose a cut avoiding the contractible disks and meeting the essential curves minimally. If there are no essential curves this gives the empty word. Otherwise the word is in the one letter $x_j$ and its inverse. The exponent is the signed count of temporal winding intersections, which is zero by step 2. Passing back to the original cut preserves identity reduction by ⟨2⟩1 regardless of the labels on the contractible loops.
>
> **⟨2⟩QED.** The three substeps prove the restriction and the respective claims about assignments. Conversely every identity-reduced word has $\sum_i\sigma_i=\sum_i\sigma_i\eta_{j_i}=0$ by abelianisation, so the auxiliary geometry has $Q=0$ and zero signed temporal tag charge.

**⟨1⟩4.** Each auxiliary contractible loop contributes $D$ after summing its tag. Untwisted, an essential loop contributes one at each fixed tag. If $r>0$, summing all essential tags contributes $2^r$.

**Proof.** Draw each arc as a half-turn in the product coordinates and smooth its joins to its vertical legs. In the cup and cap of order $(+,-)$ the tangent turns clockwise by $\pi$. In order $(-,+)$ it turns counterclockwise by $\pi$. The coefficient for tag $j$ at either kind of arc is $w_j^{-\Delta\arg/(2\pi)}$ with the displayed cups. The total turn on a simple contractible curve is $\pm2\pi$ and on an essential curve is zero. For the latter lift to the annular cover of its primitive slope, compare with a distant straight parallel curve, and use the flat annulus argument of [A43.2 step 2 / ⟨2⟩1](../heat-gluing.md). Sum $w_j$ or $w_j^{-1}$ over tags for a contractible loop. The restrictions in step 3 permit all contractible tags whenever an essential assignment is permitted, and all essential tags when $r>0$. Thus the auxiliary weight on an oriented geometry with $l$ contractible loops is its scalar event weight times $D^l$ times the number of allowed essential assignments. This weight is positive for every compatible $Q=0$ orientation, including at least the empty event list, and defines the measure in the output.

**⟨1⟩5.** The categorical evaluations divided by the auxiliary weights give (1).

> **⟨2⟩1.** On $r>0$, the categorical factor for each essential loop after summing its two types is $D$ in $1$ and $\mu$ in $b$.
>
> **Proof.** In this case every essential loop is purely spatial by disjointness. Isotope the diagram to parallel spatial circles after removing the contractible circles. A circle acts on $\operatorname{Hom}(Fz,1)$ by the traced half-braiding, by A52.1 step 2 with cut word $1$. For $z=1$ the action is the simple dimension. For $z=b$ the carrier is one dimensional by HJ10 §2. The $\alpha$ or $\bar\alpha$ action is one and the $\rho$ action is $-d^{-1}$, since its unit-to-unit crossing entry is $-d^{-2}$ and the partial trace multiplies by $d$. An inverse crossing has the same real diagonal entry. Each circle acts independently on the same one-dimensional carrier, so the product of the colour sums is as stated. The contractible factor is $D^l$, as each of their two choices gives its ordinary simple dimension.
>
> **⟨2⟩2.** On $r=0$ the absolute categorical weight is bounded by $C_N$ times the auxiliary weight.
>
> **Proof.** Remove contractible circles with the same factor $D^l$. If there are essential circles, their common primitive slope has nonzero temporal winding. Their minimal total intersection number with a spatial cut is at most $M$, since the original cut between events had exactly $M$ vertical legs. This bounds the number $e$ of essential loops by $M$. For each of their $2^e$ type assignments, straighten the essential circles to parallel curves and cut at minimal intersection. Reading the diagram in time implements a cyclic recut of a word of at most $M$ simple strands (dualise the downward strands). The action is a unitary bend of A1 in puncture $z$, with the top and bottom cuts identified. The absolute ordinary trace is bounded by $\dim\operatorname{Hom}(Fz,X)\le d^M$, since $X$ is the cut word and each simple strand or dual has dimension at most $d$. If no essential circles remain, the absolute empty-word trace is at most one by HJ10 §2 for $z=1,b$. The auxiliary essential factor is at least one by step 3. Thus $2^e d^M\le C_N$ gives the comparison.
>
> **⟨2⟩QED.** Use the two geometric cases and step 4, then sum the ordered histories. The common shift of step 1 cancels in the ratios.

**⟨1⟩6.** The auxiliary twist acts by the factor in (2).

> **⟨2⟩1.** For a fixed tag assignment the twist multiplies the weight by $e^{i\theta\sum_\ell \eta_{j_\ell}p_\ell}$, with $p_\ell$ the signed spatial winding of loop $\ell$.
>
> **Proof.** At the seam exchange the conjugation on site $1$ multiplies the matrix entry by $e^{i\theta(s_{1,\mathrm{out}}-s_{1,\mathrm{in}})}$. The cap and cup cross the seam once each. Their directed intersection signs at that cut are $-\sigma_{1,\mathrm{in}}$ and $+\sigma_{1,\mathrm{out}}$, respectively. Thus the product of all such factors equals the claimed signed winding weight. Diagonal events and vertical lines have no seam phase.
>
> **⟨2⟩2.** On $r=0$ all allowed assignments have zero signed tag spatial winding.
>
> **Proof.** Contractible loops contribute zero. If any essential remain, write their primitive slope as $(p,q')$ with $q'\ne0$ and their orientations as $\varepsilon_\ell=\pm1$ relative to it. The signed temporal tag count is $q'\sum_\ell\eta_{j_\ell}\varepsilon_\ell$ and is zero by step 3. Hence the corresponding spatial count $p\sum_\ell\eta_{j_\ell}\varepsilon_\ell$ is zero as well.
>
> **⟨2⟩3.** On $r>0$ each essential loop supplies the factor $\cos\theta$ after normalised tag summation.
>
> **Proof.** Here $p_\ell=\pm1$. Its two tags are equally weighted by step 4 and unrestricted by step 3, so their two phases average to $\cos\theta$. Contractible loops have zero spatial winding.
>
> **⟨2⟩QED.** Average substeps ⟨2⟩1–3 in the same expansion as step 1. The common shift again cancels.

**⟨1⟩QED.** Steps 3–6 give (1)–(2) with the stated domain of the auxiliary trace.

## 2. A finite strict gap and the estimate still needed

**Inputs.** Keep §1. For an untwisted off-diagonal entry between distinct basis words $x,y$ of $\mathcal V_N$, write $e^{i\theta A_{xy}}\widetilde L_N(0)_{xy}$ for the entry at twist $\theta$, with integer $A_{xy}=-A_{yx}$. The diagonal entries are independent of $\theta$. Let $\Omega$ be the normalised auxiliary Perron vector at twist zero and put $W_{xy}=\Omega_x\Omega_y\widetilde L_N(0)_{xy}$ on the edges with nonzero entry. Let $s_N=-\lambda_N''(0)$.

**Output PR82.2.** At every scheduled $N$ the auxiliary top is simple and $s_N>0$. One has
$$
 s_N=\lim_{t\to\infty}\frac{\mathbb E_{N,t}r}{t}
     =\min_f\sum_{x\ne y}W_{xy}\big(A_{xy}+f(y)-f(x)\big)^2 ,           \tag{3}
$$
where $f$ ranges over real functions on the auxiliary basis words. In particular the unscaled $b$ gap for the balanced interaction satisfies
$$
 \Lambda_{1,N}-\Lambda_{b,N}
      \ge \min\left(\log(D/2)\,s_N,\,\frac1{2N}\right).                \tag{4}
$$
Thus the scaled gap is bounded below uniformly if $\liminf_N N s_N>0$.

**⟨1⟩1.** The auxiliary word graph is connected, and its top eigenvalue at zero twist is simple with $\Omega_x>0$ at every basis word.

**Proof.** Any adjacent inverse pair can be replaced by any desired adjacent inverse pair in one or two exchanges, because each step reverses the order of the signs and every tag transfer coefficient is positive. For a letter $a$ followed by an inverse pair $c c^{-1}$, replace that pair by $a^{-1}a$, then replace the resulting left pair $a a^{-1}$ by a chosen inverse pair. This slides the pair to the left past $a$. A nonempty identity-reduced word has an adjacent inverse pair. Slide it to the leftmost two positions, choose those two letters in a fixed canonical pair order, and repeat on the remaining identity-reduced word. Thus every word connects to one fixed word, using even just the non-wrapped bonds. The matrix is real symmetric with nonnegative off-diagonal entries. Apply Perron–Frobenius after shifting its diagonal by a scalar to make it nonnegative.

**⟨1⟩2.** At fixed $N$, $\mathbb E_{N,t}r=-\partial_\theta^2\log Z_N(t,\theta)|_{\theta=0}$, and division by $t$ and passage to infinite time give the first equality of (3).

**Proof.** Differentiate (2) twice. A history with $k$ events has at most $M+2k$ loops, so the absolutely convergent exponential series in §1 step 1 also permits the two derivatives. The first derivative vanishes. The simple top from step 1 is isolated by a positive gap at this fixed $N$. It has an analytic eigenvalue branch on a neighbourhood of zero, with real values for real twist. To justify the long-time derivative, surround the complementary spectrum at zero by a finite contour with real part bounded by $\lambda_N(0)-\delta_N$ for some $\delta_N>0$. For a sufficiently small complex disk in the twist variable, the resolvents on this contour remain uniformly bounded and enclose precisely the complementary spectrum. Its contribution to $Z_N(t,\theta)$ and, by Cauchy's formula, to its first two derivatives at zero is $O_N(e^{t(\lambda_N(0)-\delta_N)})$. The isolated contribution is $e^{t\lambda_N(\theta)}$. Conjugation of the real untwisted basis sends $\theta$ to $-\theta$, so $\lambda_N'(0)=0$. These facts give the stated limit, with no uniform fixed-size spectral gap assumption.

**⟨1⟩3.** The second equality of (3) holds.

> **⟨2⟩1.** For $\psi_x=\Omega_x u_x$ one has
> $$
> \langle\psi,(\lambda_N(0)-\widetilde L_N(\theta))\psi\rangle
>      =\tfrac12\sum_{x\ne y}W_{xy}|u_x-e^{i\theta A_{xy}}u_y|^2 .
> $$
>
> **Proof.** At $M\ge4$ distinct active bonds cannot connect the same two different basis states, since every nonzero exchange reverses both site signs. Thus each off-diagonal phase is well defined, and it is nontrivial only for a seam move. Expand the square and use the eigenvector equation for $\Omega$ to obtain the diagonal part. The off-diagonal part follows by Hermitian symmetry.
>
> **⟨2⟩2.** A normalised analytic auxiliary eigenvector can be chosen with $u_x(0)=1$ and $u'_x(0)=i f(x)$ for a real array $f$.
>
> **Proof.** Apply the analytic isolated spectral projection to $\Omega$ and normalise for real twist, choosing the overlap with $\Omega$ positive. It is analytic in the real variable by simplicity and positivity of this overlap near zero. Conjugation interchanges the eigenvectors at $\theta$ and $-\theta$ in this phase convention, so its derivative at zero is purely imaginary. Divide by the positive coordinates of $\Omega$.
>
> **⟨2⟩3.** The minimum in (3) equals $-\lambda_N''(0)$.
>
> **Proof.** Insert the eigenvector of ⟨2⟩2 into ⟨2⟩1 and take its quadratic Taylor coefficient. Conversely for any real $f$ the trial vector with $u_x=e^{i\theta f(x)}$ is normalised. Its energy deficit in ⟨2⟩1 bounds the top deficit from above by the variational principle. Taking its quadratic coefficient shows the eigenvector's quadratic value is at most every trial value.
>
> **⟨2⟩QED.** Apply the three substeps.

**⟨1⟩4.** The minimum in (3) is strictly positive at fixed $N$.

**Proof.** Start in the alternating sign word with all tags $1$. It reduces to the identity. Apply all exchanges on odd bonds and then all on even bonds, keeping tag $1$ at every exchange. These moves return the original word, since each positive sign makes two consecutive rightward hops. The only seam exchange transfers a positive tag-$1$ sign to site $1$ and a negative one out of site $1$. Its phase exponent is $2$, and the other moves have zero exponent. All edge weights in this closed path are strictly positive by step 1. Summing $A_{xy}+f(y)-f(x)$ along it cancels the gradients and gives absolute sum $2$. By weighted Cauchy–Schwarz its quadratic cost is bounded below by a strictly positive constant depending on these finitely many edge weights. This bound holds for every $f$.

**⟨1⟩5.** The two charge-zero heat maxima satisfy $\Lambda^0_{1,N}-\Lambda^0_{b,N}\ge \log(D/2)s_N$.

**Proof.** The second estimate of (1) and $0<\mu/2<1$ give $F_b^0(t)/Z_N(t,0)\le 1+C_N$ for every $t$. From the first estimate in (1), $F_1^0(t)/Z_N(t,0)\ge \mathbb E_{N,t}(D/2)^r-(1+C_N)$. Jensen's inequality gives $\mathbb E_{N,t}(D/2)^r\ge\exp[\log(D/2)\mathbb E_{N,t}r]$. By steps 2 and 4 this grows exponentially at fixed $N$ with lower rate $\log(D/2)s_N>0$. Divide the logarithms by $t$ and take $t\to\infty$ at fixed $N$. Trace pressure converges to the top of each finite Hermitian matrix, so $\Lambda^0_{1,N}\ge\lambda_N(0)+\log(D/2)s_N$ and $\Lambda^0_{b,N}\le\lambda_N(0)$. A zero-dimensional $b$ space can be omitted from this comparison.

**⟨1⟩QED.** By PR76.4 and PR61.3 the unit top is in $Q=0$ and every nonzero charge has the microscopic deficit $1/(2N)$ or greater from that unit top. Apply step 5 to the remaining $b$ states. The proof uses the same $N$, same interaction and same unit subtraction in both punctures.

**Open.** Formula (3) is an electrical-network variational problem with conductances $W_{xy}$ from the actual auxiliary Perron vector. A single winding path proves strictness and supplies no useful size dependence for those conductances. A lower bound of order $1/N$ on their variational response, or a suitable finite-time winding estimate from (1), would complete the scaled $b$ lower bound for this interaction. The orientation constraint at exchange prevents a direct appeal to ordinary random-cluster crossing estimates. A [small-size diagnostic](../reviews/reconstruction/auxiliary-stiffness.md#diagnostic) finds $Ns_N$ decreasing from about $0.74$ at $N=2$ to $0.043$ at $N=6$. Some of these sizes lie outside the schedule. The diagnostic suggests that the inverse-circumference lower bound may fail for this bond and does not settle it.
