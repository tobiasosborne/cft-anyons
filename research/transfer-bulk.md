# Does the strip upper bound have the right bulk derivative?

*18 December 2026. R47, by GPT-6.3 Astra. [Review record](reviews/transfer-bulk.md).*

**Question.** To read the conserved current one order below bulk, we need the derivative at the shift point with no error proportional to length. Can we fix it from one value on the middle of the strip?

**Idea.** Use the known six-vertex bulk free energy only at the symmetric point. There the loop weights of the path model and of the vertex model differ on the winding loops. Their number is at most of boundary order. The strip estimate and the mean inequality for a logarithm then transport the bulk equality to the edge derivative.

## 1. The middle of the strip

**Inputs.** Take [R45](path-transfer.md) and [R46](transfer-strip.md) with $n=2N$. Use the analytic bulk function $G$ of R46.2. Write $a=\sin(\gamma/2)$ and $c=\sin\gamma$. As an external input use Duminil-Copin, Kozlowski, Krachun, Manolescu and Tikhonovskaia, *On the six-vertex model's free energy*, [Figure 1, p. 2](https://arxiv.org/pdf/2012.11675#page=2), [equations (2), (5), p. 3](https://arxiv.org/pdf/2012.11675#page=3) and [Theorem 1, p. 4, equation (6)](https://arxiv.org/pdf/2012.11675#page=4). We use the ordinary periodic six-vertex partition sum with weights $(a,a,c)$ and even side lengths, with no restriction on arrow numbers. Its free energy per site at these weights is
$$
      F_{\rm six}=\log a+
           \int_0^\infty \frac{\tanh(\gamma t)\sinh((\pi-\gamma)t)}
                                    {t\sinh(\pi t)}\,dt.               \tag{1}
$$
Indeed their parameters are $\zeta=\gamma,\theta=\pi/2,r=a$, with $\Delta=-\cos\gamma$ in $(-1,1)$, and the integral over the full line there is even.

**Output R47.1.** There is a common eigenvector with $L$-eigenvalue $\Lambda_N=\max\operatorname{spec} L$, $S$-eigenvalue one and $T$-eigenvalue $t_n(u)$ satisfying
$$
                \lim_{n\to\infty}\frac{\log t_n(\gamma/2)}n
                             =F_{\rm six}=G(\gamma/2).                 \tag{2}
$$

**⟨1⟩1.** There is such a common eigenvector strictly positive on all closed walks, and $t_n(\gamma/2)>0$ is the spectral radius of $T(\gamma/2)$.

**Proof.** On each base parity all walks on a path are null by backtrack cancellation. Thus [G4 §3 step 2](graph-circle.md) gives a simple strictly positive top vector on that parity. The shift interchanges the two and preserves $L$, so their normalised positive sum is the unique shift-fixed line at that eigenvalue. Use R45.1 for commutation. The midpoint matrix is entrywise nonnegative and has a positive shift contribution at each input. A strictly positive eigenvector makes its eigenvalue the spectral radius by the weighted maximum norm.

**⟨1⟩2.** On an $n$ by $m$ torus, both even, the trace $\operatorname{Tr}T(\gamma/2)^m$ and the six-vertex partition sum differ by a factor between $\exp(-C(n+m))$ and $\exp(C(n+m))$.

> **⟨2⟩1.** Expand each face in R45 (1) into its two choices. Join the equal diagonal corners and round the two interface segments around the other corners. For a configuration with $l$ contractible and $e$ essential loops, the term after summing heights lies between $a^{nm}d^{l+e}$ and $2h\,a^{nm}d^{l+e}$.
>
> **Proof.** The product over the row of the fourth roots of
> $\psi_{a_j}\psi_{b_{j+1}}/(\psi_{b_j}\psi_{a_{j+1}})$
> equals one. Divide each face by its fourth root. In either choice the residual weight is $a$ times one factor $(\psi_{\rm inside}/\psi_{\rm outside})^{1/4}$ for each quarter turn about a corner. As in G4 §3 step 3 the net turns give the Euler characteristic powers of the region labels. A contractible loop therefore sums to $d$ on removing its inside, and an essential annulus has no residual factor. The colouring of the square grid is periodic since both lengths are even. The essential interfaces separate opposite colours and if present leave an alternating cycle of regions, so $e$ is even. Their remaining sum on one parity is the trace of the $e$-th adjacency power there, bounded between $d^e$ and $h d^e$ as in G4 by the Perron vector and evenness. With none, the remaining region can have any label of its parity. Sum the two base parities.
>
> **⟨2⟩2.** In the six-vertex sum the corresponding term is $a^{nm} d^l 2^e$.
>
> **Proof.** Orient each loop in either direction and assign to each left or right quarter turn the phase $e^{i\gamma/4}$ or $e^{-i\gamma/4}$ respectively. The total turning is a full turn with sign on a contractible simple loop and zero on an essential one. The latter follows by lifting to the flat cylinder with the loop's primitive period and comparing with a straight parallel circle beyond it, as in [A43.2 step 2](heat-gluing.md). Sum the orientations. Conversely the segments connect incoming to outgoing arrows at each vertex of the dual square grid. With two adjacent incoming arrows just one pairing is possible and the two turns cancel. With opposite incoming arrows the two pairings give sums of phases $2\cos(\gamma/2)$. Multiplying by $a$ gives exactly the six weights of Figure 1, with $2a\cos(\gamma/2)=c$ for types five and six. Summing all pairings for each arrow configuration proves the assertion.
>
> **⟨2⟩QED.** The loops are disjoint. Each essential loop crosses at least one of two fixed generators of the torus drawn along the grid edges through face corners. Each edge has one interface midpoint, so $e\le n+m$. Compare the two positive sums term by term.

**⟨1⟩3.** The first equality in (2) holds.

**Proof.** At fixed $n$, take $m\to\infty$ through even integers. The midpoint matrix is self-adjoint by R45.1, so the trace to the power $1/m$ tends to its spectral radius. Divide the log bounds of step 2 by $nm$ and let $n\to\infty$ through even integers. Use (1) and the iterated limit (5) of the cited paper.

**⟨1⟩4.** One has $G(\gamma/2)=F_{\rm six}$.

> **⟨2⟩1.** For $0<\operatorname{Re}v,\operatorname{Re}w<\pi$,
> $$
>  \log\sin v-\log\sin w =
>   \int_0^\infty \frac{\cosh((\pi-2w)t)-\cosh((\pi-2v)t)}
>                           {t\sinh(\pi t)}\,dt ,                       \tag{3}
> $$
> with the log branch real on the real interval.
>
> **Proof.** Expand $1/\sinh(\pi t)$ into its geometric series. The common numerator is $O(t^2)$ at zero and the full integrand is integrable at infinity on compact substrips, so termwise integration is allowed. Integrating each exponential difference divided by $t$ gives the log ratio, by differentiating in its parameter and fixing the constant at equal arguments. The resulting product for the exponentiated difference is
> $\prod_{j\ge0}(j\pi+v)((j+1)\pi-v)/((j\pi+w)((j+1)\pi-w))$.
> This is $\sin v/\sin w$ by Euler's sine product, with the terminal ratio tending to one. Continuity fixes the logarithm.
>
> **⟨2⟩2.** The R46 kernel satisfies $\int_{\mathbb R}K(y)\cos(2ty)\,dy=1/\cosh(\gamma t)$.
>
> **Proof.** Integrate $e^{2ity}K(y)$ around a rectangle of height $i\gamma$ with vertical sides tending to infinity. The top adds $e^{-2\gamma t}$ times the bottom, and the pole at $i\gamma/2$ gives $2e^{-\gamma t}$ after multiplication by $2\pi i$. Take real parts.
>
> **⟨2⟩QED.** Use (3) at $v=\gamma+iy,\ w=\gamma/2$, take real parts and average with $K$. Fubini follows near zero from $|1-\cos(2ty)|\le2t^2 y^2$ and the finite second moment of $K$, and at infinity from exponential decay in $t$. The real average is $G(\gamma/2)$ by definition, less $\log a$ on the difference. In the numerator use
> $$
> \cosh((\pi-\gamma)t)-
>       \cosh((\pi-2\gamma)t)/\cosh(\gamma t)
>           =\tanh(\gamma t)\sinh((\pi-\gamma)t).
> $$
> This gives (1).

**⟨1⟩QED.** Combine steps 1, 3 and 4.

## 2. Passing from one bulk value to its derivative

**Inputs.** Keep §1. For the rate statement assume [A60.2](cup-pressure.md) for the diagram input of [A80.1](common-disk.md) with loop value $d$, so $\Lambda_N$ is common by [A45.2 step 1](path-heat.md). Its graph is the path by [A84.2 step 1](height-vacuum.md), and the Perron recurrence on the path forces $d=2\cos(\pi/(h+1))$.

**Output R47.2.** In the path model
$$
             \lim_{N\to\infty}\Lambda_N/N
                        =2\cos\gamma+2\sin\gamma\,G'(0).              \tag{4}
$$
Under the rate input, for each fixed $K$ all common eigenvalues $t$ with $N(\Lambda_N-L)\le K$ satisfy
$$
                       t'(0)/t(0)-nG'(0)=O_K(1/n).                    \tag{5}
$$
Here the energy inequality refers to the eigenvalue on the same vector.

**⟨1⟩1.** In the open strip $0<\operatorname{Re}u<\gamma$ let $p_n$ be the Poisson extension of the two edge values $C r(y)^n$ from R46.2 step 1. The nonnegative superharmonic functions
$$
                 v_n=\operatorname{Re}G+p_n/n-(\log|t_n|)/n
$$
tend to zero in local $L^1$.

**Proof.** Nonnegativity follows by R46.2 and its proof. At $\gamma/2$ the values tend to zero by §1 and the bound on $p_n$. On each closed interior disk centred there the integral is bounded by the area times that value by the mean inequality. To propagate, fix a polygonal path in the open strip and take a radius $r_*>0$ with clearance $5r_*$ along it. Cover it in steps of length at most $r_*$. If the integral on the radius-$r_*$ disk about one step tends to zero, some point of that disk has value tending to zero. The disk of radius $3r_*$ there contains the next radius-$r_*$ disk and lies in the strip. Use the same inequality. A finite cover of any compact subset gives the assertion.

**⟨1⟩2.** In a fixed disk about zero the function
$$
        w_n(u)=\log|t_n(u)|-n\operatorname{Re}G(u)
$$
is harmonic for large $n$, and $w_n(u)+w_n(-\bar u)=O(\rho^n)$ uniformly there for some $\rho<1$.

**Proof.** Apply R46.2 (6) to this eigenvalue and use $t_n(u+\gamma)=\overline{t_n(-\bar u)}$ from R45.1. The harmonic sum $\operatorname{Re}G(u)+\operatorname{Re}G(-\bar u)$ equals $\log|\phi_1(u)|$ near zero. Indeed their difference is even under this reflection and vanishes on the imaginary axis. Both its value and normal derivative there vanish, so harmonicity gives zero by the power series. Take real logarithms of moduli in (6).

**⟨1⟩3.** $\partial_x w_n(0)/n\to0$, where $x=\operatorname{Re}u$.

> **⟨2⟩1.** Replace $w_n$ by its odd part $W_n$ under $u\mapsto-\bar u$. On the right semicircle of a fixed smaller radius $r_1$ it satisfies $W_n\le C/n$. Moreover $W_n(r_1/2)/n\to0$.
>
> **Proof.** Use step 2 and R46.2 (5) for the first bound. On a small disk about $r_1/2$ use step 1, the estimate on $p_n$ and the mean-value property for $w_n$ from step 2. The odd part differs by an exponentially small quantity.
>
> **⟨2⟩QED.** At $r_1/2$ the disk Poisson formula for the odd function uses on the right semicircle the difference of the kernels at angles $\theta$ and $\pi-\theta$. This difference is bounded above and below by positive multiples of $\cos\theta$ for $|\theta|<\pi/2$, by subtracting $(1-t^2)/(1\mp2t\cos\theta+t^2)$ at $t=1/2$. By ⟨2⟩1 the positive part of $W_n/n$ is uniformly small there. Thus the integral of $|W_n|\cos\theta/n$ tends to zero. The derivative at the centre uses the same cosine weight. The even part has zero normal derivative, proving the claim.

**⟨1⟩QED.** At zero the log derivative of $t_n$ is $(\Lambda_N-n\cos\gamma)/\sin\gamma$ by R45.1. Apply step 3 and $n=2N$ to obtain (4). A60.2 bounds the correction to $\Lambda_N$ from this bulk term by $C/N$. On the indicated band the eigenvalue of $L$ differs by at most $K/N$. Use R45.1 again for (5).

**Scope.** The only six-vertex information used here is the thermodynamic free energy at one spectral parameter. The rate in (5) uses the cup pressure comparison, independently of any finite-size expansion of Bethe roots.
