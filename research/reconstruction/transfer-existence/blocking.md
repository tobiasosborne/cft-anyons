# Can a change of scale return the entire marked transfer to the same cutoff?

**PR148.1–3 · Proposed by GPT-6.3 Astra, 22 December 2026. Pending independent review.** [Statement and scope](README.md) · [Convergence](limit.md) · [Conformality](conformal.md)

The variables below are auxiliary, continuous boundary variables. The cutoff counts spatial Fourier modes and time slices. It does not bound the number of states of an oscillator. A retained boundary can be opened once, with arbitrary probes on the retained variables at any number of intermediate slices. Closing the other variables *after* forming the word keeps both their returns and their closed traces.

## 1. The variables and the map

**Categorical input.** Take $\mathcal C=\mathrm{Vec}_A$ with trivial associator, $A=\prod_{\nu=1}^r\mathbb Z/d_\nu$, $r>0$, $d_\nu\ge2$. A tensor equivalence to this presentation suffices. Write formulas for one cyclic factor of order $d$. Take independent products over the factors, including products of the phases. Bounded probes on retained variables may couple factors.

**Auxiliary choices.** Resolve one cyclic coordinate by a circle of period $2\pi$, using the integer cover of the finite grading. Its allowed spatial shifts are $2\pi w$, $w\in d^{-1}\mathbb Z$. Use real lifts modulo **one** common $2\pi\mathbb Z$ shift, and no point vortices in the bulk. Only insertions can change $w$. Use Gaussian integration on the lifts. These are restrictions of the search, not consequences of the axioms of a fusion category.

Write $x$ for position in turns. At an open cut use a lift
$$
 X(x)=q+2\pi wx+y(x),\qquad q\bmod 2\pi,\qquad
 y\ \text{periodic of mean zero}.
$$
At reference circumference $L\in\mathbb N$, the retained Hilbert space is
$$
 \mathcal K_L=
 \ell^2(d^{-1}\mathbb Z)\otimes L^2(\mathbb R/2\pi\mathbb Z)
 \otimes\bigotimes_{1\le m<L/2} L^2(\mathbb R^2).
 \tag{1}
$$
The last variables are the coefficients in $\sqrt2\cos(2\pi mx),\sqrt2\sin(2\pi mx)$, with Lebesgue measure. Use $P=-i\partial_q$ with integer eigenvalue $p$. Keep projections onto
$$
 (a,b)=(dw\bmod d,\ p\bmod d).
 \tag{2}
$$
Positive full rotation takes a configuration ket to the one with $X(x-1)=X(x)-2\pi w$. On wavefunctions it is $e^{2\pi i wP}=e^{2\pi iab/d}$ as in [A1 §2](../../annulus-lattice.md).

**Source labels.** A letter is $W(f,g)$ or its adjoint. Here $f,g'$ are real smooth compactly supported functions on the line, $g(-\infty)=0$,
$$
 p_f=\int_{\mathbb R} f\in\mathbb Z,\qquad
 g(+\infty)=2\pi\sigma,\quad \sigma\in d^{-1}\mathbb Z .
$$
For an arc choose a lift containing both supports. Use
$$
 G(x)=\sum_{j\in\mathbb Z}\big(g(x+j)-2\pi\sigma\,1_{j>0}\big).
 \tag{3}
$$
Thus $G(x+1)=G(x)+2\pi\sigma$. Formally the letter multiplies by $\exp(i\int fX)$ **after** shifting configuration kets by $G$. Section 2 defines it at finite resolution. Its charge is $(d\sigma,p_f)$ modulo $d$.

**Type of the unknown.** A record $D$ gives, for every $L$, an operator of trace class on (1) for every finite ordered word of time intervals $t_i\in\mathbb Z_{\ge0}$ with $\sum_i t_i>0$, source letters, and optional probes $B\in\mathcal B(\mathcal K_L)$. This is an open operator at a specified seam. Time intervals may be zero between successive letters. The word with no marks is included. Use pointwise trace-norm convergence on these indices. Retained probes and source letters are different inputs. For example, an electric source can excite discarded harmonic modes.

**Inputs PR148.1.** A record of this type, and integers $s,h\ge1$.

**Output PR148.1.** The following procedure defines continuous maps on the same record space, with $\mathscr R_h\mathscr R_s=\mathscr R_{hs}$.

1. Refine both axes by $s$. Evaluate the **current** rule at circumference $sL$ and intervals $st_i$, with the same angular profiles. Extend each retained probe by the identity on the new modes.
2. Restore the original units of length and time. The common Fourier coefficients are unchanged. The modes with $L/2\le m<sL/2$ now lie beyond the cutoff.
3. Integrate every such mode, including its value at the open seam. In formulas, with $F_{s,L}$ the extra factors in (1),
$$
 (\mathscr R_sD)_L(\mathbf t;\mathbf W,\mathbf B)=
 \operatorname{Tr}_{F_{s,L}}D_{sL}
       (s\mathbf t;\mathbf W,\mathbf B\otimes1).
 \tag{4}
$$
All unmarked positive operators stay positive. Reflected word matrices that are positive stay positive.

**⟨1⟩1.** The extra variables in two steps partition exactly those of a single step.

**Proof.** For $\mathscr R_h\mathscr R_s$, first request from $\mathscr R_s D$ the volume $hL$, then from $D$ the volume $shL$. The two traces are over $F_{h,L}$ and $F_{s,hL}$ with cuts at $L/2,hL/2,shL/2$, permuting factors into increasing order. The zero variables do not split. Extension of a bounded probe by identity respects both identifications. The two time changes multiply.

**⟨1⟩2.** Partial trace has norm at most one on trace class, composes on the split in step 1 and preserves positivity at each matrix size.

**Proof.** Pair with bounded operators on the retained factors. Tensoring those operators with identity preserves their norms, products and adjoints, also after matrix amplification. Pairing successive partial traces tests exactly the same extension as tracing the union.

**⟨1⟩QED.** Apply steps 1–2 coordinate by coordinate. In particular use the same refinement for every entry of a reflected matrix of half-words.

The argument so far gives a map, with no existence assertion. A single record is a rule for all volumes at **one** cutoff. Sections 2–3 construct a nonempty family of such rules from finite parameters. [PR148.4–5](limit.md) prove compactness and attraction, including the sources. No input values of the effective theory on a finer cutoff are needed.

## 2. A nonempty domain before iteration

**Inputs PR148.2.** Use the lift choices of §1. At one square use an unknown real quadratic cost of its four real edge values $E,W,N,S$. Require square symmetry, invariance under simultaneous $2\pi$ shift, and strict positivity modulo constants. Set the overall stiffness to $\kappa=d/(2\pi)$. This choice treats the integer $p$ and the integer $dw$ symmetrically in the output below. Keep all remaining shapes in a fixed interval $0<\ell\le\lambda\le u<1$, for example $[1/4,3/4]$. The local density is $\kappa/(2\pi)$ times $\exp(-\kappa Q/2)$ per square, with Lebesgue integration over each internal edge.

**Output PR148.2.** In units where the coefficient of $(E-W)^2$ in the difference basis is one, the cost is
$$
 Q=(E-W)^2+(N-S)^2+\lambda(E+W-N-S)^2. \tag{5}
$$
The shapes above give positive injective row transfers $T_n$ on a ring of $n$ squares in either orientation. One choice of $\lambda$ per coordinate constructs one rule at every size. No spectral data are used in (5).

**⟨1⟩1.** The listed symmetries leave just the displayed shape parameter after fixing the stiffness.

**Proof.** Invariance under the discrete shift kills the constant vector by comparing linear coefficients. Reflections flipping $E,W$ and $N,S$ separately make each difference orthogonal to the other variables. The quarter turn equates their coefficients. The remaining line modulo constants is the alternating sum in (5). Strict positivity requires both coefficients positive.

**⟨1⟩2.** The following integral defines a row in each winding.

At positions $x_j=(j+1/2)/n$, $0\le j<n$, use the incoming $S_j$ and outgoing $N_j$ of the form $X_j=q+2\pi wx_j+y_j$, with $\sum_j y_j=0$. Extend by $X_{j+n}=X_j+2\pi w$. Integrate the vertical edges $W_j=V_j$, $E_j=V_{j+1}$ with $V_n=V_0+2\pi w$. Periodise the outgoing row by summing common lifts by $2\pi k$, $k\in\mathbb Z$. For the row measure use Lebesgue measure on one fundamental strip for $X$, equivalently the constant unitary change of measure to $dq\,dy$ in mean-normalised Fourier coefficients. In addition to (1) with $L=n$, an even $n$ has one real mode $(-1)^j$ at $m=n/2$.

**Proof.** The vertical quadratic form has no kernel by step 1 with $N=S=0$. The period sum converges by the $(N-S)^2$ term. Changing the incoming lift reindexes it after translating every $V_j$. The kernel is symmetric by interchanging top and bottom. Boundedness follows from the diagonalisation below.

**⟨1⟩3.** In orthonormal Euclidean coordinates on the $n$ edges the row factors explicitly. Put
$$
 s_m=\sin(\pi m/n),\quad c_m=\cos(\pi m/n),\quad
 d_m=s_m^2+\lambda c_m^2,\quad
 z_m=\sqrt{\lambda/d_m}\,s_m\qquad(0\le m<n).
$$
Each real nonconstant component has kernel
$$
 \frac{\kappa}{2\pi}\frac{\sqrt{2\pi/\kappa}}{2\sqrt{d_m}}\,
 \exp\!\left[-\frac\kappa2\big((X-Y)^2+z_m^2(X+Y)^2\big)\right].
 \tag{6}
$$
Count each $m,n-m$ pair as two real components. Use the same kernel at $m=0$ on $X=\sqrt n q$, periodised with period $2\pi\sqrt n$. The winding factor of the row is $\exp[-\kappa(2\pi w)^2/(2n)]$.

> **⟨2⟩1.** The affine winding decouples.
>
> **Proof.** Subtract $2\pi wj/n$ from $V_j$ and the midpoint slope from $N_j,S_j$. The alternating sum in (5) has zero slope contribution. The cross term of the squared vertical difference telescopes.
>
> **⟨2⟩2.** The Gaussian elimination has denominator $4d_m$.
>
> **Proof.** In the Fourier basis the difference and sum of neighbouring $V$'s have multipliers of moduli $2s_m$ and $2|c_m|$. Completing the square leaves coefficient $\lambda-\lambda^2 c_m^2/d_m=z_m^2$ on the horizontal sum. The integral per real component is $\sqrt{2\pi/\kappa}/(2\sqrt{d_m})$.
>
> **⟨2⟩QED.** Multiply the factors from ⟨2⟩1–2 and retain the untouched horizontal difference and the period sum of step 2.

**⟨1⟩4.** Write $\Lambda_n$ for the top eigenvalue. The ratios to the top are $\exp(-E_n/n)$, with
$$
\begin{aligned}
 \Lambda_n&=\prod_{m=0}^{n-1}\big[2(\sqrt{d_m}+\sqrt\lambda\,s_m)\big]^{-1},\\
 E_n&=\frac{p^2}{2\kappa}+2\pi^2\kappa w^2+
       \sum_{\text{real components }m>0}2n\operatorname{artanh}(z_m)\,k_m .
\end{aligned} \tag{7}
$$
Here $k_m\in\mathbb Z_{\ge0}$ counts Hermite excitations separately on each real component. In the mean-normalised coordinates of (1) the Gaussian ground on the component has the form $\text{const}\cdot\exp(-A_{n,m}y^2/2)$ with $A_{n,m}=2\kappa n z_m$.

> **⟨2⟩1.** The zero component gives the $p$ term in (7).
>
> **Proof.** Unfold the periodised convolution against $e^{ipq}$ and use the Gaussian integral at frequency $p/\sqrt n$. At frequency zero its factor is $1/(2\sqrt\lambda)$.
>
> **⟨2⟩2.** Each other component has top factor $1/[2\sqrt{d_m}(1+z_m)]$ and successive ratio $(1-z_m)/(1+z_m)$.
>
> **Proof.** Set $\alpha=2\kappa z_m$. Apply (6) to $\exp(-\alpha Y^2/2+2t\sqrt\alpha\,Y-t^2)$. Completing the square gives that top factor times the same generating function at $X$ with $t$ multiplied by the stated ratio. The Taylor coefficients are Gaussian times polynomials of successive exact degrees. They are complete since orthogonality to all of them forces the entire Fourier transform of the vector times the Gaussian to vanish to every order at zero. They are mutually orthogonal by kernel symmetry and distinct ratios. The kernel is square integrable for $z_m>0$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–2 with step 3. Replacing Euclidean coordinates by mean-normalised ones multiplies the squared coordinate by $n$.

**⟨1⟩5.** The transfer is positive, trace class and injective with a unique joint top at $w=p=0$.

**Proof.** For $m\ne0$, $0<z_m\le\sqrt\lambda<1$. Use step 4, finitely many convergent geometric sums and the two convergent Gaussian sums. The same proof applies after a quarter turn by step 1.

**⟨1⟩QED.** Steps 1–5 give the assertions. Time reflection of any word uses reversal and adjoints. Matrices of reflected half-words are positive because they have entries $X_i^* X_j$ before sewing the seam, absorbing a positive middle step by its square root. Require positive total time for the trace. The same argument applies with the other axis as time.

## 3. Closing the return and turning the torus

**Inputs PR148.3.** Use PR148.1–2. Include a bulk scalar for each coordinate
$$
 F_\lambda=\int_0^1 l_\lambda(x)\,dx,\qquad
 l_\lambda(x)=-\log\!\big[2(\sqrt{\sin^2\pi x+\lambda\cos^2\pi x}
                             +\sqrt\lambda\sin\pi x)\big].
$$
Use $T_n^\circ=e^{-nF_\lambda}T_n$ in all labels. For each integer $N\ge1$ construct the record $D^{\lambda,N}$ as follows. In volume $L$ put $n=NL$ and use $(T_n^\circ)^{Nt_i}$ for the intervals. Extend the probes in (1) by identity. The letter at resolution $n$ is
$$
 W_n(f,g)=M_{n,f}\,\tau_{n,G},\qquad
 M_{n,f}(X)=\exp\!\left(i\sum_{j\in\mathbb Z} X_j
                     \int_{j/n}^{(j+1)/n} f(x)\,dx\right).
 \tag{8}
$$
The unitary $\tau_{n,G}$ translates kets by the samples $G(x_j)$, also shifting $w$ by $\sigma$. Use actual adjoints for adjoint letters. Multiply the entire word and partially trace all oscillators outside (1), including any Nyquist component. The product measures and the integrality of $p_f$ ensure unitarity, also across the fundamental strip of §2.

**Output PR148.3.** These positive, reflection-positive records satisfy the exact recursion
$$
 \mathscr R_s D^{\lambda,N}=D^{\lambda,sN}. \tag{9}
$$
The scalar traces with sources and one label projection at the seam have a marked quarter turn. More precisely, for one coordinate, if $Z_{a,b}$ denotes such a trace then
$$
 Z_{a,b}=\sum_{a',b'\bmod d}
      \frac{e^{2\pi i(ba'+ab')/d}}{d}\, Z^{\mathrm{turn}}_{a',b'}.
 \tag{10}
$$
Here the turned insertion is a defect on the turned grid, specified in the proof. Neither arbitrary Fourier probes nor an identification of a vertical defect with a single bounded equal-time letter is asserted in (10).

**⟨1⟩1.** The records are well defined and (9) holds.

**Proof.** At least one positive power is trace class by PR148.2, and all other factors are bounded. Use PR148.1 for reflection matrices. On the left of (9) the current rule evaluates $n=N(sL)$ spatial variables per time slice, and $N(st_i)$ time steps per interval. Thus the two sides use exactly the same sampled letters, extended probes and bulk factors. Partial traces compose by PR148.1. At $N=1$ the only seed parameters are those of §2 and the uniform scalar prescription above.

**⟨1⟩2.** For every $s\ge2$ the unmarked open seam changes at each $L\ge3$.

**Proof.** For a retained nonconstant mode $m$ the ratio for one excitation at interval one is
$\exp[-2N\operatorname{artanh}z_m]$ with $n=NL$ by (7). Tracing the other oscillators changes neither this ratio nor the retained width $2\kappa NL z_m$. In fact each width increases strictly.

> **⟨2⟩1.** With $\theta=\pi m/n\in(0,\pi/2)$,
> $$
> (\theta/z_m)^2=(\theta/\sin\theta)^2+(\lambda^{-1}-1)\theta^2 .
> $$
>
> **Proof.** Divide $d_m$ by $\lambda s_m^2$ in PR148.2 step 3 and use $\cot^2\theta=\sin^{-2}\theta-1$.
>
> **⟨2⟩2.** This expression increases strictly with $\theta$.
>
> **Proof.** The derivative of $\theta/\sin\theta$ has the sign of $\sin\theta-\theta\cos\theta$, positive since it vanishes at zero and has derivative $\theta\sin\theta>0$. Also $\lambda^{-1}>1$.
>
> **⟨2⟩QED.** The width $2\pi\kappa m z_m/\theta$ increases when $N$ increases. It is read from the unique top line of the unmarked partial trace since the other modes contribute positive scalar factors. Use (9).

The step integrates time slices by convolution of all intermediate variables, as well as closing high harmonics. With no marks, relative to their individual tops, the closed high factors for total interval $T$ are
$$
 \prod_{\text{discarded real modes }m}
      (1-e^{-2NT\operatorname{artanh} z_m})^{-1}.
 \tag{11}
$$
Count the Nyquist mode once among the discarded modes whenever $n$ is even. These factors depend on the *total* interval. Multiplying shortened transfers would count them more than once. With marks their replacements are traces of ordered products in those modes.

**⟨1⟩3.** The following finite integral computes the twisted trace $Y_{u,v}$, the sum over $dw\equiv u\bmod d$ with insertion $e^{2\pi i vP/d}$ at the seam.

If the changes of winding or momentum of the letters do not sum to zero as real numbers, set the trace to zero. Otherwise use a torus of $n$ by $N\sum_i t_i$ squares. Use the specified time seam, keeping its side of any adjacent split edge. The periods at the base cut are
$$
 2\pi(j+u/d),\quad 2\pi(k+v/d),\qquad j,k\in\mathbb Z.
$$
Split an edge on a marked row into an incoming and outgoing copy. Impose the additive jump $G(x_j)$ from (8) and the phase of (8) on the outgoing copy. For adjoints impose the jump $-G(x_j)$ and use the conjugate phase on the **incoming** copy, with its own winding. Indeed $W_n^*=\tau_{n,G}^{-1} M_{n,f}^{-1}$ multiplies before the shift. Keep the order if several jumps meet. Use the resulting spatial winding in each subsequent band. Extend samples outside the cut using these periods. Integrate the lifted variables modulo one common integral period and sum over the two integers.

> **⟨2⟩1.** The integral has the stated twists.
>
> **Proof.** Nonzero total changes give zero diagonal entries by (8). Otherwise each shift moves the winding by exactly its monodromy. Unfold the period sums between consecutive rows, retaining one fundamental strip. In the trace, $e^{2\pi i vP/d}$ evaluates the last configuration at the initial configuration plus $2\pi v/d$, giving the second period. Multiplication and translation give exactly the split-edge rule. A cut immediately before or after a mark uses that side of its split edge.
>
> **⟨2⟩2.** The integral is absolutely convergent.
>
> **Proof.** Drop the phases. At fixed finite size the homogeneous sum of costs on the variables including the two periods is positive definite modulo the common constant. Indeed at zero cost every face has four equal edges and the homogeneous jump across every split is zero. Connectedness forces a common lift and zero periods. The affine shifts only translate or add a linear term to this finite Gaussian. Integrate the common variable over one period and sum the two Gaussian integer tails.
>
> **⟨2⟩QED.** Use the Hilbert–Schmidt trace pairing by splitting one positive step in two. Its square root has a continuous positive Gaussian kernel in the lifted variables. In PR148.2 step 4 keep the same ground widths, take square roots of the top factors and replace the successive ratios $r$ by $\sqrt r$ (solve $(1-z')/(1+z')=\sqrt r$ and adjust the coefficient so that the width is unchanged). Halve the Gaussian time for the constant mode and the winding. Convolution restores the continuous kernels everywhere, since it restores their operators and both kernels are continuous. Pair the two Hilbert–Schmidt factors across the split, integrate the split variables back out and apply ⟨2⟩2. Absolute convergence with that split follows by taking absolute values before the positive convolution.

**⟨1⟩4.** Under $(x,t)\mapsto(-t,x)$ in grid units one has $Y_{u,v}=Y^{\mathrm{turn}}_{-v,u}$.

**Proof.** Rotate the actual split edges and the two copies with their order, jumps and phases from step 3. The old row coordinate now increases along the new time direction. The new base spatial period is the negative of the old temporal one. The new base temporal period is the old spatial one, with the same subsequent offsets by the monodromies, now across columns. These rules define the turned integral, including for a source crossing a chosen cut. Relabel the two period integers and the integration variables. Square symmetry, the common lift quotient and the count of faces preserve the integral. The bulk subtraction depends only on the area. For nonclosing sources use zero on both sides.

**⟨1⟩QED.** Now $Y_{u,v}=\sum_b e^{2\pi ivb/d}Z_{u,b}$. Fourier invert this identity and use step 4, with the same Fourier prescription for the turned labels, to obtain (10). The coefficient is the normalised double crossing of the two indicated labels, as also computed from their half-braidings in [PR148.6](conformal.md). Steps 1–2 prove the return statement. Neither a projected generator nor a product of separately compressed source letters occurs.
