# Can a static change of the bonds test the wave law?

*18 December 2026. PR34, by GPT-6.3 Astra. [Review](../reviews/reconstruction/ground-response.md).*

On the $3^{\mathbb Z_4}$ trial, change the strength of the energy density around the circle by a cosine of frequency two. A successful limit requires a squared ground-vector derivative of at least $1/16$ in the limit inferior. In the whole weak window of [PR26](weak-channel.md) the corresponding reduced response is $O(1/N)$. This test has no fitted velocity. There is also a static version of the full wave test.

## 1. Inverse-energy control

**Inputs.** Take [PR10 T-A and T-B](pressure.md#1-bonds-measurements-and-the-spatial-transfer) with the finite reflection hypothesis on large even rings. Use the energy $D_n=n(\Lambda_n1-L_n)$ and Fourier modes $E_{m,n}$ of [PR1 §1](principle.md#1-the-underlying-data), with $h_j=-B_j-(A_j+A_{j+1})/2$. Work on the unit puncture or ordinary closed heights, with a normalised ground $\Omega_n$ on that space. The inequality PR10 (2) holds on either by [L3](../tube-paths.md). Write $P_0$ for the whole kernel projection of $D_n$ and $R_n$ for its inverse on $1-P_0$, zero on $P_0$. For a real array $a$ let
$$
     E_n(a)=n\left(\sum_j a_j h_j+\bar a\Lambda_n1\right),\qquad
                  \bar a=n^{-1}\sum_j a_j .
$$
For a fixed nonzero integer $m$ and $n>2|m|$ put $a_m(j)=\cos(2\pi mj/n)$ and define
$$
    \chi_{m,n}=\|R_n E_{m,n}\Omega_n\|^2,\qquad
    \chi^{\cos}_{m,n}=\|R_n E_n(a_m)\Omega_n\|^2 .                     \tag{1}
$$

**Output PR34.1.** With no gap assumption,
$$
 \begin{split}
  P_0 E_n(a)P_0&=0,\qquad
  \|R_n^{1/2} E_n(a)\Omega_n\|^2
       \le \frac{\|A\| n}{8}\sum_j(a_j-a_{j-1})^2,\\
  \|1_{(K,\infty)}(D_n)R_n E_{m,n}\Omega_n\|^2
       &\le \pi^2\|A\|m^2/K\qquad(K>0).                              \tag{2}
 \end{split}
$$
The last inequality holds for all integer $m$ with the alias convention of PR1. For a simple ground $\chi^{\cos}_{m,n}$ is its fidelity susceptibility, the squared norm of the ground-vector derivative orthogonal to the unperturbed line when multiplying $h_j$ by $1+x a_m(j)$ and differentiating at $x=0$.

**⟨1⟩1.** The first line holds.

> **⟨2⟩1.** At fixed $n$ and $a$ one has
> $$
>     D_n+xE_n(a)\ge
>       -\left(\frac{\|A\|n}{8}\sum_j(a_j-a_{j-1})^2+o(1)\right)x^2 1
> $$
> as real $x\to0$.
>
> **Proof.** Insert $1+x a_j$ in PR10 (2) and differentiate the square root at one. Both signs are allowed in a neighbourhood of zero. Test the bound on each ground vector to get zero linear term and polarise to get the first identity.
>
> **⟨2⟩QED.** Test the inequality on $\Omega_n-xR_n E_n(a)\Omega_n$. The squared norm is $1+O_n(x^2)$ and the coefficient of $x^2$ on the left is $-\langle E_n(a)\Omega_n,R_n E_n(a)\Omega_n\rangle$, using $D_n R_n=1-P_0$. Divide by $x^2$ and let $x\to0$ before changing the size.

**⟨1⟩2.** For $m$ not a multiple of $n$,
$$
             \|R_n^{1/2} E_{m,n}\Omega_n\|^2\le\pi^2\|A\|m^2 .
$$

**Proof.** Use cosine and sine in step 1 and bound the complex squared norm by twice the sum of their squared norms. The two difference sums add to $n|1-e^{2\pi i m/n}|^2$. Apply $|1-e^{ix}|\le |x|$. At a multiple of $n$ the ground output of the raw mode is proportional to the vacuum and is killed by $R_n$.

**⟨1⟩QED.** The tail in (2) follows by the spectral theorem. At a fixed size with simple ground take a unit eigenvector differentiable for small real $x$, choosing zero phase derivative on the ground line. Such a choice follows by integrating the finite resolvent around the isolated eigenvalue and normalising the projection of the original vector. Differentiate its eigenvalue equation, project off the ground line and apply $R_n$. Its derivative is $-R_n E_n(a_m)\Omega_n$ since any added scalar drops out. Rescaling the Hamiltonian by $n$ does not change this vector.

## 2. Two profiles and no time evolution

**Inputs.** Keep §1 with a simple ground and a uniform positive lower bound $g$ on the scaled gap on the space used, as follows for closed heights from [PR31 (C)](closed-test.md#1-before-assuming-a-gap-on-all-punctures). Fix $0<r<1$, $v>0$. Use the absolutely convergent real profiles
$$
   a(x)=\sum_{m\ne0}r^{|m|}e^{2\pi i m x},\qquad
   b(x)=\sum_{|m|\ge2}|m|r^{|m|}e^{2\pi i m x},
$$
sampled at $j/n$. No zero-frequency coefficient is required. Put $X_n=R_n E_n(a)\Omega_n$, $Y_n=R_n^2 E_n(b)\Omega_n$.

**Output PR34.2.** Under these assumptions the full vacuum condition (III) of PR1 at speed $v$ is equivalent to
$$
                            \|X_n-vY_n\|\to0.                        \tag{3}
$$
In a reconstruction satisfying PR1, on each common extraction and for $m\ge1$,
$$
   \lim_n\chi_{\mp m,n}=\frac{c_\pm}{12}\frac{m^2-1}{m},
       \qquad
   \lim_n\chi^{\cos}_{m,n}
               =\frac{c_++c_-}{48}\frac{m^2-1}{m}.                  \tag{4}
$$
The charge formulas use reflection through the estimate (2). The charges need not be equal.

**⟨1⟩1.** Equation (3) is equivalent to vanishing, for every fixed $m\ne0$, of the norm of
$$
       \left(1-\mathbf1_{|m|\ge2}\,v|m|R_n\right)
                                R_n E_{m,n}\Omega_n .                 \tag{5}
$$

**Proof.** From §1 step 2 and the gap, the tail beyond $|m|>L$ in the profile difference has norm at most a fixed constant times $\sum_{|m|>L}r^{|m|}|m|(1+v|m|/g)$, including aliases. The mean subtraction on sampling is killed by $R_n$. In any fixed truncation the terms are mutually orthogonal for $n>2L$ by translation symmetry of the ground line and the distinct mode phases. Use the tail first to bound each fixed term from the full difference and then let $L$ increase. The converse follows by summing finite lists and removing the tail.

**⟨1⟩2.** For each fixed mode (5) has norm tending to zero exactly when that mode passes (III).

> **⟨2⟩1.** On $g\le x\le K$ the absolute values of the two scalar multipliers applied to $E_{m,n}\Omega_n$ are comparable up to fixed positive factors.
>
> **Proof.** For $|m|\ge2$ they are the moduli of $(x-v|m|)/x^2$ and $(e^{-t x}-e^{-tv|m|})e^{-a' x}$ at any fixed $a',t>0$. The ratio has a positive continuous extension at the common simple zero. For $|m|=1$ compare $1/x$ to $e^{-a'x}$, which also suffices for the first part of (III). There is no ground component for a fixed nonzero mode at large sizes by §1 step 1.
>
> **⟨2⟩QED.** Above $K$, the norm of (5) is at most $(1+v|m|/K)\pi\sqrt{\|A\|}|m|/\sqrt K$ by (2). For the heat multipliers use §1 step 2 and the supremum of $\sqrt{x}e^{-a' x}$ above $K$, with a factor at most two. Both errors vanish as $K\to\infty$ after the size limit. Apply the comparison on the remaining band.

**⟨1⟩3.** In a PR1 limit $\chi_{\mp m,n}$ converges to the indicated expression.

**Proof.** Under the ordered comparisons of [PR4 Q1](wave.md) the mode entries of $E_{\mp m,n}/v$ converge. Apply the bounded-band multiplier $v R_n$ out to each cutoff avoiding the limiting energies. The gap controls its discontinuity at zero. The tail in (2) proves full norm convergence of the resulting vectors as the cutoffs increase. On the vacuum the limiting mode is the single creator $L^\pm_{-m}$ or zero by Q4, with energy in the $D_n$ units equal to $v m$ in the nonzero case. Thus the inverse gives $L^\pm_{-m}\Omega/m$. Its squared norm is $c_\pm(m^3-m)/(12m^2)$ by the bracket and the vacuum zero mode. The same calculation holds on closed heights by L3.

**⟨1⟩QED.** Combine steps 1–2. The two opposite modes are orthogonal on the vacuum eventually, so the real cosine has squared response one quarter of their sum. Apply step 3.

## 3. A threshold and a control at order four

**Inputs.** Use [PR32](four-arms.md) on ordinary closed heights with the density from PR20. Use [PR33](repeated-labels.md) for the conditional lower bound. For the control allow every real direction and the coefficient $t$ of [PR26](weak-channel.md), with all sufficiently large even $n$. In that case take any normalised unit-puncture ground embedded in heights, and retain the reduced inverse of §1 even for a degenerate ground.

**Output PR34.3.** For any fixed PR20 coupling passing PR31,
$$
                   \liminf_n\chi^{\cos}_{2,n}\ge 1/16 .              \tag{6}
$$
For some $\eta>0$, whenever $|t|\le\eta/\sqrt n$, the entire low band of PR26 on closed heights has block translation equal to the identity, and
$$
                \chi^{\cos}_{2,n}=O(1/n)                             \tag{7}
$$
uniformly in the contrast and field. At a degeneracy (7) concerns the reduced response in (1).

**⟨1⟩1.** In the uniform height model of [PR22](hyperbolic-row.md) with $M=4n$, the fine shift squared is the identity on the zero-free band at all large sizes.

> **⟨2⟩1.** For a zero-free row eigenvalue $t_M(z)$,
> $$
>      \left|\left.\partial_y\log|t_M(x+iy)|\right|_{y=0}\right|\le C e^{-cM},
>                      \qquad 0\le x\le\gamma/2 ,
> $$
> where the left side means the absolute value of the derivative at $y=0$.
>
> **Proof.** Write $v=M g-\log|t_M|$ with the harmonic function of PR22.3. Its norm is exponentially small throughout the strip. Its harmonic extension into a fixed left collar is also exponentially small by PR22 (5) and the absence of zeros there, as in PR22.3 step 4 with the zero sum empty. Interior derivative bounds on fixed disks along the indicated segment give the same estimate for $\partial_y v$. The function $g$ is even in $y$ by its data, giving the assertion.
>
> **⟨2⟩QED.** Choose a continuous argument along the segment. By the Cauchy–Riemann equations its change is exponentially small. The value at $\gamma/2$ is real nonzero by PR22.1 and absence of zeros. The phase at zero is the eigenvalue of the fine shift by PR22 (1). Both signs belong to the $M$th roots of unity and the distance between distinct roots is at least $4/M$. Thus the phase is exactly a sign for all large sizes. Use simultaneous diagonalisation.

**⟨1⟩2.** The blocked shift remains the identity on the entire indicated band at all allowed fields.

**Proof.** At zero the blocked shift is the fourth power of the fine shift or its inverse. Restrict step 1 to the base parity of the ordinary heights by [PR23.3](massive-count.md#3-count-and-temperature-in-the-quantum-chain). These are exactly the low states of PR24.3 and PR28 by spectral separation. By L3 the PR26.3 gap to the remaining spectrum also holds on ordinary heights throughout the stated interval, reducing $\eta$ if needed. The spectral projection onto that band varies continuously along the line from zero to $t$ at fixed $n$. It commutes with the fixed blocked translation. Its intersection rank with each translation eigenspace is continuous and integer valued, hence constant.

**⟨1⟩QED.** The second harmonics from a ground state in step 2 have nontrivial blocked momenta, so their outputs miss the whole band. The remaining scaled energies are at least $c n$ with $c>0$ uniform by PR26.3. Apply (2) with $K=cn/2$. For a successful fixed coupling, [PR32.3](four-arms.md#3-time-reversal) and PR33.3 give $c_+=c_-\ge1$. At $m=2$, (4) gives $c_+/16$ on each extraction. Every size sequence admits such a further extraction, proving (6).

**Use.** Equations (6) and (7) separate a necessary change in the ground line from the bulk response in [PR27](channel-response.md). A large value of one susceptibility alone would not prove either spectral condition or the wave law.
