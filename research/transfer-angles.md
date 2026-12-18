# Does the conserved cup current generate the microscopic rotations?

*18 December 2026. R48, by GPT-6.3 Astra. [Review record](reviews/transfer-angles.md).*

**Question.** On states with bounded physical energy, can the current zero mode and the angular momentum differ by an independent conserved quantity?

**Idea.** For every low-energy row eigenvalue the edge derivative is close to the bulk derivative. Positivity of the harmonic majorant then makes the logarithm close to bulk throughout the strip. Its first correction vanishes in real part on the edges and can grow only at the first transverse frequency. The two edge phases therefore determine its second derivative.

## 1. Limiting logarithms

**Inputs.** Use [R45](path-transfer.md), [R46](transfer-strip.md) and [R47.2](transfer-bulk.md) including the rate input. Thus $n=2N$, $\gamma=\pi/(h+1)$, $\kappa=\pi/\gamma$, $G$ is the analytic bulk function, and $T$ acts on all closed walks on the path. On any sequence of joint eigenvectors of §1 of R45 let $t(u)$ be the row eigenvalue, $s$ the shift eigenvalue, $j$ the current eigenvalue and $e=N(\Lambda_N-L)$ the energy eigenvalue, with $0\le e\le K$ fixed as a bound. The data may depend on $n$. Define the germ at zero
$$
      B_n(u)=N\left(\log\frac{t(u)}{t(0)}-n(G(u)-G(0))\right),
                              \qquad B_n(0)=0 .                        \tag{1}
$$

**Output R48.1.** On every compact rectangle $0\le\operatorname{Re}u\le\gamma$, $|\operatorname{Im}u|\le Y$ these germs extend to analytic functions on a neighbourhood for all sufficiently large $n$. From every sequence a subsequence converges locally uniformly there, with derivatives, simultaneously for all $Y$, to
$$
        B(u)=a\sin(\kappa u)+i b(\cos(\kappa u)-1),
                              \qquad a,b\in\mathbb R .                  \tag{2}
$$

**⟨1⟩1.** Let $w_n=\log|t|-n\operatorname{Re}G$. In a fixed collar of any compact segment of either edge this function is harmonic for large $n$ and its even part under reflection in that edge is $O_Y(\rho_Y^n)$ for some $\rho_Y<1$. Throughout the strip $w_n\le C e^{\kappa|\operatorname{Im}u|}/n$.

**Proof.** The proof of R47.2 step 2 applies to every row eigenvalue using R46.2 (6), and to every compact segment by the same reflection identity for $G$. On the right edge use the adjoint relation and symmetry of the two boundary data about the midline. The last bound is R46.2 (5).

**⟨1⟩2.** On a fixed disk about zero, reduced in radius if necessary, $|w_n|\le C_K/n$.

**Proof.** Take a circle of radius $r_1$ in the collar, centred at zero. On the right semicircle the odd part $W_n$ of $w_n$ is bounded above by $C/n$ by step 1. Its inward derivative at the centre is $O_K(1/n)$ by R47.2 (5). By the derivative of the disk Poisson formula the integral of $W_n(r_1 e^{i\theta})\cos\theta$ over the right semicircle is $O_K(1/n)$. The positive part is bounded by step 1. Hence the integral with $|W_n|$ in its place is also $O_K(1/n)$. On the disk of half the radius the difference of the Poisson kernels for the reflected boundary points is uniformly bounded by a constant times $\cos\theta$, since their distance on the unit circle is $2\cos\theta$ and the kernels have uniformly bounded derivatives there. Use oddness for the full Poisson formula, then add the even part.

**⟨1⟩3.** On any compact subset of the open strip, $t$ is zero-free for all sufficiently large $n$ and $|w_n|=O_K(1/n)$ with constants also depending on the compact subset.

> **⟨2⟩1.** Write $p_n$ for the Poisson error majorant of R47.2 step 1. On every such compact the integral of the nonnegative superharmonic function $v_n=p_n-w_n$ is $O_K(1/n)$.
>
> **Proof.** Start at any interior point of the disk in step 2. Use step 2 and the $O(1/n)$ bound for $p_n$ on compacts from R46.2. Propagate by the chain of disks in R47.2 step 1, replacing convergence to zero by the bound $O_K(1/n)$. The disk radii and number of steps are fixed before increasing $n$.
>
> **⟨2⟩2.** The zero count on the compact is eventually zero.
>
> **Proof.** Let $\chi$ be nonnegative smooth with compact support in the open strip and equal to one on the compact. Distributionally $-\Delta v_n$ is $2\pi$ times the counting measure of zeros with multiplicity. Indeed factor a zero locally, use harmonicity of the remaining logarithm, and integrate the normal derivative of $\log|u|$ around a small circle to get $2\pi$. Thus $2\pi$ times the zero count is at most $\int v_n(-\Delta\chi)=O_K(1/n)$ by ⟨2⟩1. The count is integral.
>
> **⟨2⟩QED.** Use ⟨2⟩2 on a slightly larger compact, then the harmonic mean-value formula and ⟨2⟩1 for $v_n$ on small disks. Subtract from $p_n$.

**⟨1⟩4.** On a neighbourhood of each closed rectangle in the statement, $|w_n|=O_K(1/n)$, with constants allowed to depend on $Y$.

**Proof.** Use the collars of step 1 on slightly longer segments. On an edge-centred circle of fixed small radius consider the odd part as in step 2. Its value halfway along the inward radius is $O_K(1/n)$ by step 3. The upper bound on the inward semicircle from step 1 and the difference of the two Poisson kernels at that halfway point control the integral of the absolute value of the odd part with cosine weight, as in R47.2 step 3. Use step 2's kernel difference bound on the half disk. Add the even part and take a finite cover along both edges. Apply step 3 on the remaining interior compact.

**⟨1⟩5.** The functions in (1) have subsequential analytic limits on the closed strip, locally including both edges. The real part $U$ of any limit vanishes on the edges and satisfies $U(x+iy)\le C e^{\kappa|y|}$.

**Proof.** Steps 1 and 3 give nonvanishing throughout a slightly enlarged rectangle for all large sizes. Use the logarithm based at zero there. These rectangles may be taken to contain a fixed neighbourhood of each single closed rectangle for all large sizes depending on that rectangle. On overlapping rectangles the branches agree by the base value. Step 4 bounds $\operatorname{Re}B_n=N w_n$ on the enlargement, using $|t(0)|=\sin^n\gamma$ and $G(0)=\log\sin\gamma$. Interior harmonic derivative estimates from the disk Poisson formula and the Cauchy–Riemann equations then bound the complex derivatives on smaller rectangles. Integrate from zero for a bound on the functions. Compactness, Cauchy's formula and diagonal selection give the analytic limits and derivative convergence. Use step 1 for the vanishing and the one-sided bound, which has a constant independent of $Y$.

**⟨1⟩6.** The sine coefficients $u_m(y)=\int_0^\gamma U(x+iy)\sin(m\kappa x)\,dx$ vanish for $m\ge2$.

**Proof.** Integrate by parts twice, using the zero boundary values and harmonicity. This gives $u_m''=(m\kappa)^2u_m$. In particular $u_1(y)=O(e^{\kappa|y|})$. By step 5 the positive part of $U$ has this same integral bound against $\sin(\kappa x)$, hence so does the negative part by subtraction. Use $|\sin(m\kappa x)|\le m\sin(\kappa x)$ on the interval. This bounds $|u_m(y)|$ by $C_m e^{\kappa|y|}$, excluding both growing exponentials for $m\ge2$ by considering both ends of the real line.

**⟨1⟩QED.** Sine completeness and continuity leave
$U(x+iy)=\sin(\kappa x)(a\cosh(\kappa y)+b\sinh(\kappa y))$.
The analytic function in (2) has this real part and the correct value at zero. Use step 5.

## 2. Rotation and current on every bounded band

**Inputs.** Keep §1. Define the momentum operator $K_N$ by the principal phases of the **two-step** shift,
$$
          S^2=\exp(2\pi i K_N/N),\qquad -N/2<K_N\le N/2.
$$
Take the time unit and rescaled current of [R33 §1](cup-wave.md),
$$
              \lambda_0=\frac{\gamma}{\pi^2\sin\gamma},\qquad
                        P_{0,N}=2\pi\lambda_0^2 J.
$$
Write $\Pi_K=1_{[0,K]}(N(\Lambda_N-L))$.

**Output R48.2.** Uniformly on the closed path band for each fixed $K$,
$$
              \|K_N\Pi_K\|=O_K(1),\qquad
                     \|(P_{0,N}+K_N)\Pi_K\|\longrightarrow0 .          \tag{3}
$$

**⟨1⟩1.** On an eigenvector as in §1, if $k$ is its $K_N$-eigenvalue, then $k$ is bounded and $B_n(\gamma)=-2\pi i k$ for all sufficiently large $n$.

**Proof.** By R45.1, $t(\gamma)/t(0)=s^{-2}$, and $G(\gamma)=G(0)$ by symmetry. Thus $B_n(\gamma)\in-2\pi i k+2\pi iN\mathbb Z$. The values are bounded by §1 since every sequence has a convergent subsequence. Use the principal range of $k$ and $S^{2N}=1$.

**⟨1⟩2.** One has $B_n''(0)=2i j/\sin^2\gamma$.

**Proof.** The real part of $G(iy)$ is $\tfrac12\log(\sin^2\gamma+\sinh^2 y)$ on the edge. Since $G$ is real on the real axis, this gives $G''(0)=-1/\sin^2\gamma$. Substitute R45.1 (2) into (1).

**⟨1⟩QED.** On a convergent subsequence in §1 take $k$ constant by step 1. Then $-2i b=B(\gamma)=-2\pi i k$. By step 2 and (2),
$$
             j\longrightarrow-\tfrac12\pi k\,\kappa^2\sin^2\gamma .
$$
Multiplying by $2\pi\lambda_0^2$ gives $-k$. The common diagonalisation of R45.1 turns any failure of the norm statements into a sequence of offending eigenvectors, excluded by the subsequence argument.

**Scope.** The sign in (3) uses (1) of R45, in which $S$ shifts the walk to the right. A mode with coefficients $e^{2\pi i m j/N}$ acquires the character $e^{-2\pi i m/N}$ under that two-step shift. No energy wave or Virasoro relations are assumed.
