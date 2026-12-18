# How negative can a spatially weighted cup energy be?

*18 December 2026. R38. Gemini 4 Neon suggested a trace inequality using separate horizontal and vertical parameters. GPT-6.3 Astra used the symmetric split of R32 to obtain the following bound with no staggered susceptibility assumption. [Review record](reviews/cup-energy-inequality.md).*

**Question.** The positive total energy includes a ground subtraction. After smearing by a positive function of position, can the same subtraction create negative energies growing with the mesh?

**Idea.** Split a vertical layer between its two neighbouring columns. Their parameters combine by a geometric mean. The difference from the arithmetic mean in the symmetric energy is precisely a squared difference of square roots.

## 1. A finite inequality

**Inputs.** Take [A52 §§1–2](turned-ring.md) and [A60.1](cup-pressure.md) for a resolved cell $Y=u\bar u$ of loop value $d=d_u>1$, with $N\ge6$ cells. Write $U_{o,j}=U_{2j-1}$, $U_{e,j}=U_{2j}$ as there and $h_j=-U_{e,j}-(U_{o,j}+U_{o,j+1})/2$. Let $\Lambda_N$ be the largest eigenvalue of $-\sum_j h_j$ across all simple punctures. For a real array $t$ with cyclic indices put
$$
      \bar t=N^{-1}\sum_jt_j,\qquad
      \mathsf E(t)=N\left(\sum_j t_j h_j+\Lambda_N\bar t\,1\right),
      \qquad D=\mathsf E(1).
$$
Here and below one may work on the direct sum with a single copy per puncture.

**Output R38.1.** If $t_j\ge0$ for all $j$, then
$$
  \mathsf E(t)\ \ge\
       -\frac N2\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2
                               (U_{o,j}-d^{-1}1)
    \ \ge\ -\frac{d-d^{-1}}2 N\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2\,1 . \tag{1}
$$
This finite inequality needs no crossing estimate.

**⟨1⟩1.** For positive definite matrices $B_j$ of a common finite size,
$$
             |\operatorname{Tr}\prod_{j=1}^N B_j|
                       \le\prod_{j=1}^N(\operatorname{Tr}B_j^N)^{1/N}.
$$

> **⟨2⟩1.** Let $a_i$ be the decreasing list of logarithms of the singular values of the product. Let $b_i$ be the sum of the logarithms of the $i$th largest eigenvalues of the individual matrices. Then $\sum_{i\le k}a_i\le\sum_{i\le k}b_i$ for all $k$.
>
> **Proof.** Apply submultiplicativity to the $k$th exterior power. A singular value decomposition there gives the product of the $k$ largest singular values as its norm.
>
> **⟨2⟩QED.** The sum of $(a_i-r)_+$ is the maximum of the partial sums of $a_i-r$ including the empty sum, so it is bounded by the analogous sum for $b_i$. Integrate against $e^r\,dr$ on the real line to get $\sum e^{a_i}\le\sum e^{b_i}$. The first sum bounds the absolute trace by singular value decomposition. Normalise each matrix to have $\operatorname{Tr}B_j^N=1$. The last sum is then at most one by the arithmetic-geometric mean applied at each index to the $N$th powers.

**⟨1⟩2.** For $T>0$ define $Z_T(A)=\mathcal D^{-1}\sum_z d_z\operatorname{Tr}_z e^{TA_z}$ on lists of self-adjoint operators. With $t_j>0$, set
$$
  L(t)=\sum_j \left(t_j U_{e,j}+\sqrt{t_{j-1}t_j}\,U_{o,j}
                 +\frac{(\sqrt{t_j}-\sqrt{t_{j-1}})^2}{2d}\,1\right).
$$
Then $Z_T(L(t))\le\prod_j Z_T(t_j L(1))^{1/N}$.

> **⟨2⟩1.** On the turned unit space use the positive column $B(t_j)$ of [R32.1 step 3](cup-mode-bound.md) centred on link $j$, with $M$ rows, $\epsilon=T/M$. As $M\to\infty$ at fixed $N,T,t$, the trace of the product tends to $Z_T(L(t))$.
>
> **Proof.** The finite change of reading of R32.1 step 3 ⟨2⟩2 uses only A52.2 and A60.1. For the two parameters $s,t$ the exact original vertical factor is $a\eta\eta^*+b1$ with $a=(\epsilon/d)\sqrt{st}$ and $b=\sqrt{(1+\epsilon s/d)(1+\epsilon t/d)}-a$. Since $\eta\eta^*=d U_o$ the first-order term is $\epsilon(\sqrt{st}\,U_o+(\sqrt s-\sqrt t)^2 1/(2d))$. The horizontal factor is $1+\epsilon t_j U_{e,j}$. Thus one row is $1+\epsilon L(t)+O_{N,T,t}(\epsilon^2)$ in each puncture, and its $M$th power tends to $e^{TL(t)}$ by telescoping. A60.1 gives the stated weights.
>
> **⟨2⟩QED.** Apply step 1 before the limit, using the same mesh on each constant list. Each constant list has generator $t_j L(1)$. Then use ⟨2⟩1.

**⟨1⟩QED.** At fixed $N,t$, take logarithms, divide by $T$ and let $T\to\infty$. The limit on each side uses the largest eigenvalue since all weights are positive. Thus $L(t)\le\bar t\,\Lambda_N1$. Replace each geometric mean by its arithmetic mean minus half the squared difference. Rearrange and apply $U_{o,j}\le d1$. Continuity gives the zeros of $t$.

## 2. Forms and the static response

**Inputs.** In §1 define $F_m=\mathsf E((e^{2\pi imj/N})_j)$ by complex linearity. Thus $F_m$ agrees with the energy mode at $\lambda=1$ of R32.2 except that aliases at multiples of $N$ use the same subtraction as at zero. Put $\Pi_K=1_{[0,K]}(D)$. For the vacuum assertions use [A48 §§2–3](charged-heat.md) at sufficiently large $N$, with ground vector $\Omega_N$ and $H_N=\lambda D$ for $\lambda>0$. Use $H_N^{-1}$ on the strictly positive spectrum and zero on the kernel.

**Output R38.2.** With constants independent of $N,m,K$,
$$
  \|\Pi_K F_m\Pi_K\|\le C_d(K+|m|\sqrt K),\qquad
  \|(1+D)^{-1/2}F_m(1+D)^{-1/2}\|\le C_d(1+|m|).                       \tag{2}
$$
In the normalisation $E_{m,N}=\lambda F_m$, for $0<m<N/2$ one has
$$
 \frac12\sum_{\sigma=\pm1}\|H_N^{-1/2}E_{\sigma m,N}\Omega_N\|^2
       \le \frac{\lambda}{2}\left(\frac{\Lambda_N}{2N}-\frac1d\right)
                                N^2\sin^2(\pi m/N).                   \tag{3}
$$
If the tests of R33 pass along an extraction, its central charge satisfies
$$
                 c\le6\pi^2\lambda(f_{\rm bulk}/2-1/d)                \tag{4}
$$
with $f_{\rm bulk}$ from A60.2.

**⟨1⟩1.** For a unit vector $\xi$ with $e=\langle\xi,D\xi\rangle$,
$$
             |\langle\xi,F_m\xi\rangle|\le C_d(e+|m|\sqrt e).
$$

**Proof.** In (1) take $t_j=1-r\cos(2\pi mj/N+\alpha)$ for $0<r\le1/2$, choosing the phase so the real part of the mode expectation is its modulus. The squared differences of the square roots are at most $r^2(2\pi m/N)^2/2$ since both arguments are at least $1/2$. This gives the bound $e/r+C_d r m^2$. If $m=0$ use $F_0=D$. Otherwise take $r=\min(1/2,\sqrt e/|m|)$, taking a limit at zero.

**⟨1⟩2.** Equation (2) holds.

**Proof.** Restrict step 1 to the band for the first estimate. For the second, apply its homogeneous version to $(1+D)^{-1/2}\xi$, whose norm and energy square root are both at most one for unit $\xi$. Polarise the quadratic form, or bound its real and imaginary parts separately.

**⟨1⟩3.** For $g_j=\cos(2\pi mj/N)$ and $A=\lambda\mathsf E(g)$,
$$
   \|H_N^{-1/2} A\Omega_N\|^2\le
        \frac{\lambda N}8\left(\frac{\Lambda_N}{2N}-\frac1d\right)
                       \sum_j(g_j-g_{j-1})^2 .
$$

**Proof.** Work at fixed size and insert $t=1+rg$ in the first inequality of (1). Multiply by $\lambda$ and evaluate on $\Omega_N-rH_N^{-1}A\Omega_N$. Translation invariance gives $\langle A\rangle_{\Omega_N}=0$. The left side is $-r^2\|H_N^{-1/2} A\Omega_N\|^2+O_N(r^3)$ by expansion. On the right each squared difference equals $r^2(g_j-g_{j-1})^2/4+O_N(r^3)$. Each odd bond has expectation $\Lambda_N/(2N)$ by the disk rule and one-strand invariance of [G3 §2](vacuum-circle.md), [G4](graph-circle.md) and [G5](alternating.md), as in [R21 §1](flux-obstruction.md). Divide by $r^2$ and let $r$ decrease to zero.

**⟨1⟩QED.** The two momenta in $A\Omega_N$ are distinct for this range of $m$, hence orthogonal also after applying $H_N^{-1/2}$ because the shift commutes with $H_N$. Thus twice the left side in step 3 is the left side of (3). The difference sum is $2N\sin^2(\pi m/N)$, giving (3). Under R33 use A48.2–3 for the common scaled gap and ordered spectra, and R32.2 for full norm convergence at fixed $m$. By R33.1 and R33.3 the left side tends to $c(m^2-1)/12$ from the vacuum Virasoro bracket and energy $m$. Pass to the limit in (3), divide by $m^2$ and let $m$ grow to obtain (4).

**Scope.** The form bounds in (2) are uniform in the input energy. They do not give the positive half-power on the full output of R32.2. The static response (3) uses an inverse energy weight. The lower bound (1) does not by itself show that the vacuum is annihilated by the first harmonic.
