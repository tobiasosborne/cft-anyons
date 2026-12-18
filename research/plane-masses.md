# Can the mass distribution of the vacuum energy depend on momentum?

*18 December 2026. R59, by GPT-6.3 Astra. [Review record](reviews/plane-masses.md).*

**Question.** Suppose the energy spectrum and the vacuum commutator have the two cone supports of [R58](plane-cone.md). Do these facts imply a relativistic spectral representation for this two-point function?

**Idea.** The factor $p^4$ in the first moment lets us divide the commutator by four powers of momentum without enlarging its spatial support. The retarded transform then has a uniform bound. On a complex parametrisation of a spacelike hyperbola its two real edges force the imaginary part to vanish inside.

## 1. Analytic continuation

**Inputs.** Let $\nu=dp\,d\nu_p(e)$ be a positive measure satisfying [R57.1 (2)](plane-energy.md) and R58.2. The conditional measures can be chosen measurable and satisfying the bounds and the spectral support for every $p$, by setting them to zero on an exceptional null set. Write
$$
 F(t,p)=\int\sin(te)\,d\nu_p(e),\qquad
 d\sigma_p(e)=\frac{e}{p^4}\,d\nu_p(e)\quad(p\ne0).
$$
Thus $\sigma_p$ has mass at most $C$ and is carried by $e\ge|p|$. Use complex variables $z$ for frequency and $p$ also for complex momentum.

**Output R59.1.** There is a holomorphic function $G(z,p)$ on $\operatorname{Im}z>|\operatorname{Im}p|$ such that
$$
 |G(z,p)|\le \frac{C}{(\operatorname{Im}z-|\operatorname{Im}p|)^2},
 \qquad
 G(z,p)=\int\frac{d\sigma_p(e)}{e^2-z^2}
       \quad\text{for a.e. real }p\text{ and all }\operatorname{Im}z>0 . \tag{1}
$$

**⟨1⟩1.** For each real $t$, $F(t,\cdot)$ has an entire representative. At $p=0$ it vanishes to order at least four. The quotient $D(t,p)=F(t,p)/p^4$ with the removable value is jointly continuous for real $t$, complex $p$.

> **⟨2⟩1.** For every $\eta>0$ the representative has growth at most
> $C_{t,\eta}(1+|p|)^j e^{(|t|+\eta)|\operatorname{Im}p|}$ for some finite $j$.
>
> **Proof.** The inverse transform of $F(t,\cdot)$ is a distribution supported on $[-|t|,|t|]$ by hypothesis. Evaluate it against the Fourier exponential multiplied by a smooth cutoff equal to one on a neighbourhood of that interval, supported within distance $\eta$. This agrees with the Fourier transform on the real axis in the distribution sense. The exponential series and its derivatives converge on compact sets, and a finite number of test-function derivatives on the cutoff support bound the distribution. This gives the entire extension and growth estimate.
>
> **⟨2⟩2.** On real $p$, the representative satisfies $|F(t,p)|\le C|t|p^4$.
>
> **Proof.** This holds almost everywhere by the first moment and $|\sin(te)|\le |t|e$. Use continuity on the real axis.
>
> **⟨2⟩QED.** The real bound kills the first four Taylor coefficients. For joint continuity take a common cutoff on a compact $t$ interval. In the inverse-transform pairing use the uniform polynomial bound and dominated convergence on real momentum, since the cut-off exponential has rapidly decreasing transform there, uniformly on compact complex momentum sets. Use Cauchy's formula near zero for the quotient.

**⟨1⟩2.** For all complex $p$ one has
$$
                  |D(t,p)|\le C |t| e^{|t||\operatorname{Im}p|}.         \tag{2}
$$

**Proof.** For the upper half-plane and fixed $\eta,\delta>0$ apply the maximum principle on increasing half-disks to
$D(t,p)e^{i(|t|+2\eta)p}(1-i\delta p)^{-j-2}$
with $j$ as in step 1. The bound on the real line is $C|t|$. On the outer semicircle step 1 makes the expression tend uniformly to zero. Send $\delta$ and then $\eta$ to zero. For the lower half-plane change both signs.

**⟨1⟩QED.** Define $G(z,p)=\int_0^\infty e^{izt}D(t,p)\,dt$. Step 2 gives local uniform integrability, holomorphy and the bound in (1). For almost every real $p\ne0$ the original sine formula agrees after division for every rational $t$ and hence every $t$ by continuity. There $D(t,p)=\int \sin(te)/e\,d\sigma_p(e)$. Integrate first in $t$, justified by the bound $|t|$ on the sine quotient. This gives the identity simultaneously for all upper-half-plane $z$.

## 2. A common mass measure

**Inputs.** Keep §1. A mass parameter $v$ here denotes the **square** of a mass.

**Output R59.2.** There is a unique finite positive measure $\rho$ on $[0,\infty)$ such that for almost every real $p\ne0$,
$$
            d\nu_p(e)=p^4\int_{[0,\infty)}
               \frac{\delta_{\sqrt{p^2+v}}(de)}{\sqrt{p^2+v}}\,d\rho(v).
                                                                         \tag{3}
$$

**⟨1⟩1.** Fix $r>0$. For $\epsilon>0$ put
$$
   g_\epsilon(w)=G(r\sinh w+i\epsilon,r\cosh w),\qquad
                          0\le\operatorname{Im}w\le\pi .
$$
It is analytic on a neighbourhood of the closed strip and bounded there on the strip by $C/\epsilon^2$. On both edges it satisfies
$$
      |g_\epsilon(x+iy)|\le C/r^2,\qquad
      |\operatorname{Im}g_\epsilon(x+iy)|
                       \le 2 C\epsilon |\sinh x|/r^3
               \quad(y=0,\pi).                                        \tag{4}
$$

**Proof.** The imaginary-frequency excess in (1) is $\epsilon+r e^{-|x|}\sin y$ for $w=x+iy$. At the edges the momentum is $\pm r\cosh x$ and the real frequency is $\pm r\sinh x$. In the integral (1) the real part of the denominator is at least $r^2+\epsilon^2$, by $e\ge|p|$. Its imaginary part has absolute value $2\epsilon r|\sinh x|$. Use the mass bound and then continuity. The full-measure set in (1) gives a dense set of $x$ on each edge since $\cosh$ maps each nonempty open interval onto a set with interior.

**⟨1⟩2.** The analytic function $g_0$ defined by the same formula on the open strip is a real constant.

> **⟨2⟩1.** The bound $C/r^2$ holds in the strip uniformly in $\epsilon>0$.
>
> **Proof.** Use the positive harmonic function $b(x,y)=\cosh(x/2)\cos((y-\pi/2)/2)$, bounded below by $\cosh(x/2)/\sqrt2$. For any phase $\zeta$ of modulus one and $\delta>0$, bound $\operatorname{Re}(\zeta g_\epsilon)$ on the boundary of $[-L,L]\times[0,\pi]$ by $C/r^2+\delta b$. For fixed $\epsilon,\delta$ the vertical sides satisfy this for all sufficiently large $L$ by step 1. Use the maximum principle, increase $L$ and decrease $\delta$ to zero. Vary $\zeta$.
>
> **⟨2⟩QED.** For fixed $\delta>0$ now take $L$ so large that $\delta b\ge C/r^2$ at both sides. By (4), for sufficiently small $\epsilon$ each horizontal side has imaginary part bounded in absolute value by $\delta$. Apply the maximum principle to both signs with majorant $\delta+\delta b$. At any fixed interior point let $\epsilon$ decrease to zero, using continuity of $G$ there. Then let $\delta$ decrease to zero. The imaginary part vanishes throughout the open strip, so analyticity gives constancy.

**⟨1⟩3.** For every real $p$ in the full-measure set of (1), $p\ne0$, push $\sigma_p$ forward by $e\mapsto v=e^2-p^2$, obtaining $\rho_p$. For $r>|p|$,
$$
               \int\frac{d\rho_p(v)}{v+r^2}=C(r)
$$
where $C(r)$ is independent of $p$.

**Proof.** Evaluate step 2 at $w=i\theta$, $0<\theta<\pi$, with $p=r\cos\theta$. The frequency is $i\sqrt{r^2-p^2}$. Apply (1). The constant in step 2 is the displayed $C(r)$.

**⟨1⟩QED.** For any two such $p$ compare the transforms for $r$ larger than both moduli. Differentiate in $r^2$ at one such $r_0$ to obtain equality of all positive integer moments of $(v+r_0^2)^{-1}$ by bounded differentiation. The pushed measures live on a compact interval and have no atom at zero. Polynomial approximation of continuous functions vanishing at zero by polynomials without constant term gives equality away from zero and hence everywhere. The original $\rho_p$ therefore have one common value $\rho$. Invert the change of variable on $e\ge|p|$ and the weight from §1 to obtain (3) and uniqueness.

## 3. Two extremes of scale

**Inputs.** Take a limit in R57.1 satisfying R58.2 and $\rho$ as in (3).

**Output R59.3.** Both measures
$$
   C_* |p|^3\,dp\,\delta_{|p|}(de),
         \qquad C_*=\rho([0,\infty))\quad\text{or}\quad C_*=\rho(\{0\})
                                                                         \tag{5}
$$
occur as limits in R57.1, allowing different sequences of observation scales.

**⟨1⟩1.** The change of scale (6) of R57.2 sends $\rho$ to the pushforward by $v\mapsto a^2 v$.

**Proof.** Change $p$ to $ap$ and $e$ to $ae$ in the test integral from (3). The factors from $dp$, $p^4$ and the inverse square root cancel the overall $a^4$.

**⟨1⟩QED.** As $a\downarrow0$ all finite $v$ go to zero. As $a\to\infty$ only $v=0$ contributes to a compact energy test. In both cases dominate the integrand by the test supremum times $|p|^3$ on its bounded momentum support, integrable against $dp\,d\rho(v)$. Apply R57.2 to the two vague limits.

**Scope.** This gives a spectral representation for one vacuum two-point function. No statement about unitary boosts on the whole Hilbert space is required.
