# Can a wave equation on the line be brought back to a circle?

*18 December 2026. R60, by GPT-6.3 Astra. [Review record](reviews/plane-wave.md).*

**Question.** Suppose a limit on rings of diverging circumference has all its energy weight on $e=|p|$, possibly with zero weight. What does this imply for rings of fixed circumference at the same mesh?

**Idea.** Localise the wave equation itself and take bounded functions of its error. [A87](distant-vacuum.md) transfers vanishing of the positive measurements. The mode estimates let us differentiate back on the fixed circle.

## 1. Returning to finite circumference

**Inputs.** Use [R57 §1](plane-energy.md), the diagram unit puncture and the common-cell comparison of A87.2. Take $N\to\infty$ and $R=M/N\to\infty$ along a sequence with $\nu_{M,N}\to\nu$ and
$$
                        \operatorname{supp}\nu\subseteq\{e=|p|\}.      \tag{1}
$$
Fix an integer $r\ge1$ throughout the size limit and put $l=rN$. For $q=M,l$ let $\tau^{q}_t$ denote conjugation by $e^{itH_{q,N}}$ and $X^q=X_{q,N}$, using the same mesh $2\pi/N$ on both rings. For smooth compactly supported $f$ on the line write $f_t(x)=f(x-t)$ and
$$
       Y^q(f,t)=\tau^{q}_t X^q(f)+\tau^{q}_{-t} X^q(f)
                                      -X^q(f_t)-X^q(f_{-t}).            \tag{2}
$$

**Output R60.1.** On the rings of $l$ cells, for every fixed integer $m$ and $t_0>0$ the energy test [R33 (1)](cup-wave.md) holds at time unit $\lambda_0$,
$$
      \|(e^{-t_0 H_{l,l}}-e^{-t_0|m|})E_{m,l}\Omega_l\|\to0.            \tag{3}
$$
No vacuum normalisation of the first mode is assumed.

**⟨1⟩1.** On the long rings $\|Y^M(f,t)\Omega_M\|\to0$ for fixed $f,t$.

**Proof.** Expand the square using that the ground is fixed in time. Apply R57.1 (3) to each term, using exponential multipliers. The resulting limit is
$\int 4|\widehat f(p)|^2(\cos(te)-\cos(tp))^2\,d\nu(p,e)$,
which vanishes by (1).

**⟨1⟩2.** Suppose $f$ is real with support in an interval of length below $\pi r/2$. For all sufficiently small fixed $|t|$ there is a single self-adjoint diagram word $Y_{\mathrm{loc}}$ depending on $N,f,t$, of support compactly inside an interval of length less than $\pi r$, approximating (2) in operator norm up to $o(1)$ on both rings.

> **⟨2⟩1.** The total scalar from the ground subtractions in (2) is $o(1)$ on both rings.
>
> **Proof.** For any $q$ the sampled sum of the periodisation equals the sum over all line cells. The latter is $N\sum_{b\in\mathbb Z}\widehat f(bN)$ by the absolutely convergent Fourier series of its periodisation to $2\pi$. The $b=0$ terms for $2f-f_t-f_{-t}$ cancel. The rest decay faster than every power after the additional factor $\lambda_0 N\Lambda_q/q=O(N)$ since each bond has bounded norm.
>
> **⟨2⟩2.** For real time of either sign the nonconstant terms can use the dynamics restricted to one common segment.
>
> **Proof.** Choose a fixed enlargement of the support interval still of length less than $\pi r$, allowing positive clearance for the bond range and the small shifts. The finite generator, up to a scalar, has identical terms on this enlargement on both rings. Each has norm $O(N)$, range $O(1/N)$ in radians and a bounded number of overlaps. Use [L83.2 step 2 and QED](local-time-limit.md) with $a_N=1/N$ and $|t|$ so small that the exponent there is at most $-cN$ for some $c>0$. In the final integral only omitted terms meeting the restricted segment can contribute, since all other terms commute with its evolution. There are a bounded number of boundary terms even if $M$ grows arbitrarily fast. Thus the error for our $O_f(N^2)$-norm input is at most $C_f N^3 e^{-cN}$, without a bound on the total interaction norm on the distant ring.
>
> **⟨2⟩QED.** Drop the scalar terms by ⟨2⟩1. Use the same restricted conjugations from ⟨2⟩2 in the finite diagram algebra. Its actions on both rings commute with taking exponentials by the star representations. Choose the enlargement with a further margin inside the stated interval.

**⟨1⟩3.** Under the support and time conditions of step 2, for each fixed real $a$,
$$
                  \|(e^{iaY^l(f,t)}-1)\Omega_l\|\to0 .
$$

**Proof.** Take the positive contraction $(1-\cos(aY_{\mathrm{loc}}))/2$ in the coupon algebra. Its expectation on the long ring tends to zero by steps 1 and 2, since $|e^{iax}-1|\le |ax|$. Apply A87.2 with $n=l$, using a common translation to centre the support if necessary. Its expectation on the shorter ring is a quarter of the squared norm for $Y_{\mathrm{loc}}$. Replace the latter by $Y^l(f,t)$ using step 2 and the bound $|a|\|B-C\|$ on the norm difference of the two exponentials of self-adjoint matrices, by integrating their product with complementary times.

**⟨1⟩4.** In fact $\|Y^l(f,t)\Omega_l\|\to0$.

> **⟨2⟩1.** For every fixed energy cutoff $K$ on $H_{l,l}$ with projection $\Pi_K$,
> $$
>             \|(1+H_{l,l})^{1/2}Y^l(f,t)\Pi_K\|\le C_{f,r,K,t}.
> $$
>
> **Proof.** Use [R32.2 (3)](cup-mode-bound.md) in R57.1 (5) with $R=r$ fixed. The principal modes have the subtraction in R32.2 and the coefficients decay uniformly faster than every power of the mode index by R57.1 step 3. Conjugation by $e^{itH_{l,l}/r}$ preserves the bound. Sum the four terms.
>
> **⟨2⟩2.** With $Y=Y^l(f,t)$, $\|\Pi_K Y\Omega_l\|\to0$.
>
> **Proof.** For a unit vector $\xi$ in the band, spectral calculus and Cauchy–Schwarz give
> $$
>       |\langle\xi,(e^{iaY}-1-iaY)\Omega_l\rangle|
>                   \le (a^2/2)\|Y\xi\|\|Y\Omega_l\|.
> $$
> Use ⟨2⟩1 uniformly in $\xi$, divide by $|a|>0$, take the size limsup using step 3, then let $a$ tend to zero.
>
> **⟨2⟩QED.** The complement on the ground output has norm at most $C_{f,r,1,t}/\sqrt{1+K}$ by ⟨2⟩1 with input cutoff one. Apply ⟨2⟩2 and then increase $K$.

**⟨1⟩5.** For every fixed $m$ and every $t$ in a neighbourhood of zero,
$$
        \|(\cos(tH_{l,l}/r)-\cos(tm/r))E_{m,l}\Omega_l\|\to0 .          \tag{4}
$$

**Proof.** By a finite smooth partition of unity write $e^{imx/r}$ on the circle of length $2\pi r$ as a sum of periodisations of short functions as in step 2. Use real and imaginary parts separately, with the minimum of the finitely many time margins. Apply step 4, add and use linearity. On this mode $X^l=E_{m,l}/r$ for all large sizes, and the two translations give twice the cosine. This proves (4).

**⟨1⟩QED.** The spectral measures of the vectors in (4) for $H_{l,l}$ are bounded and tight by R32.2 at fixed $m$. Every weak cluster measure is carried by energies $u$ with $\cos(tu/r)=\cos(tm/r)$ on a countable dense subset of the time interval by (4). Continuity and the second derivative of these scalar cosines at zero give $u=|m|$ since $u\ge0$. The bounded continuous squared multiplier of (3) thus has integral tending to zero.

**Scope.** The proof uses vanishing in norm on the long-ring ground before any derivative of a bounded measurement is taken. It does not require the first moment of the finite vectors to converge.
