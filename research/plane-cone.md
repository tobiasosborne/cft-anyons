# Do arbitrarily long rings have the same energy and signal speed?

*18 December 2026. R58, by GPT-6.3 Astra. [Review record](reviews/plane-cone.md).*

**Question.** An energy of order one at observation scale $N$ can be arbitrarily large in the finite-circumference units of [R48](transfer-angles.md). Can we control the spectral support and the commutator in these new units?

**Idea.** Divide through by the actual ground eigenvalue before estimating logarithms. A one-sided support estimate suffices on the line. A row can move an observable a long way to the right, but it cannot take it appreciably to the left.

## 1. The row on the new energy bands

**Inputs.** Take [R57 §1](plane-energy.md), $N\to\infty$, $R=M/N\to\infty$. Use the full closed path space of [R45](path-transfer.md), both parities, $n=2M$ fine steps. Use $S^2=e^{2\pi i K_M/M}$ with $-M/2<K_M\le M/2$ as in R48.2 and $\kappa=\pi/\gamma$. Write $t_*(u)$ for the row eigenvalue of [R51.2](ground-strip.md) at zero shifts. Its strictly positive vector has shift one and energy zero. For $s\ne0$ real, set
$$
      v=is/\kappa,\qquad U=T_n(v)/t_*(v).
$$
Take even positive integers $l_N$ with $\pi l_N/N\to r>0$. Write $\Pi$ for the band projection $H_{M,N}\le K$ with $K$ fixed.

**Output R58.1.** On this band $K_M/R$ is bounded uniformly in size and
$$
 \big\|(|K_M|/R-H_{M,N})_+\Pi\big\|\to0,\qquad
 \left\|\left(U^{l_N}-
         e^{ir\cosh(s)K_M/R-ir\sinh(s)H_{M,N}}\right)\Pi\right\|\to0 . \tag{1}
$$
The powers are contractions. They and their adjoints fix each parity ground.

**⟨1⟩1.** For any sequence of joint eigenvectors in the band, with row eigenvalue $t$, energy $E_N$ and momentum $k_N$, the germs
$$
        B_N(u)=N\log\frac{t(u)t_*(0)}{t(0)t_*(u)},\qquad B_N(0)=0
$$
have locally uniformly converging subsequences, including derivatives, on the closed strip $0\le\operatorname{Re}u\le\gamma$. This means convergence on a neighbourhood of each compact rectangle there, for all sufficiently large indices on that rectangle.

> **⟨2⟩1.** Write $w=\log|t/t_*|$. In the strip $w\le0$. On a fixed collar of any compact edge segment $w$ is harmonic with even part across the edge $O(\rho^{2M})$ for some $\rho<1$. Its inward derivative at zero is $-E_N/(\lambda_0 N\sin\gamma)$.
>
> **Proof.** R51.2 gives dominance and nonvanishing of the denominator. Apply [R46.2 (6)](transfer-strip.md) to both eigenvalues. By R45.1 the second factor in the inversion formula is the conjugate of the first factor at the reflected point. Dividing the two inversion formulas gives the claim near the left edge, and the adjoint symmetry gives it on the right. Subtract the derivatives of R45.1 (2).
>
> **⟨2⟩2.** On a fixed disk about zero $|w|\le C_K/N$. On every compact subset of the open strip there are eventually no zeros of $t$ and $|w|\le C_{K,\mathrm{compact}}/N$.
>
> **Proof.** For the disk use R48.1 step 2 with ⟨2⟩1. The odd part on an inward semicircle is bounded above by the exponential error. Its cosine-weighted integral is $O_K(1/N)$ by the derivative formula, giving the same absolute integral bound and hence the bound on a smaller disk. In R48.1 step 3 take the nonnegative superharmonic function to be $-w$ itself. Its integral on each interior compact is $O(1/N)$ by the same chain of fixed disks. Its negative Laplacian is $2\pi$ times the zero count of $t$ there. Testing against a cutoff bounds the integer count by $O(1/N)$, then the harmonic mean-value estimate gives the asserted bound.
>
> **⟨2⟩QED.** The odd-part estimate at the other edge points in R48.1 step 4 uses only ⟨2⟩1 and the interior bound of ⟨2⟩2. Hence $Nw$ is uniformly bounded on a neighbourhood of each rectangle, since $N\rho^{2M}\to0$. Use the branch based at zero there. Its real part is $Nw$ by R45.1. Use harmonic derivative estimates, integration from zero and diagonal selection as in R48.1 step 5.

**⟨1⟩2.** On a subsequence of step 1 with $E_N\to E$ one has $k_N/R\to p$ and
$$
        B(u)=-\pi E\sin(\kappa u)+i\pi p(\cos(\kappa u)-1),
                   \qquad |p|\le E .
$$

**Proof.** The limiting real part vanishes on the edges and is nonpositive inside. R48.1 step 6 and its QED therefore give the two coefficients in R48.1 (2). The derivative in step 1 gives the first as $-E/(\lambda_0\kappa\sin\gamma)=-\pi E$. By R45.1,
$B_N(\gamma)\in-2\pi i k_N/R+2\pi iN\mathbb Z$.
Boundedness and the principal range give the displayed limit for $k_N/R$ with $\pi p$ the second coefficient. The real part inside has sign given by $-E\cosh(\kappa y)+p\sinh(\kappa y)$ for $y=\operatorname{Im}u$. Take both ends of the imaginary axis.

**⟨1⟩QED.** Step 2 and simultaneous diagonalisation give the band bounds since any offending sequence would have such a subsequence. At $v$ the limiting logarithm is $-i\pi E\sinh s+i\pi p(\cosh s-1)$. The ratio of shift phases raised to $l_N$ is $\exp(i\pi l_N k_N/M)$ by evenness. Multiply to obtain (1). Dominance gives contractivity. Each row interchanges the base parities, so the two components of the strictly positive ground are separately fixed by the normalised even powers, and by their adjoints by normality.

## 2. Two support conditions

**Inputs.** Keep §1. Take a limit $\nu=dp\,d\nu_p$ of R57.1 and define
$$
                         F(t,p)=\int\sin(te)\,d\nu_p(e).
$$
For each real $t$ this defines a tempered distribution in $p$ by R57.1 (2).

**Output R58.2.** The support of $\nu$ is contained in $e\ge|p|$. At every fixed real $t$ the inverse Fourier transform of $F(t,\cdot)$ is supported on $[-|t|,|t|]$.

**⟨1⟩1.** The spectral support assertion holds.

**Proof.** In R57.1 (1) the absolute value of the two-step momentum on $E_{m,M}\Omega_M$ is $|m|$, including the last mode. Apply the first bound of (1) on an arbitrary fixed energy band. Every compact subset with $e<|p|$ is eventually missed.

**⟨1⟩2.** For real smooth compactly supported $f,g$ on the line with $\inf\operatorname{supp}f-\sup\operatorname{supp}g>|t|$,
$$
  \lim\langle\Omega_M,[e^{itH_{M,N}}X_{M,N}(f)e^{-itH_{M,N}},
                                     X_{M,N}(g)]\Omega_M\rangle=0 .    \tag{2}
$$

> **⟨2⟩1.** Suppose $t\ne0$. Choose $s$ of sign opposite to $t$, of sufficiently large fixed modulus, and set $r=|t|/|\sinh s|$, $a=r\cosh s$. Then $f_0(x)=f(x+a)$ is still strictly to the right of $g$. With $X=X_{M,N}$,
> $$
> U^{l_N}X(f_0)(U^*)^{l_N}\Omega_M-
>                            e^{itH_{M,N}}X(f)\Omega_M\longrightarrow0
> $$
> in norm.
>
> **Proof.** As $|s|$ grows, $a$ tends to $|t|$. Apply §1 first on a fixed band to $X(f_0)\Omega_M$. The complement has norm $O_{f_0}(K^{-1/2})$ by R57.1. The factor $e^{iaK_M/R}$ multiplies the $m$-th output by $e^{-iam/R}$ except possibly at the last mode. This cancels the phase in $\widehat f_0(m/R)$. In R57.1 (5) the other aliases and the last mode contribute vanishing norm by its steps 1 and 3. Equivalently first truncate to bounded $|m|/R$, then use the uniform rapid tails. Use the fixed ground and contractivity of §1 and finally increase $K$.
>
> **⟨2⟩2.** The conjugated operator in ⟨2⟩1 commutes with $X(g)$ up to a norm error tending to zero.
>
> **Proof.** Both local matrices on closed paths have block norm $O_{f,g,s}(N^2)$ and intervals of $O(N)$ edges separated by a positive constant times $N$. The scalar part may be included in the same blocks. Use [R55.3 (3)](causal-row.md) with $y=s/\kappa$ and $k=\lceil D N\rceil$ for fixed $D$ so large that $c l_N-\delta k\le -N$ eventually. Its normalisation differs by the scalar $|t_*(v)/|\sin(\gamma-v)|^{2M}|^{-2l_N}$, tending to one by R46.1 (2). The error times $\|X(g)\|$ still tends to zero. The approximant extends only to the right and cannot wrap to $g$ since $M/N\to\infty$. Disjoint path matrices commute by fixing their endpoints and acting on separate segments.
>
> **⟨2⟩QED.** For $t=0$ the two matrices already commute for large sizes. Otherwise both conjugates are self-adjoint and $\|X(g)\Omega_M\|$ is bounded by R57.1. Use ⟨2⟩1 in the two scalar pairings, then ⟨2⟩2.

**⟨1⟩QED.** By R57.1 (3), evenness of $\nu$ in $p$ and reality of $f,g$, (2) says $\int\overline{\widehat f(p)}\widehat g(p)F(t,p)\,dp=0$. Approximate a delta at zero by real smooth $g$ of integral one with shrinking support. The Fourier transforms are bounded and tend to $1/(2\pi)$ for a nonnegative approximate identity. Use the rapid decay of $\widehat f$ and R57.1 (2). This gives distributional vanishing to the right of $|t|$. Evenness gives the other side.

**Scope.** The second assertion concerns the vacuum commutator of the energy density. No net on the line and no symmetry under changes of inertial frame are assumed.
