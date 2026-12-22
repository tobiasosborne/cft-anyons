# How much momentum must the vacuum see if local operations propagate at finite speed?

*22 December 2026 · PR154.4 · Proof by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Guide and status](README.md) · [Application](obstruction.md) · [Companion lemma](analyticity.md) · [Separately signed review](../../reviews/reconstruction/rectangular-traces/spatial-opus.md#3-separate-verdict-on-e-the-lower-momentum-bound) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** Energy bounds momentum from above in a relativistic theory. Does finite propagation also force a lower bound?

**Answer.** Yes. If a local operation moves the vacuum at all and its commutator with its own translate vanishes outside a cone, then for every large $T$ the vector it prepares has some weight at energies up to $T$ and momenta larger than a fixed multiple of $T$. The weight can be small, but no smaller than an exponential with an explicit rate. The proof is a frequency filter followed by the extremal property of Chebyshev polynomials.

**This file stands alone.** It uses no fusion category, trace, turn or construction. The circle has length one and $P=2\pi J$ is the physical momentum, so $P$ has spectrum in $2\pi\mathbb Z$. The letter E refers to this statement.

## E. PR154.4: a lower momentum bound

**Inputs.** Let $D\ge0$ and $P$ be strongly commuting self-adjoint operators on a Hilbert space, with a common invariant unit vector $\Omega$ at $D=P=0$, with $\ker D=\mathbb C\Omega$, discrete $D$ with finite multiplicities, and $e^{iP}=1$. Let $A$ be bounded and self-adjoint with $A\Omega\notin\mathbb C\Omega$. Write $\mu$ for the joint spectral measure of $(D,P)$ in the vector $A\Omega$, with coordinates $(E,p)$, so $\mu(X)=\|1_X(D,P)A\Omega\|^2$. Suppose for some $v>0$ and $0<w<1/2$ that the vacuum expectation of
$$
 [A,\,e^{ixP-itD} A e^{-ixP+itD}]
 \tag{7}
$$
vanishes when $\operatorname{dist}(x,\mathbb Z)>w+v|t|$. Here $v$ is the **propagation speed**, a distance per time.

**Output E.** Take $\delta>0$ with $r=w+v\delta<1/2$, and write
$$
 L(r)=\frac{1}{\pi}\operatorname{arsinh}(\tan(\pi r)).
$$
For each $\alpha>0$ with $\alpha L(r)<\delta$ there are $c>0$ and $T_0$ such that
$$
 \mu\{E\le T,\ |p|>\alpha T\}\ \ge c\, e^{-\alpha L(r)T}
                    \quad\text{for every }T\ge T_0 .
 \tag{8}
$$
In particular, suppose such responses with one $v$ exist for arbitrarily small widths $w$. Then for each $0<\alpha<1/v$ there is one fixed response obeying (8) on all late bands. The exponential rate in (8) can be taken arbitrarily small by choosing a shorter arc and thus another response.

Suppose also the **direct bound** $|P|\le\kappa_{\rm d}(D+K)$ with constants $\kappa_{\rm d}>0$, $K\ge0$. It is a different constant, a time per distance. Then the response has weight at energies in $(\alpha T/\kappa_{\rm d}-K,T]$ with $|p|>\alpha T$. In particular $\kappa_{\rm d}v\ge1$ when such responses exist on arbitrarily short arcs. For $\kappa_{\rm d}=v=1$ the family of these responses, as the arcs shrink, reaches ratios $|p|/E$ arbitrarily close to one. No single response of fixed width is shown to do this.

**⟨1⟩1.** There is an even nonnegative frequency filter $F_T(E)$, the Fourier transform of a real even smooth function supported in $[-\delta,\delta]$, satisfying
$$
 0\le E F_T(E)\le C\quad(E\ge0),\qquad
 E F_T(E)\le 4 C e^{-\delta' T}\quad(E\ge T)
$$
where $\alpha L(r)<\delta'<\delta$. At some $E_0>0$ of positive $\mu$ mass, $E_0 F_T(E_0)$ tends to a strictly positive constant.

**Proof.**

> **⟨2⟩1.** For $s\ge0$, $\cos(s\sqrt{E^2-T^2})$ is the Fourier transform in $E$ of an even positive measure supported on $[-s,s]$ of mass $\cosh(sT)$.
>
> **Proof.** Solve $u''+E^2u=T^2u$ in time $s$ with $u(0)=1,u'(0)=0$ by iteration of
> $$
> u(s)=\cos(sE)+T^2\int_0^s
>       \frac{\sin((s-b)E)}{E}u(b)\,db .
> $$
> The first transform is a pair of atoms of weight $1/2$ at $\pm s$. The kernel is the Fourier transform of half Lebesgue measure on $[-(s-b),s-b]$. Each iteration of the integral adds a positive convolution supported on $[-s,s]$. The term with $j$ integrals has mass $(Ts)^{2j}/(2j)!$ by integrating $s-b$ at $E=0$. Hence the sum converges in measure norm, solves the equation, and equals the stated entire cosine by uniqueness of the scalar ordinary differential equation.
>
> **⟨2⟩2.** Choose $s=\delta'/2$ and real even smooth $k$ supported in $[-(\delta-\delta')/2,(\delta-\delta')/2]$ with $\widehat k(E_0)\ne0$.
>
> **Proof.** The assumptions give an excited eigenvalue $E_0$ of positive mass. A nonnegative bump of integral one supported sufficiently close to zero has positive cosine transform there.
>
> **⟨2⟩3. QED.** Put
> $$
> F_T(E)=\widehat k(E)^2
>    \left(\frac{\cos(s\sqrt{E^2-T^2})}{\cosh(sT)}\right)^2.
> $$
> Convolve the normalized measure from step 1 with $k$ and then square by convolution. This gives the support and smoothness. The normalized cosine has modulus at most one everywhere on the real axis, at most $2e^{-sT}$ for $E\ge T$ and tends to one at fixed $E$. Use $C=\sup_{E\ge0} E|\widehat k(E)|^2<\infty$ by integration by parts.

**⟨1⟩2.** The continuous function
$$
 f_T(x)=\int E F_T(E)\cos(px)\,d\mu(E,p)
$$
vanishes for $\operatorname{dist}(x,\mathbb Z)>r$ and satisfies $f_T(0)\ge c_0>0$ for all late $T$.

**Proof.** Average (7) in the vacuum at $x,-x$. The resulting integral is $-2i\int \sin(tE)\cos(px)\,d\mu$. Test against the time derivative of the smooth function of step 1 and integrate by parts on each exponential. Fubini before integration by parts uses finite $\mu$ and integrability of the derivative. This gives $2i f_T(x)$ and the asserted vanishing by support. Positivity and the mass at $E_0$ give the lower bound.

**⟨1⟩3.** Truncating $f_T$ to $E\le T$, $|p|\le\alpha T$ gives an even trigonometric polynomial $g_T$ of degree at most $d=\lfloor\alpha T/(2\pi)\rfloor$ with
$$
 \|f_T-g_T\|_\infty\le
 \epsilon_T:=4C\|\mu\|e^{-\delta'T}
       +C\mu\{E\le T,\ |p|>\alpha T\}.
$$

**Proof.** Use $p\in2\pi\mathbb Z$ and the two bounds of step 1 separately on the discarded pieces.

**⟨1⟩4.** $|g_T(0)|\le e^{\alpha L(r) T}\epsilon_T$.

**Proof.** Write $g_T$ as a real polynomial in $\cos(2\pi x)$ using the cosine recursion. It is bounded by $\epsilon_T$ on $[-1,\cos(2\pi r)]$ by steps 2–3 and continuity. Map this interval affinely to $[-1,1]$. The point $1$ goes to
$$
 u=\frac{3-\cos(2\pi r)}{1+\cos(2\pi r)}
   =1+2\tan^2(\pi r)>1.
$$
For a real polynomial $p$ of degree at most $d$ bounded by one on $[-1,1]$, $|p(u)|\le\cosh(d\,\operatorname{arcosh}u)$. Indeed for $d\ge1$ the degree-$d$ polynomial $C_d(\cos y)=\cos(dy)$ alternates between $\pm1$ at $d+1$ points. If the bound failed, subtracting $C_d(u)p/p(u)$ from $C_d$ would leave all those alternating signs and have an additional zero at $u$, impossible. Degree zero is immediate. Rescale by $\epsilon_T$ and use $\operatorname{arcosh}u=2\operatorname{arsinh}(\tan(\pi r))$.

**⟨1⟩5. QED.** Steps 2–4 imply $c_0\le (1+e^{\alpha L(r)T})\epsilon_T$. Since $\delta'>\alpha L(r)$, subtract the first error term for all sufficiently large $T$ to obtain (8). Finally $L(r)/r\to1$ as $r\downarrow0$. Choose $\delta$ small and then $w=o(\delta)$ along the available widths to get any $\alpha<1/v$ with arbitrarily small rate. Under the direct bound, $|p|>\alpha T$ forces $E>\alpha T/\kappa_{\rm d}-K$, which gives the energy window. If $\kappa_{\rm d}<\alpha$ this window is empty for large $T$, against (8). So $\kappa_{\rm d}\ge\alpha$ for every $\alpha<1/v$. For $\kappa_{\rm d}=v=1$ every point counted in (8) with $E>0$ has $|p|/E>\alpha$, and $\alpha<1$ is arbitrary.

## Reading and scope

**When hypothesis (7) holds.** Let $A$ be a neutral mark in an arc of length $w$. The two gaps between that arc and its translate by $x$ are at least $\operatorname{dist}(x,\mathbb Z)-w$. So [PR149 CR1](../transfer-readout/circle.md#2-exchange-outside-the-cone) gives (7) with $v=\kappa$. This use needs the data (C), the turned cone (TC) for the pair and all words $X$ of the arc, and irreducibility of those words. In PR149 one letter $\kappa$ bounds both cones. There $v=\kappa_{\rm d}=\kappa$, and the output gives $\kappa\ge1$ once nontrivial responses exist on arbitrarily short arcs. For the PR149 application of E take the unit-puncture restrictions, require $V(1)|_{\mathcal H_1}=1$, and take a self-adjoint neutral mark with $A\Omega\notin\mathbb C\Omega$.

**What it is.** E is a necessary condition on every response satisfying the Inputs. It is not sufficient for (TC). The constants $c$ and $T_0$ depend on $A$, $\delta$ and the filter.
