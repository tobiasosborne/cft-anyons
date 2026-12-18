# Can there be any massive weight in the energy of the uniform cup chain?

*18 December 2026. R62, by GPT-6.3 Astra. [Review record](reviews/plane-weight.md).*

**Question.** The short- and long-distance extremes in [R59](plane-masses.md) are both supported on $e=|p|$, with possibly different coefficients. Can their weights be measured by the same experiment?

**Idea.** Use a fixed smooth nonnegative energy profile. Its third absolute moment is uniformly bounded by the local lower energy inequality and a first energy moment. This allows bounded height comparisons to determine its second moment. Each massless limit transfers to ordinary circles, where the Virasoro count fixes the coefficient independently of scale.

## 1. Comparing the second moments

**Inputs.** Use the diagram input and notation of [R57 §1](plane-energy.md), $d=2\cos\gamma$, $\gamma=\pi/(h+1)$, $h\ge3$, the crossing assumption from [A49](crossing-source.md) and [R53.1](cup-casimir.md) with bulk constant $f_{\rm bulk}$ and $c_h=1-6/(h(h+1))$. Fix a nonzero, real, nonnegative $\psi\in C^\infty_c(\mathbb R)$ and write $f=\psi^2$. For integers $q\ge N$ let $\omega_q$ be the ground state at length $q$, $X^q=X_{q,N}(f)$ and $H^q=H_{q,N}$. Only ratios $q/N\ge r_0$ are used here, with $r_0$ large enough to contain the support interval of $f$ with a margin on the circle. Write $X^q_{\rm b}$ for the operator obtained by using $f_{\rm bulk}$ in place of $\Lambda_q/q$ in $X^q$.

**Output R62.1.** There is $C_f<\infty$ independent of $N,q$ with
$$
        \omega_q(|X^q|^3)+\omega_q(|X^q_{\rm b}|^3)\le C_f .          \tag{1}
$$
For any sequence $N\to\infty$, $M/N\to\infty$,
$$
  \lim_{r\to\infty,\ r\in\mathbb N}
       \limsup_N\left|\omega_M((X^M)^2)-
                         \omega_{rN}((X^{rN})^2)\right|=0.            \tag{2}
$$

**⟨1⟩1.** For $T>\sup f$ there is $C_0$ independent of both sizes with
$$
                        -C_0\le X^q\le C_0+T H^q .
$$

**Proof.** Apply [R38.1 (1)](cup-energy-inequality.md) at length $q$ to the arrays sampled from $f$ and $T-f$, using the periodised $f$. Multiply the inequalities by $\lambda_0 N/q$. Their left sides add to $T H^q$. The square roots of the two arrays sample smooth periodic functions given by the copies of $\psi$ and the positive square root of the complement. Their differences are $O_f(1/N)$ at only $O_f(N)$ cells and zero elsewhere, with constants also depending on fixed $T$. Multiplication by $N$ leaves a bounded cost.

**⟨1⟩2.** Inequality (1) holds.

> **⟨2⟩1.** For $Z=X^q+C_0$ one has $\omega_q(Z^3)\le C_1$.
>
> **Proof.** Use $0\le Z\le2C_0+T H^q$ from step 1 on $Z\Omega_q$. Its norm and first $H^q$ moment are uniformly bounded by R57.1 and $H^q\Omega_q=0$. Since $\omega_q(Z^3)=\langle Z\Omega_q,Z Z\Omega_q\rangle$, this gives the bound.
>
> **⟨2⟩2.** The scalar change $X^q_{\rm b}-X^q$ has absolute value at most $C_2(N/q)^2$.
>
> **Proof.** R53.1 gives $|\Lambda_q/q-f_{\rm bulk}|\le C/q^2$. The sum of the sample magnitudes is $O_f(N)$ and the prefactor is $\lambda_0 N$.
>
> **⟨2⟩QED.** Both operators are $Z$ minus a uniformly bounded scalar. Use the scalar inequality $|a+b|^3\le4(|a|^3+|b|^3)$ in spectral calculus and ⟨2⟩1.

**⟨1⟩3.** For fixed integer $r\ge r_0$ and $D>1$,
$$
 \limsup_N\left|\omega_M((X^M_{\rm b})^2)-
                         \omega_{rN}((X^{rN}_{\rm b})^2)\right|
                  \le C_3 D^2 r^{-\eta}+2C_f/D ,
$$
with $\eta>0$ from [A87.1](distant-vacuum.md).

**Proof.** Both bulk-subtracted operators represent one common self-adjoint diagram word on $O_f(N)$ cells, including the end bonds. Enlarge $r_0$ if necessary. In the word algebra replace its square by the function $\min(x^2,D^2)$ of the word. Dividing by $D^2$ gives a contraction and the same function in both actions. Apply A87.1 with the shorter length eventually $rN$. On each ring the omitted expectation is at most $D^{-1}\omega_q(|X^q_{\rm b}|^3)$ by scalar comparison. Use (1).

**⟨1⟩QED.** By step 2 and its scalar estimate the change in either second moment when returning from the bulk to the ground subtraction is $O_f((N/q)^2)$ by Cauchy–Schwarz. This costs $O_f(r^{-2})$ after the size limsup. In step 3 let $r$ increase at fixed $D$, then let $D$ increase. This proves (2).

## 2. Fixing both extreme weights

**Inputs.** Keep §1. Use [R58.2](plane-cone.md), R59 §§2–3, [R60.1](plane-wave.md) and [R61.3](virasoro-growth.md) at the same time unit and height path.

**Output R62.2.** For every sequence with $N,M/N\to\infty$ the measures R57.1 (1) satisfy
$$
        \nu_{M,N}\ \longrightarrow\
             \frac{c_h}{12}|p|^3\,dp\,\delta_{|p|}(de)                 \tag{3}
$$
vaguely, and R57.1 (3) holds with this limit.

**⟨1⟩1.** Suppose first that the sequence has limit $C_*|p|^3\,dp\,\delta_{|p|}(de)$ for some $C_*\ge0$. At each fixed integer $r\ge r_0$,
$$
    \lim_N\omega_{rN}((X^{rN})^2)
      = \frac{c_h}{12r^4}\sum_{m\in\mathbb Z}
                          |\widehat f(m/r)|^2(|m|^3-|m|).              \tag{4}
$$

**Proof.** By R60.1, the R33 wave test holds at lengths $rN$. Hence R61.3 gives the limiting mode norms there. Use R57.1 (5), orthogonality of the different principal momenta and convergence of each sampled coefficient to $\widehat f(m/r)$. Its step 1 bounds the squared norms by $C|m|^3$ uniformly, and step 3 gives rapid coefficient decay at fixed $r$. Dominated summation gives (4).

**⟨1⟩2.** The coefficient in step 1 must be $C_*=c_h/12$.

**Proof.** For the same fixed $f$, put $I_f=\int_{\mathbb R}|p|^3|\widehat f(p)|^2\,dp$. It is finite and strictly positive by rapid decay and $\widehat f(0)>0$. The right side in (4) tends to $(c_h/12) I_f$ as $r\to\infty$ by Riemann summation on the grid $m/r$. The linear part is $O_f(r^{-2})$ by the analogous sum with $|p|$. The long-ring value tends to $C_* I_f$ by R57.1 (3). Apply (2) to equate them and divide by $I_f$.

**⟨1⟩3.** Every vague limit on arbitrary sequences has mass measure $(c_h/12)\delta_0$ in R59.2.

**Proof.** By R57.1 and R58.2 each limit satisfies R59.2. For its finite positive mass measure $\rho$, R59.3 produces two sequences as in step 1, with coefficients $\rho([0,\infty))$ and $\rho(\{0\})$. Step 2 applies separately to each. Thus the two values agree and equal $c_h/12$, leaving no positive mass on $(0,\infty)$.

**⟨1⟩QED.** Substitute step 3 into R59.2 (3). Every subsequence admits a further limit by R57.1 and every such limit equals (3). Apply the convergence of pairings in R57.1 on these further subsequences as well.

**Scope.** The equality concerns the surviving spectral weight of the energy on the vacuum. No equality for the raw finite first moment is needed.
