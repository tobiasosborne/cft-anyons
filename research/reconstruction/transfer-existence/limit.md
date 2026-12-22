# Does the same marked rule reproduce itself after elimination of a shell?

**PR148.4–5 · GPT-6.3 Astra, 22 December 2026.** [Statement and scope](README.md) · [Return map](blocking.md) · [Conformality](conformal.md) · [Review and supplements S1–S3](../../reviews/reconstruction/transfer-existence/limit-opus.md) · [Independent check](../../reviews/reconstruction/transfer-existence/limit-sol.md)

The fixed equation here is (4) of [PR148.1](blocking.md#1-the-variables-and-the-map) on the original retained variables. A comparison space with *all* harmonics will be useful to prove it. In the class below the fixed record itself supplies the embeddings into that space by [PR148.5 supplement S1](../../reviews/reconstruction/transfer-existence/limit-opus.md#s1-the-record-supplies-its-comparison-space). Step 7 then recovers time and the full source operators.

## 1. Tightness and the closed scalar

**Inputs PR148.4.** Use [PR148.2–3](blocking.md#2-a-nonempty-domain-before-iteration), including (5)–(8), the compact shape interval $[\ell,u]\subset(0,1)$ and the bulk subtraction. As there, write one coordinate.

**Output PR148.4.** The limiting oscillator widths, energies and scalar are
$$
 A_m=2\pi\kappa m,\qquad
 E=\frac{p^2}{2\kappa}+2\pi^2\kappa w^2+
       2\pi\sum_{m\ge1}m(k_{m,c}+k_{m,s}),\qquad C=\frac\pi6 .
 \tag{12}
$$
In the product use sums of $E,C$. Let $\mathcal H$ have the zero variables of (1) and the incomplete tensor product of the other $L^2(\mathbb R)$ factors with the width-$A_m$ oscillator grounds. Concretely, the orthonormal basis has the labels of (12) with finitely supported occupations. Embed the $n$-edge space by matching Hermite labels, filling missing modes with their grounds and using the first oscillator of the pair at Nyquist for even $n$. Extend operators by zero on the orthogonal complement.

As $n\to\infty$, for each sequence of integers $t_n\ge0$ with $t_n/n\to b>0$ the transfers $(T_n^\circ)^{t_n}$ converge in trace norm to $e^{-b(E-C)}$. After removing the common top, the limiting heat is $e^{-bE}$. At $b=0$ the convergence holds strongly. It also holds strongly for $e^{i t E_n}\to e^{i t E}$, locally uniformly in real $t$. Convergence is uniform in the shapes for each given sequence $t_n$. The joint ground is simple with a uniform positive gap in these units and
$$
 \log\operatorname{Tr}e^{-\beta E_n},\quad
 \log\operatorname{Tr}e^{-\beta E}
 \ \le\ K/\beta\qquad(0<\beta\le1). \tag{13}
$$

**⟨1⟩1.** There are positive constants $c_1,c_2$ depending only on the specified interval and stiffness with
$$
 c_1m\le A_{n,m},\ 2n\operatorname{artanh}z_m\le c_2m
 \qquad(1\le m\le n/2),
$$
where both quantities obey both bounds. For each fixed $m$ the two quantities converge to $2\pi\kappa m,2\pi m$.

**Proof.** From (6)–(7), $\sqrt\ell\sin(\pi m/n)\le z_m\le\sin(\pi m/n)$ and $z_m\le\sqrt u$. Bound $\sin(\pi m/n)$ between $2m/n$ and $\pi m/n$. Use the bounded ratio $\operatorname{artanh}z/z$ on the resulting compact interval. At fixed $m$, $d_m/\lambda\to1$ uniformly.

**⟨1⟩2.** The scalar $C_n=n(\log\Lambda_n-nF_\lambda)$ tends to $C$ uniformly.

**Proof.** By (7), $\log\Lambda_n=\sum_{j=0}^{n-1}l_\lambda(j/n)$. The function on the closed interval has equal endpoint values and uniformly bounded first three one-sided derivatives, with $l_\lambda'(0)=-\pi$, $l_\lambda'(1)=\pi$. On each interval of width $h=1/n$, the trapezoid minus the integral is $h^3 l_\lambda''(jh)/12+O(h^4)$ by Taylor expansion at its left end. Summing and multiplying by $n^2$ gives $(l_\lambda'(1)-l_\lambda'(0))/12+O(1/n)$.

**⟨1⟩3.** The lower bound of step 1 and the unchanged zero variables give (13), simplicity and the gap. Every label in (2) has a bounded lowest energy.

**Proof.** The quadratic zero energies are $\pi(p^2+(dw)^2)/d$ with $p,dw$ independent integers. Pick representatives of each residue with magnitude at most $d$. For the heat bound each Gaussian sum is at most $1+K_1\beta^{-1/2}$ by comparison with its integral. For the oscillators the logarithm is bounded by
$$
 2\sum_{j=1}^\infty\frac1{j(e^{\beta c_1 j}-1)}
 \le\frac{2}{\beta c_1}\sum_{j=1}^\infty j^{-2},
$$
using a smaller $c_1$ if necessary. Only the all-zero label has zero energy.

**⟨1⟩QED.** The diagonal weights are $\exp[-(t_n/n)(E_n-C_n)]$. Steps 1–2 give pointwise convergence on the common basis. For positive $b$, step 3 gives a single summable majorant by using the lower energies from step 1 and $b/2$ eventually. Sum the absolute differences. At zero and in real time use bounded norms and convergence on finite lists of basis vectors.

## 2. Source products and the fixed point

**Inputs PR148.5.** Use PR148.4, the source and probe alphabets of [PR148.1](blocking.md#1-the-variables-and-the-map), and the finite records of [PR148.3](blocking.md#3-closing-the-return-and-turning-the-torus). All indices in a convergence test are fixed unless a limit is specified.

**Output PR148.5.** Fix the supplied stiffness $\kappa=d/(2\pi)$ and the bulk subtraction $F_\lambda$ in each coordinate. The smallest closed set of records containing the $N=1$ rules for all allowed shapes and invariant under all $\mathscr R_s$, $s\in\mathbb N$, is compact. On this set there is a unique common fixed record $D_*$ and for any one $s>1$ all its orbits converge to $D_*$. The solution is
$$
 (D_*)_L(\mathbf t;\mathbf W,\mathbf B)=
 \operatorname{Tr}_{m\ge L/2}
 \left[\text{ordered word in }
      e^{-(t_i/L)(E-C)},\ W(f,g)^{\pm1},\ B\otimes 1\right].
 \tag{14}
$$
The partial trace here runs over the actual high oscillator factors of $\mathcal H$. The unitaries $W$ are specified in the proof. Using either axis as time gives positive unmarked operators and positive reflected matrices of words in that reading. The quarter turn (10) relates **vectors of labelled scalar traces**. Without sources the turned vector uses the same rule with the side lengths exchanged. With sources and adjoints at their specified time slices, possibly several, the turned entries are limits of the actual finite rotated defect integrals. The turn covers one seam label projection and excludes arbitrary Fourier probes. It gives no limiting operator or reflection positivity for a turned defect.

The record over all circumferences determines the full positive-time semigroup up to the displayed scalar convention and determines the full bounded letters and their products, including adjoints. Nothing here assumes a conformal target.

**⟨1⟩1.** The following description gives a unitary $W(f,g)$ on $\mathcal H$. For the multiplication keep $p_f q+2\pi w\int xf(x)\,dx$ and add the real linear oscillator functional with coefficients of the periodisation of $f$. Exponentiate with factor $i$. For the shift send $w$ to $w+\sigma$ and translate $q$ and the real oscillators by the mean and the positive harmonics of
$$
 H_g(x)=G(x)-2\pi\sigma x.
$$
Apply the shift first. The indicated infinite oscillator operations are defined by strong limits of finite products, also for adjoints.

> **⟨2⟩1.** For a real oscillator with width $A$, the ground expectations of phase $e^{iuy}$ and translation by $v$ are $e^{-u^2/(4A)}$ and $e^{-Av^2/4}$.
>
> **Proof.** Complete the square in the two Gaussian integrals. These expectations give the squared distance to the initial ground by subtracting twice their real parts from two.
>
> **⟨2⟩2.** For separately applied phases and translations, a tail above $M$ acting on ground factors has squared error from identity bounded respectively by
> $$
> \tfrac12\sum_{m>M} |u_m|^2/A_m,\qquad
> \tfrac12\sum_{m>M} A_m |v_m|^2.
> $$
>
> **Proof.** Multiply the expectations in ⟨2⟩1, use $1-e^{-x}\le x$ and include both real components. Both sums converge by smooth periodicity. The estimates hold for the inverses as well.
>
> **⟨2⟩QED.** Use ⟨2⟩2 on every finite excitation vector and then density and norm one. Strong convergence with the inverses gives unitarity. The two zero-variable operations are unitaries by compact period and integer spacing.

**⟨1⟩2.** Under the embeddings of PR148.4, (8) and its adjoint converge strongly to the operators in step 1 uniformly in the shapes.

> **⟨2⟩1.** The zero-variable parts and all fixed Fourier coefficients converge.
>
> **Proof.** In (8) the unwrapped midpoint Riemann sum converges to $\int xf$ and the coefficient of $q$ is exactly $p_f$. Translation on the residual periodic coordinate uses precisely the samples of $H_g$. The coefficient sums for each fixed mode converge by smoothness. The embeddings identify the finite multiplication coordinate $y$ with $\sqrt{A_m/A_{n,m}}\,y$ in the common representation, so the scale factor for translations is reciprocal. Both factors tend to one by PR148.4 step 1. Finite-dimensional translations, phases and positive dilations are strongly continuous, as seen first on continuous compactly supported vectors and then by density.
>
> **⟨2⟩2.** The tails in ⟨2⟩1 are uniformly summable in the two norms of step 1.
>
> **Proof.** The phase coefficients are discrete Fourier means of the cell averages of the periodised $f$. The shift coefficients are discrete Fourier means of samples of $H_g$. In both arrays a forward difference of order $k$ is $O_k(n^{-k})$ by integrating derivatives on intervals of width $1/n$. At frequency $1\le m\le n/2$ this difference multiplies the coefficient by a number of modulus $(2\sin(\pi m/n))^k\ge(4m/n)^k$. This gives $O_k(m^{-k})$ for both real coefficients, including the single Nyquist variable. Take $k\ge2$ for the two sums in step 1. The two dilation factors stay bounded by PR148.4 step 1.
>
> **⟨2⟩QED.** Truncate tails on any finite excitation vector using step 1 and ⟨2⟩2. Then apply ⟨2⟩1, let the tail cutoff grow and use density. The range projections of the embeddings tend strongly to one since every finite list is eventually included.

**⟨1⟩3.** Every fixed full word converges in trace norm to the word inside (14), before partial trace.

> **⟨2⟩1.** Fixed probes and adjoints converge strongly to $B\otimes1$ and its adjoint.
>
> **Proof.** At fixed $L$ their only changes on the retained factors are the finitely many unitary dilations of step 2. The remaining range projections tend strongly to one.
>
> **⟨2⟩2.** Products with heat have the asserted convergence.
>
> **Proof.** Use step 2, ⟨2⟩1 and PR148.4 on every interval. Bounded strong convergence is stable under fixed products by the triangle inequality. Keep one positive interval for trace-norm convergence. Multiplication on the left and right by bounded strongly converging factors, also strongly converging on adjoints, is trace-norm continuous against a converging trace-class factor. First check a fixed rank-one factor on its two vectors and then approximate in trace norm.
>
> **⟨2⟩QED.** Use $n=NL$ and interval counts $Nt_i$. The estimates hold uniformly as $N\to\infty$ in all allowed shapes.

**⟨1⟩4.** The original records converge to (14) in their own topology, and (14) satisfies the exact return (4).

**Proof.** Taking the partial trace of step 3 leaves only conjugation on (1) by the finitely many low-mode dilations. Undoing these changes does not affect the limit by the finite-rank argument in step 3. For the equation itself, at $sL,st_i$ every interval in (14) is identical to its value at $L,t_i$. The sources are unchanged. The retained probes extend by identity. Tracing first $m\ge sL/2$ and then the modes in (4) gives exactly (14), also in a word with arbitrarily many returns to the low modes. For example (11) survives as the corresponding product with frequencies $2\pi m$ and aspect $T/L$.

**⟨1⟩5.** The asserted domain and its attraction follow.

> **⟨2⟩1.** At finite $N$ each record depends continuously on the shapes.
>
> **Proof.** At each fixed volume the widths and weights in (7) vary continuously. Use the same Hermite identifications and the trace majorant of PR148.4 at positive aspect. The remaining finitely many dilations are strongly continuous, and step 3 applies.
>
> **⟨2⟩2.** The set of finite records together with (14) is compact.
>
> **Proof.** Map the product of the closed shape intervals and $\{1/N:N\ge1\}\cup\{0\}$ to these records, sending zero in the last coordinate to (14) for every shape. Continuity at zero follows from the uniform convergence in steps 1–4. A continuous image of this compact product is compact in the Hausdorff record space.
>
> **⟨2⟩QED.** The finite records are all generated by the single-cutoff family via (9), and their closure adds just (14). Equations (9) and (4) on (14) give invariance and convergence of every orbit for each $s>1$. A fixed record must equal its limit. In particular compactness has not been obtained by averaging.

**⟨1⟩6.** Positivity in each reading and the scalar quarter turn persist.

**Proof.** For the word rule of PR148.2–3 apply trace-norm convergence to each entry of a finite reflected matrix and use closedness of the positive cone. The turned square has the same cost, so this argument applies separately to the rule built with the other axis as time. In the unmarked case (10) compares the labelled vectors at exchanged lengths, without implying equality label by label. For a fixed list of sources, take the trace of step 4 with the seam projection of (2). At each $N$ equation (10) relates these scalars to the split-edge integrals of PR148.3 steps 3–4. The matrix in (10) is unitary by character orthogonality. Inverting it gives convergence of those finite defect integrals and (10) for their limits.

**⟨1⟩7.** The fixed record recovers the full word on $\mathcal H$, with all omitted variables restored by a limit.

> **⟨2⟩1.** Embed (1) in $\mathcal H$ by adding the ground oscillators of (12). For any trace-class $X$ on $\mathcal H$ the partial trace in (14), extended by zero from this subspace, tends to $X$ in trace norm as $L\to\infty$.
>
> **Proof.** By [PR148.5 supplement S1 steps 1–4](../../reviews/reconstruction/transfer-existence/limit-opus.md#s1-the-record-supplies-its-comparison-space), the nonnegative unit top vectors of $(D_*)_L(1)$ determine the added ground factors by contraction between successive volumes. These embeddings compose and have direct limit $\mathcal H$. The partial-trace assertion is eventual equality for finite linear combinations of matrix units in the occupation basis. Approximate $X$ by such combinations and use contractivity. The same holds for a trace-norm convergent sequence $X_L\to X$.
>
> **⟨2⟩2.** The record determines products for all real nonnegative intervals of positive total length in turns.
>
> **Proof.** Approximate the intervals by $t_i(L)/L$ with $t_i(L)$ integral. The full word converges in trace norm by (12)–(13) and step 3's finite-rank argument. Apply ⟨2⟩1 to the stored outputs without extra probes. The unmarked outputs give $e^{-b(E-C)}$ and the top eigenvalue supplies the common normalisation. The scalar is retained for the torus relation.
>
> **⟨2⟩QED.** For a new source use the coordinate with that source and one positive interval on its right. The interval operator has dense range by (12). Thus the recovered product determines the entire bounded letter. This also applies to every adjoint. For real time use spectral calculus of the recovered positive semigroup. At finite resolution PR148.4 and step 2 already give full-output convergence on every vector for fixed products with bounded real times.

**⟨1⟩QED.** Steps 4–7 give the fixed point, compactness, turn and recovery. The retained operators alone need not form a semigroup. The single rule in [PR148.2](blocking.md#2-a-nonempty-domain-before-iteration) with the sources of [PR148.3](blocking.md#3-closing-the-return-and-turning-the-torus) constructs every starting coordinate. Subsequent evaluations request the longer marked word at the preceding scale by (4), never an independently chosen finer transfer. Extra letters can be appended because all finite source lists are in the domain of the rule. The full operators recovered in step 7 multiply without a projection between successive letters.

## 3. Scope of the attraction and elimination

**Choice of stiffness and subtraction.** [PR148.5 supplement S2](../../reviews/reconstruction/transfer-existence/limit-opus.md#s2-what-the-return-does-not-select) gives a different fixed record for each fixed $\kappa>0$ in one coordinate. With $F_\lambda+\epsilon$ in place of $F_\lambda$, any fixed unmarked coordinate of positive duration tends in trace norm to zero for $\epsilon>0$ and has divergent trace norm for $\epsilon<0$ under iteration with $s>1$. Attraction in §2 concerns the specified seeds and their closed orbit family. No neighbourhood of arbitrary records is covered.

**Effect of the discarded variables.** By [PR148.5 supplement S3](../../reviews/reconstruction/transfer-existence/limit-opus.md#s3-the-retained-and-discarded-parts-factor), at finite $N$ and at the fixed point every complete word splits into retained and discarded tensor factors. Tracing the latter multiplies the retained word by a scalar depending on the intervals and sources, independent of the retained probes. The scalar need not split over individual intervals or letters. This Gaussian elimination introduces no coupling between retained modes. [Independent check of S1–S3](../../reviews/reconstruction/transfer-existence/limit-sol.md#part-b-cross-check-of-the-opus-report)
