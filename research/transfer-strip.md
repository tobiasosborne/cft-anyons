# Can we bound the whole transfer spectrum in the physical strip?

*18 December 2026. R46, by GPT-6.3 Astra. [Review record](reviews/transfer-strip.md).*

**Question.** Fusion gives an inversion relation with an extra transfer matrix on the right. Can we prove the extra term is small without postulating the zeros of any eigenvalue?

**Idea.** Bound the centre of each fused strip by the logarithms on its two edges. The edge equation couples it to two neighbours. At the ends of the finite list the bounds close. One zero in the known scalar at level zero then suppresses the entire error in the first equation.

## 1. The fused boundary bounds

**Inputs.** Take [R45 §§1–2](path-transfer.md), with $n=2N$, $\gamma=\pi/(h+1)$ and $a_q=(q+1)\gamma/2$. For $0\le q\le h-1$ write
$$
       \phi_q(z)=\sin(a_q-z)\sin(a_q+z),\qquad
       b_q(y)=\tfrac12\log\phi_q(iy),\qquad \kappa=\pi/\gamma .
$$
Here $y$ is real. Write $\mathcal P b$ for the harmonic extension with the same boundary values $b(y)$ at $z=\pm\gamma/2+iy$, of at most linear growth for the data used below. On the centre line let $K*b=(\mathcal P b)(iy)$, with $K(t)=1/(\gamma\cosh(\kappa t))$.

**Output R46.1.** There is $C$ depending only on $h$ such that for every $n$ and $1\le q\le h-1$,
$$
          \log\|F_q(z)\|\le n\mathcal P b_q(z)+C
                         \qquad(|\operatorname{Re}z|\le\gamma/2).
                                                                         \tag{1}
$$
With $r(y)=|\tanh(\kappa y/2)|$,
$$
    \frac{\|F_0(iy)F_2(iy)\|}{\phi_1(iy)^n}\le C r(y)^n,\qquad
    \left\|\frac{T(iy)^*T(iy)}{\phi_1(iy)^n}-1\right\|\le C r(y)^n .     \tag{2}
$$

**⟨1⟩1.** With $x=\operatorname{Re}z+\gamma/2$ in $(0,\gamma)$, the left and right kernels of the extension in $y=\operatorname{Im}z$ are respectively
$$
       \frac{\sin(\kappa x)}{2\gamma(\cosh(\kappa t)-\cos(\kappa x))},
   \quad
       \frac{\sin(\kappa x)}{2\gamma(\cosh(\kappa t)+\cos(\kappa x))}.   \tag{3}
$$
A subharmonic function bounded above by linear growth and by $b$ on both edges is bounded above by $\mathcal P b$.

**Proof.** Map $x+iy$ to $e^{i\kappa(x+iy)}$ in the upper half-plane and substitute the positive and negative half-lines into the Poisson kernel $\operatorname{Im}w/(\pi|w-s|^2)$. This gives (3), with total mass one and exponential tails. For continuous data of at most linear growth these kernels attain the boundary values and have at most linear growth. Subtract the extension and then $\epsilon\cos(\kappa\operatorname{Re}z/2)\cosh(\kappa y/2)$. Apply the subharmonic maximum principle on growing rectangles, and send $\epsilon\downarrow0$. This also proves uniqueness.

**⟨1⟩2.** For $1\le q\le h-2$,
$$
        K*(b_{q-1}+b_{q+1})=2b_q,\qquad
         \log|\sinh y|=K*b_0(y)+\log r(y).                            \tag{4}
$$
The second formula is in the extended sense at zero.

**Proof.** The function $\log|\phi_q(z)|$ is harmonic on the closed strip with boundary value $b_{q-1}+b_{q+1}$, since $\sin(a+iy)$ has squared modulus $\sin^2 a+\sinh^2 y$ and the nearest zeros lie outside. For the second formula use the nonvanishing analytic quotient $\sin z/\tan(\kappa z/2)$ with the removable value at zero. The tangent has modulus one on the edges, its sole zero in the strip is zero, and its modulus tends to one at both imaginary ends. Thus the logarithm of the modulus of this quotient extends the boundary data $b_0$ with at most linear growth. Apply step 1 on the centre line.

**⟨1⟩3.** All nonnegative numbers
$$
        c_q=\log\max\left(1,\sup_y
                    \|F_q(\gamma/2+iy)\|e^{-n b_q(y)}\right)
                    \quad(1\le q\le h-1)
$$
are bounded independently of $n$.

> **⟨2⟩1.** They are finite and $c_{h-1}=0$. Put $c_0=0$.
>
> **Proof.** Use the degree bound of R45.2 for fixed $n$, and (5) there at $z=iy$. The product on the left is the positive square of the right boundary action. At $q=h-1$ the second term on the right vanishes. The two boundary norms agree by the adjoint formula.
>
> **⟨2⟩2.** For $1\le q\le h-2$,
> $$
>              2c_q\le\log 2+c_{q-1}+c_{q+1}.
> $$
>
> **Proof.** Step 1 on each scalar matrix entry between unit vectors gives (1) with $c_q$ in place of $C$. At the centre use this estimate for the neighbours in (5) of R45.2. For $q=1$ the zeroth neighbour has norm $|\sinh y|^n$, so by (4) it obeys the corresponding estimate with an additional factor $r(y)^n$. In either case (4) bounds the ratio of the product term to $\phi_q(iy)^n$ by $\exp(c_{q-1}+c_{q+1})$. Add one and take the supremum.
>
> **⟨2⟩QED.** The function $(\log 2) q(h-1-q)/2$ satisfies the difference equality and vanishes at the two ends. Subtract it and apply the maximum principle on the finite list.

**⟨1⟩QED.** The extension estimate in step 3 gives (1). Retain the extra factor at $q=1$ for the first bound of (2). The equation there gives the bound on $T(iy)T(iy)^*$ since $F_1(z)=T(z+\gamma/2)$. Use normality for the stated order.

## 2. A sharp upper bound and inversion on compact edge segments

**Inputs.** Use §1 with the uncentred strip $0\le\operatorname{Re}u\le\gamma$. Define $G$ holomorphic there, real on the real interval, by
$$
                  \operatorname{Re}G(u)=\mathcal P b_1(u-\gamma/2).
$$
A harmonic conjugate exists in the simply connected interior. The symmetry in the imaginary coordinate makes it constant along the real interval. Choose that constant zero. At each finite boundary point continue analytically by reflection using the real analytic boundary data.

**Output R46.2.** Uniformly in the strip with $u=x+iy$,
$$
                  \log\|T(u)\|\le n\operatorname{Re}G(u)
                                         + C e^{\kappa|y|}/n.           \tag{5}
$$
For each $Y<\infty$ there are $\delta>0,\rho<1,C_Y<\infty$ such that, on $|\operatorname{Re}u|\le\delta$, $|\operatorname{Im}u|\le Y$,
$$
          \left\|\frac{T(u)T(u+\gamma)}{\phi_1(u)^n}-1\right\|
                                  \le C_Y\rho^n .                       \tag{6}
$$
In particular all eigenvalues are nonzero in fixed neighbourhoods of compact segments of either edge at large $n$.

**⟨1⟩1.** On either edge the logarithmic excess over $n\operatorname{Re}G$ is at most $C r(y)^n$. Its harmonic extension is at most $C'e^{\kappa|y|}/n$.

**Proof.** Use (2), the adjoint relation and $\log(1+t)\le t$. In (3) at $|t|\le1$ bound $r(y-t)^n$ by $\exp(-n e^{-\kappa(|y|+1)})$ using $1-r(v)\ge e^{-\kappa|v|}$. This is bounded by $C e^{\kappa|y|}/n$. At $|t|>1$ the kernels are at most $C e^{-\kappa|t|}$. Bound this by $C e^{\kappa|y|}e^{-\kappa|y-t|}$ and integrate, using
$$
       \int_{\mathbb R}e^{-\kappa|v|} e^{-n e^{-\kappa|v|}}\,dv
                              \le 2/(\kappa n).
$$

**⟨1⟩2.** On every compact imaginary segment
$$
         \frac{|\sin u|\,\exp(\mathcal P b_2(u))}{|\phi_1(u)|}<1
$$
uniformly, with $\mathcal P b_2$ in the centred strip.

**Proof.** At $u=iy$ the ratio is precisely $r(y)$ by (4). It is continuous in a neighbourhood since $\phi_1$ is nonvanishing there. Compactness gives a possibly smaller strict margin in a fixed neighbourhood.

**⟨1⟩QED.** Apply §1 step 1 to the scalar entry logarithms with step 1 for (5). In R45.2 (5) at level one use $F_0(u)=\sin^n u$ and (1) at level two. Step 2 gives (6). Every product in (6) is invertible for sufficiently large $n$, giving both edge assertions.

**Scope.** The upper bound and inversion control are for all eigenvalues. No lower bound in the interior is claimed. The only zero used in the estimate is the explicit one of $\sin z$ in (4).
