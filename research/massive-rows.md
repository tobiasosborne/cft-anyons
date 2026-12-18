# Can fixed-flux six-vertex estimates control a square torus?

*18 December 2026. R72, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Above loop value two, the exact difference in pressures for two fixed arrow fluxes is known in the infinite-width limit. Can we handle the sum over fluxes and keep the error smaller than an interface free energy on comparable periods?

**Idea.** Use the counting function of the central Bethe roots as a periodic quadrature coordinate. Separately, a reflection of the resolved arrows turns a statement for one fixed flux into a bound for all larger fluxes.

## 1. The central row

**Inputs.** Let $\delta=2\cosh\lambda>2$, $c=2\cosh(\lambda/2)$ and $\Delta=1-c^2/2=-\cosh\lambda$. On an even periodic row of length $N$ take the six-vertex weights $a=b=1,c$ and the real symmetric transfer $V_N$ in [Duminil-Copin, Gagnebin, Harel, Manolescu and Tassion (DGHMT), (1.5), p. 5](https://arxiv.org/pdf/1611.09877#page=5). Write $V_{N,r}$ for its block with $N/2-r$ up arrows, $\Lambda_r(N)$ for its Perron root. Reversing all arrows exchanges $r,-r$.

Use the following results of DGHMT for large $N\in4\mathbb N$, $n=N/2$. Here and below $\lambda$ is fixed.

- [The logarithmic equation on p. 6, (1.9) on p. 7 and Theorem 2.3 on p. 11](https://arxiv.org/pdf/1611.09877#page=6) supply strictly increasing symmetric roots $p_j\in(-\pi,\pi)$, $1\le j\le n$, with
$$
      Np_j+\sum_{l=1}^n\Theta(p_j,p_l)=2\pi I_j,\qquad
                   I_j=j-(n+1)/2.
$$
- [Proposition 2.1, footnote 5 and (2.2), pp. 8–9](https://arxiv.org/pdf/1611.09877#page=8) and [Theorem 2.6, p. 14](https://arxiv.org/pdf/1611.09877#page=14) give the change of variable $p=k(\alpha)$, $k(0)=0$, $k(\pm\pi)=\pm\pi$, and the weak limit of $N^{-1}\sum_j\delta_{\alpha_j}$ for $\alpha_j=k^{-1}(p_j)$. Use $P_s(\alpha)=\sinh(s)/(\cosh(s)-\cos\alpha)$, $k'=P_\lambda$ and $\partial_\alpha\Theta(k(\alpha),k(\beta))=-P_{2\lambda}(\alpha-\beta)$. Write $R(\alpha)d\alpha$ for this limit, so $R$ here is the density of mass $1/2$, and
$$
    R>0,\qquad 2\pi R(\alpha)=P_\lambda(\alpha)
                  -\int_{-\pi}^\pi P_{2\lambda}(\alpha-\beta)R(\beta)\,d\beta.
$$
- [Theorem 3.1 and (3.1), p. 17](https://arxiv.org/pdf/1611.09877#page=17), [Corollary 3.4, p. 20](https://arxiv.org/pdf/1611.09877#page=20) and [the proof of (1.6), p. 23](https://arxiv.org/pdf/1611.09877#page=23) give
$$
  \Lambda_0(N)=2\prod_{j=1}^n |M(e^{ip_j})|,\qquad
                      M(z)=1-\frac{c^2}{1-z}.
$$

**Output R72.1.** There is $b>0$ depending only on $\lambda$ such that
$$
    \log\Lambda_0(N)=Nf+O(e^{-bN})\quad(N\in4\mathbb N),\qquad
    f=\lim_{N\in4\mathbb N,\ N\to\infty} N^{-1}\log\Lambda_0(N).       \tag{1}
$$
The value of $f$ is [DGHMT Theorem 1.3 (1.6), p. 5](https://arxiv.org/pdf/1611.09877#page=5).

**⟨1⟩1.** Define
$$
 Z_N(\alpha)=\frac{1}{2\pi}\left(k(\alpha)+
           \frac1N\sum_{j=1}^n\Theta(k(\alpha),p_j)\right),\qquad
 Z(\alpha)=\int_0^\alpha R(\beta)\,d\beta.
$$
Both functions are odd. Their derivatives are periodic and $Z_N'\to R$ uniformly on the real circle. Each sends $[-\pi,\pi]$ onto $[-1/4,1/4]$ bijectively for large $N$.

**Proof.** Use (1.8) of DGHMT with its continuous branch at zero, symmetry of the roots and oddness of $k$. The limiting measure is symmetric. The exact formula
$$
          2\pi Z_N'(\alpha)=P_\lambda(\alpha)
                 -\frac1N\sum_j P_{2\lambda}(\alpha-\alpha_j)         \tag{2}
$$
gives uniform convergence by the weak limit and uniform continuity of the kernel on the compact circle. The integral of each $P_s$ is $2\pi$, so the derivative integrates to $1/2$. Positivity follows uniformly from the positive continuous limit.

**⟨1⟩2.** The inverse lifts $A_N=Z_N^{-1}$ and $A=Z^{-1}$ are holomorphic with uniformly bounded derivatives on a common strip about the real axis. Each satisfies $A_N(x+1/2)=A_N(x)+2\pi$, and likewise for $A$.

> **⟨2⟩1.** There are $m>0$ and $a>0$ with $\operatorname{Re} Z_N'\ge m$ and $\operatorname{Re} Z'\ge m$ on $|\operatorname{Im}\alpha|\le a$, for all large $N$.
>
> **Proof.** Equation (2) and the limiting equation extend to a strip strictly inside $|\operatorname{Im}\alpha|<\lambda$ with bounded first and second derivatives of the primitives. Use step 1 and decrease the strip width.
>
> **⟨2⟩2.** On this strip $|Z_N(u)-Z_N(v)|\ge m|u-v|$, also for $Z$.
>
> **Proof.** Integrate the derivative on the segment and take the real part after division by $u-v$ for distinct endpoints.
>
> **⟨2⟩QED.** The image contains a disk of radius $ma/2$ about every real value. Indeed the circle of radius $a/2$ around its real preimage maps outside that open disk by substep 2, and the argument principle gives a preimage throughout the disk. Use injectivity, the inverse derivative bound and periodicity of the derivatives with integral $1/2$.

**⟨1⟩3.** For some $b_1>0$, $\|Z_N'-R\|_\infty=O(e^{-b_1N})$ on the real line.

> **⟨2⟩1.** In (2) the discrete sum including $1/N$ can be replaced by $\int_{-\pi}^\pi P_{2\lambda}(\alpha-v)Z_N'(v)\,dv$ with uniform error $O(e^{-b_1 N})$.
>
> **Proof.** The roots are $A_N(I_j/N)$, the images of the $n$ equal subinterval midpoints of $[-1/4,1/4]$. The function $P_{2\lambda}(\alpha-A_N(x))$ is $1/2$-periodic and uniformly bounded in a fixed strip in $x$ for real $\alpha$ by step 2 after decreasing the width. Integrating a Fourier coefficient on a parallel line inside that strip bounds it by $C e^{-b_2|l|}$ at frequency $l$, with $b_2>0$. Averaging on the midpoints kills all nonzero frequencies except multiples of $n$. Sum the geometric tail, multiply by $1/2$ and substitute $x=Z_N(v)$.
>
> **⟨2⟩2.** With $D=Z_N'-R$ and $K$ convolution by $P_{2\lambda}$ for normalised circle measure, $\|(1+K)D\|_\infty=O(e^{-b_1N})$.
>
> **Proof.** Subtract the limiting equation from (2) using substep 1.
>
> **⟨2⟩QED.** The Fourier eigenvalues of $K$ are $e^{-2\lambda|l|}$ by the geometric series. Thus $\|D\|_2\le\|(1+K)D\|_2$. The smooth kernel bounds $\|KD\|_\infty$ by a constant times $\|D\|_2$. Apply substep 2 again.

**⟨1⟩4.** Write $p_N(x)=k(A_N(x))$, $p(x)=k(A(x))$ and
$$
     h_N(x)=\log|2\sin(2\pi x)M(e^{ip_N(x)})|.
$$
Use the continuous value at zero and define $h$ with $p$ in place of $p_N$. The $h_N$ are uniformly bounded and holomorphic after continuation to a fixed strip. On the real line $\|h_N-h\|_\infty=O(e^{-b_1N})$.

> **⟨2⟩1.** The functions
> $$
>    4\sin^2(2\pi x)M(e^{ip_N(x)})M(e^{-ip_N(x)})
> $$
> extend as uniformly bounded periodic holomorphic functions in some fixed strip, bounded away from zero there for large $N$.
>
> **Proof.** The inverses in step 2 are uniformly Lipschitz on a smaller strip. The map $k$ extends there after composition since its derivative is $P_\lambda$. The real functions $p_N$ have derivatives between fixed positive constants by (2) and step 1. On the fundamental interval the only real pole is at zero. In a fixed complex disk there $p_N(x)/x$ stays bounded above and away from zero by the uniform second derivative bound and $p_N(0)=0$. This cancels both simple poles. Off a smaller disk the real arguments stay away from those poles and $M$ has no unit-circle zero since $c>2$. Uniform derivative bounds on a smaller strip give the same separation there.
>
> **⟨2⟩2.** On the fundamental real interval $|p_N(x)-p(x)|\le C|x|e^{-b_1N}$.
>
> **Proof.** Integrate step 3 from zero to $A(x)$, apply the uniform inverse Lipschitz bound and use $|A(x)|\le C|x|$. Then apply $k$.
>
> **⟨2⟩QED.** The functions of substep 1 are positive on the real axis with a uniform lower bound. On a smaller strip they have positive real part by the uniform derivative bound. Half their principal logarithm extends $h_N$. The real derivative of $\log|M(e^{iy})|$ is $O(1/|y|)$ for $0<|y|\le\pi$. Use substep 2 and the lower bound on $|p_N(x)|,|p(x)|$ by a constant times $|x|$.

**⟨1⟩5.** The finite leading factor two in the eigenvalue cancels the logarithmic singularity exactly.

**Proof.** Since $n$ is even the numbers $e^{4\pi i I_j/N}$ are the $n$ roots of $z^n=-1$. Evaluate the polynomial at one. Thus $\prod_j|2\sin(2\pi I_j/N)|=2$, and $\log\Lambda_0(N)=\sum_j h_N(I_j/N)$.

**⟨1⟩QED.** Use the midpoint estimate of step 3 on $h_N$ and the real estimate of step 4. After decreasing the positive exponent this gives $N\int_{-1/4}^{1/4}h(x)\,dx+O(e^{-bN})$. Step 5 and the defining limit of $f$ give (1).

## 2. Ordering the fluxes

**Inputs.** Keep the real six-vertex row above for even $N\ge4$. Use the orientation resolution in [DGHMT Lemmas 3.11–3.12 and Figure 8, p. 31](https://arxiv.org/pdf/1611.09877#page=31). At each vertex pair adjacent edges in one of the two planar ways, and orient the resulting loops. Each quarter turn contributes $e^{\lambda/4}$ or $e^{-\lambda/4}$ according to its sign. Summing compatible resolutions gives the local arrow weight. In particular each contractible loop summed over orientations contributes $\delta$, each essential loop contributes two, and reversing an essential loop leaves the weight unchanged.

**Output R72.2.** For $0\le s\le r\le N/2$,
$$
                  \Lambda_r(N)\le\Lambda_s(N).                         \tag{3}
$$
For each fixed integer $r_*>0$ and large $N\in4\mathbb N$ depending on $r_*,\lambda$ this gives
$$
 \log\frac{\Lambda_0(N)}{\Lambda_r(N)}
       \ \ge\ \frac{\kappa}{2}\min(r,r_*),\qquad
 \kappa=\lambda+2\sum_{j\ge1}\frac{(-1)^j}{j}\tanh(j\lambda)>0          \tag{4}
$$
for $0\le r\le N/2$.

**⟨1⟩1.** For even $M$ put $Z_r(N,M)=\operatorname{Tr}V_{N,r}^M$. Cut the resolved torus horizontally along the seam between two rows. Some class of strips with fixed arrows there and fixed pairing of the $2N$ boundary ends has weight at least $Z_r(N,M)/C_N$ where $C_N$ does not depend on $M$.

**Proof.** Keep the positions of both copies of each cut edge. The data are a binary arrow string and a matching of a fixed finite set, ignoring winding around the cylinder. Interior loops are unrestricted. The resolution weights are positive and their sum is the trace.

**⟨1⟩2.** Place any strip of this class below the time reflection of another, reversing all arrows in the reflected strip. The result is a resolved torus of periods $N,2M$ with product weight and at least $2r$ essential loops of the majority time orientation crossing the seam exactly once.

> **⟨2⟩1.** Both seams match arrows and the two partial weights multiply.
>
> **Proof.** Reflection and reversal together preserve vertical arrow directions. Each operation changes the sign of a turn, so their combination preserves every local weight.
>
> **⟨2⟩2.** An arc between opposite boundary circles in the first strip joins its reflected partner at both ends and forms one loop of time winding $+1$ or $-1$.
>
> **Proof.** The matching agrees, including the endpoint positions. The joined pair crosses each seam once. Arcs returning to the same boundary join another returning arc and have zero signed crossing number there. A loop inside a strip has no time winding.
>
> **⟨2⟩QED.** At the seam the signed excess in the majority direction is $2r$. Count it by substep 2.

**⟨1⟩3.** Reversing $r-s$ of these majority loops maps each pair of strips to a resolved configuration in flux $s$ with unchanged weight and multiplicity at most $2^N$.

**Proof.** Choose the loops by the order of their seam intersections. Each reversal lowers the excess by two and preserves weight by the input. All changed loops touch the seam and the resolution is unchanged. The set of reversed loops can be specified by a subset of at most $N$ loops. Undoing the reversals and cutting at the two seams recovers both original strips.

**⟨1⟩QED.** Steps 1–3 give $Z_r(N,M)^2\le C_N^2 2^N Z_s(N,2M)$. Take $2M$-th roots at fixed $N$ and send even $M$ to infinity. The even trace roots tend to the spectral radii by symmetry of the row. This proves (3). For (4) use [DGHMT Theorem 1.3 (1.7), p. 5](https://arxiv.org/pdf/1611.09877#page=5) for $1\le r\le r_*$ and [equation (4.4), p. 43](https://arxiv.org/pdf/1611.09877#page=43) for positivity. Then use (3) beyond $r_*$.

**Scope.** The constants are for each fixed $\delta>2$. No claim of uniformity as $\delta$ decreases to two or of a gap inside a fixed arrow block is made.
