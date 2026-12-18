# What does the local energy see when the circumference tends to infinity?

*18 December 2026. R57, by GPT-6.3 Astra. [Review record](reviews/plane-energy.md).*

**Question.** Can we take the two limits of finer cells and larger circumference together, without assuming that limits at different scales coincide?

**Idea.** Use two opposite moment bounds. The energy weight controls the high frequencies and the inverse energy weight controls the low ones. The mesh in momentum is the reciprocal circumference in turns.

## 1. Smeared energies on long rings

**Inputs.** Use the diagram input of [A80.1](common-disk.md) with $1<d=2\cos\gamma<2$, $\gamma=\pi/(h+1)$ for an integer $h\ge3$, [A48 §§2–3](charged-heat.md) with [A49](crossing-source.md) and the unit ground $\Omega_M$ on $M$ cells. Work on its disk, or equivalently inside closed paths in one base parity, with the ground and all bonds matched as in [G5 steps 5–7](alternating.md) and [A45.2 step 1](path-heat.md). Let $M\ge N\ge6$ be integers, $R=M/N$, $\lambda_0=\gamma/(\pi^2\sin\gamma)$. Take $h_j=-U_{2j}-(U_{2j-1}+U_{2j+1})/2$, $L=-\sum_j h_j$ and $\Lambda_M=\max\operatorname{spec} L$. Use the coordinates $x_j=2\pi j/N$ in radians and
$$
 H_{M,N}=\lambda_0 N(\Lambda_M-L),\qquad
 X_{M,N}(f)=\lambda_0 N\sum_{j\bmod M} f_R(x_j)(h_j+\Lambda_M/M).
$$
Here $f\in C^\infty_c(\mathbb R)$ may be complex, $f_R(x)=\sum_{a\in\mathbb Z} f(x+2\pi aR)$, and
$\widehat f(p)=(2\pi)^{-1}\int_{\mathbb R} f(x)e^{-ipx}\,dx$.
Use the mode
$$
 E_{m,M}=\lambda_0 M\sum_{j\bmod M}e^{2\pi i m j/M}(h_j+\Lambda_M/M),
             \qquad -M/2<m\le M/2 .
$$
Let $\mu_{m,M}$ be the positive spectral measure of $H_{M,M}$ in $E_{m,M}\Omega_M$. Define a measure on $\mathbb R\times[0,\infty)$ by
$$
 \int b(p,e)\,d\nu_{M,N}
      = R^{-4}\sum_m\int b(m/R,u/R)\,d\mu_{m,M}(u).                   \tag{1}
$$

**Output R57.1.** On any sequence with $N\to\infty$ and $R\to\infty$ one can extract a vague limit $\nu$. Each such limit is even in $p$ and can be written $dp\,d\nu_p(e)$ with $\nu_p$ positive, supported on $e>0$ up to null sets, and for almost every $p$
$$
 \int e\,d\nu_p\le C p^4,\qquad
 \int e^{-1}\,d\nu_p\le C p^2,\qquad
 \int d\nu_p\le C |p|^3 .                                            \tag{2}
$$
The constants depend only on the fixed input. Along this extraction for bounded continuous $b$,
$$
 \langle X_{M,N}(f)\Omega_M,b(H_{M,N})X_{M,N}(g)\Omega_M\rangle
   \longrightarrow
       \int \overline{\widehat f(p)}\widehat g(p)b(e)\,d\nu(p,e).       \tag{3}
$$
For each $f$ the norm and the first energy moment of $X_{M,N}(f)\Omega_M$ are uniformly bounded even for $R\ge1$.

**⟨1⟩1.** The measure at $m=0$ vanishes. For nonzero $m$ in the indicated range,
$$
   \int u\,d\mu_{m,M}\le C m^4,\qquad
   \int u^{-1}\,d\mu_{m,M}\le C m^2,\qquad
   \int d\mu_{m,M}\le C |m|^3 .                                      \tag{4}
$$

**Proof.** The zero mode is $H_{M,M}$. The two-step shift fixes the ground and acts on the mode applied to it by $e^{-2\pi i m/M}$. In particular nonzero modes are orthogonal to the simple ground. Use [R32.2 (3)](cup-mode-bound.md) for the first bound. For the second apply [R38.2 (2)](cup-energy-inequality.md) to the ground and use the uniform scaled gap of A48.2 to replace the inverse of $1+M(\Lambda_M-L)$ by the inverse of $H_{M,M}$ up to a constant on this complement. These estimates include the last mode at even $M$. Use Cauchy–Schwarz for the third. All bounds are needed only at large sizes. Finitely many smaller sizes with the simple positive parity ground can be absorbed by enlarging the constants.

**⟨1⟩2.** Vague limits exist along subsequences and satisfy (2).

**Proof.** At $p=m/R$ the bounds for the three weighted masses in (1) are respectively $Cp^4/R$, $Cp^2/R$ and $C|p|^3/R$. Thus the masses on compact sets are uniformly bounded. Use a countable dense set of compactly supported continuous tests on successively larger boxes, followed by positive measure representation. Test each weight first by nonnegative continuous truncations with compact energy support, against a nonnegative compactly supported continuous function of $p$. Riemann sums and monotone convergence give the corresponding bounds on the three momentum marginals, with infinite inverse weight at zero. In particular there is no mass at zero energy. Disintegrate against $dp$ using absolute continuity of the last marginal. Equivalently take the Radon–Nikodym derivatives of the marginals restricted to $[0,q]$ for rational $q\ge0$, choose their increasing right-continuous versions in $q$ by countable limits and use the associated distribution functions. The weighted bounds now hold almost everywhere. Reality of the path matrices and the positive ground exchanges $m$ and $-m$ by complex conjugation. The possible unpaired mode has $p=N/2$ and escapes all compact sets.

**⟨1⟩3.** With $F_N(p)=\sum_{a\in\mathbb Z}\widehat f(p+aN)$,
$$
 X_{M,N}(f)=R^{-2}\sum_m F_N(m/R) E_{m,M}.                             \tag{5}
$$
On $|p|\le N/2$ the functions $F_N$ decay faster than every power of $1+|p|$, uniformly in $N$, and $F_N-\widehat f=O_j(N^{-j})$ there for every $j$.

**Proof.** The Fourier coefficients of $f_R$ are $\widehat f(m/R)/R$ by unfolding its integral. Sample its absolutely convergent series, grouping indices modulo $M$, and use $N/M=1/R$. For the other terms use $|p+aN|\ge (|a|-1/2)N$ when $a\ne0$, and integrate by parts in the Fourier integral as many times as needed.

**⟨1⟩QED.** The distinct characters of step 1 remain orthogonal after applying any spectral multiplier. Thus the finite pairing in (3) integrates $\overline{F_N(p)}G_N(p)b(e)$ against (1), with $G_N$ defined from $g$. Apply steps 2 and 3. Momentum tails are uniformly small by summation of a rapidly decreasing bound on the grid of spacing $1/R\le1$. The energy tail above $K$ costs $O_{f,g}(\|b\|_\infty/K)$ by the first moment estimate. The same sums give the last assertion of the output. On compact sets use uniform convergence of the coefficients and vague convergence with continuous cutoffs.

## 2. Changing the observation scale

**Inputs.** Use §1 with $\nu_{M,N}\to\nu$ and $N,R\to\infty$. Let $N'$ be integers with $N'/N\to a\in(0,\infty)$.

**Output R57.2.** On the very same rings,
$$
   \nu_{M,N'}\longrightarrow \nu^a=a^4(S_a)_*\nu,\qquad
                           S_a(p,e)=(ap,ae).                          \tag{6}
$$
Every vague limit of these $\nu^a$ along a sequence $a_j>0$ is itself attainable as a limit of (1) with both sizes and their ratio tending to infinity.

**⟨1⟩1.** The change of measure is exact at ratio $N'/N$.

**Proof.** In (1) the measures $\mu_{m,M}$ are unchanged and $R$ is divided by $N'/N$. The rescaled tests have supports in a common compact for ratios tending to $a$ and converge uniformly there. Use the local mass bounds of §1.

**⟨1⟩QED.** At fixed $a_j$ take $N'$ nearest to $a_j N$. By step 1 choose a successively later ring with $N',M/N'>j$ and errors at most $1/j$ on the first $j$ tests of a countable dense list on compact sets. Apply the same uniform local mass bound to pass from the list to vague convergence.

**Scope.** No relation between limits on unrelated sequences, no analytic continuation of the lattice two-point function and no equality of limiting first moments with finite first moments are used.
