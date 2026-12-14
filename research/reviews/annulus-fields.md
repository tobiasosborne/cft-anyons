# Review of `research/annulus-fields.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied A5 and A6 as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), [overview](../../notes/overview.md), the [register](../README.md), [field.md](../field.md), [construction.md](../construction.md) and [transport.md](../transport.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| A5 | **Accepted with corrections**, for finite-dimensional $D_N\ge0$, a commuting translation with $U_N^N$ scalar, the exact filter $\Pi_{s,N}$ and convergence of $M_N(b+jt_0)$ for all $j\ge0$ to $A\,e^{-t\Delta}{}_2F_1(2h,2\bar h;1;e^{-2t})$. The conclusions concern one vector state. |
| A6 | **Accepted**, for one finite $N$ and $0<\varepsilon<2$. The survival bound holds for any $\tau,E_*>0$ and any normalisation. |

## What was checked

- **Norms.** $L_1L_{-1}^n|h\rangle=n(2h+n-1)L_{-1}^{n-1}|h\rangle$ by induction from $[L_1,L_{-1}]=2L_0$. This gives $\|L_{-1}^n|h\rangle\|^2=n!(2h)_n$ and $a_n=(2h)_n/n!$. The case $h=0$ kills all descendants, as it should.
- **Sign of rotation.** With $U(\theta)=e^{i\theta J}$, the amplitude sums to $e^{-t\Delta}e^{is\theta}(1-q)^{-2h}(1-\bar q)^{-2\bar h}$ with $q=e^{-t+i\theta}$, the plane two-point function. The holomorphic factor carries $e^{+i\theta}$, which fixes the orientation. The spin phase $e^{is\theta}$ of the translated insertion is distinct from the cylinder frame, where rotation carries no phase. The angular projection does not see the frame.
- **Projected tower.** $n=m$ survives $\Pi_s$, giving weights $c_n=a_n(h)a_n(\bar h)$ at $\Delta+2n$ and the ${}_2F_1$ closed form. $c_1=4h\bar h$. The rank-one three-width test fails for the exact CFT whenever $h\bar h>0$, by strict Cauchy–Schwarz.
- **Collar.** $\|e^{-bD}v\|^2=e^{-2b\Delta}(1-e^{-2b})^{-2\Delta}$, so the formal translate becomes normalisable.
- **Aliasing.** $U(2\pi/N)$ has eigenvalue $e^{2\pi is/N}$ exactly on $J\equiv s\bmod N$. With $U_N^N=e^{2\pi is}$ the eigenprojection is the finite average stated.
- **A5.** Moments $\int x^jd\nu_N=M_N(b+jt_0)$ on $[0,1]$, Weierstrass, then portmanteau with $\nu$-null boundaries for $0<\varepsilon<2$. The weight $e^{bE}=x^{-b/t_0}$ is continuous away from $x=0$, and $\nu(\{0\})=0$ prevents escape. The approximate eigenvector estimate and the comparison with the sharp window were rederived.
- **A6.** Chebyshev in $x$ about $q$. The window may contain $E=0$ when $\varepsilon\ge\Delta$. Then the right gap is absent and the prefactor uses $\max(0,\Delta-\varepsilon)$. Target error and tolerance were rederived. The two-width bound uses only $e^{-(b+\tau)E}\le e^{-\tau E_*}e^{-bE}$ above $E_*$ and $e^{-bE}(e^{-\tau E}-e^{-\tau E_*})\le1-e^{-\tau E_*}$ below.

## Corrections to the brief

1. *State.* The test is for a point insertion, not one state. The rank-one condition holds only for $h\bar h=0$. The brief's tower replaces it.
2. *Twist.* "$U_N^N=\theta$" is read as $U_N^N=e^{2\pi is}\mathbf 1$ on the sector. It is renamed $\vartheta$ to avoid a clash with the rotation angle.
3. *Endpoint.* The $\max(0,\cdot)$ belongs in the prefactor. For $\varepsilon\ge\Delta$ the image window reaches $x=1$, so the distance is taken to the left complement only. Using $e^{-t_0\max(0,\Delta-\varepsilon)}-q$ there as well would still be valid, but it gives the trivial bound when $\Delta=0$.
4. *Certified fraction.* The three-width bound certifies $Ae^{-b\min(\varepsilon,\Delta)}(1-O(e^{-2b}))$, not $A(1-O(e^{-2b}))$. The loss comes from the window edge. This is stated as a limit.
5. *Survival bound.* It is stated quantitatively, $\mu([0,E_*])\ge(M(b+\tau)-e^{-\tau E_*}M(b))/(1-e^{-\tau E_*})$, so that the qualitative criterion follows on taking limits.
6. *Other fields.* The hypothesis must exclude fields of dimension at most $\Delta$ that $Z$ excites in the same sector modulo $N$. A field of lower dimension would make $M_N$ diverge under $N^{2\Delta}$.

## Attempts to break it

- *Mass at infinite energy.* Excluded in the limit by $\nu(\{0\})=0$, which follows from the target. At finite $N$, A6 needs no such assumption.
- *Window edges.* $0<\varepsilon<2$ keeps the descendant atoms off the boundary. At $\varepsilon=2$ the bound in A5.2 can fail.
- *Orientation.* Reversing $U_N$ exchanges $h$ and $\bar h$ and leaves $c_n$ unchanged. So the projected tower cannot detect orientation and only the sector label $s$ does.
- *Fitting.* $\Delta$, the velocity and the factor $N^\Delta$ are prescribed. Only $A$ is free, and it is fixed by $j=0$.

## Diagnostics, not proofs

With $h=0.3$, $\bar h=0.7$ and mpmath: the double sum matches the closed two-point form to $10^{-15}$. The $\mathfrak{sl}_2$ recursion matches $a_n$. The projected sum matches $e^{-b\Delta}{}_2F_1$. On the exact target with $A=1$ and $t_0=0.5$, the A6.1 bound at $b=3$, $\varepsilon=0.3$ is $0.390$, against $e^{-0.9}=0.407$. It is negative for $b=1$, $\varepsilon=0.3$, which shows that a thin collar can fail to certify. $M_1^2/(M_0M_2)$ is $0.949$, $0.994$ and $0.999$ for $b=1,2,3$. The survival threshold of the first consequence was confirmed for $b=0.5,1,2$. No lattice model was computed.

## Not checked

- Page references for translation covariance in Di Francesco–Mathieu–Sénéchal. §1 is self-contained from $\mathfrak{sl}_2$ and does not need them.
- Whether any lattice family meets the A5 hypothesis, including control of the aliased sectors and the velocity.
- Primarity, Virasoro modes, locality, higher-point functions and OAR limits. These need R2 or another route.

## Integration check

Astra checked the rising factorials, strict log-convexity when both weights are positive, the compact moment argument and both finite bounds. The endpoint $1$ belongs to the relative interior of windows including zero energy. At $\varepsilon=\Delta>0$ the excluded endpoint gives distance $1-q$, larger than the other distance. Only the heat-weighted measures are tight at infinity. A5 does not distinguish aliases or same-weight fields. A6.3 is sufficient, and a negative lower bound is inconclusive.
