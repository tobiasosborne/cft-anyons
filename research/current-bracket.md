# Can we take the energy and current bracket before proving propagation?

*18 December 2026. R42, after an argument of the GPT-6.3 Astra prover, developed by the GPT-6.3 Astra coordinator. [Review record](reviews/current-bracket.md).*

**Question.** The current estimate in [R32](cup-mode-bound.md) loses half a power of energy. Can we pair it with the gain on the energy density and still use locality?

**Idea.** The pairing has exactly the right two weights. To move a separated bounded measurement through it, smooth the measurement in a short time interval. The heat estimate controls the growth in input energy, so one can truncate these smoothed vectors and then remove the smoothing.

## 1. Weighted domains

**Inputs.** Take [R33 §1](cup-wave.md) with the uniform cups, buffered crossing input, $\mathcal D>1$, and the ordered joint extraction there, **without** its vacuum tests. In this study work just on the neutral vacuum component $G_1=PH_1$ of [A66.3](arc-cyclicity.md). Write $H=\lambda D_1$ there for fixed $\lambda>0$, $\Omega$ for the ground and $\mathcal V$ for the finite energy span. Denote the local algebras there by $M_P(I)$. Use $H_N,E_{m,N},P_{m,N}$ of R33 and the mode limits $E_m,P_m$ in matrix entries on $\mathcal V$. Use the Hilbert scale $\mathcal H_t$ with norm $\|(1+H)^t\xi\|$, completed from $\mathcal V$, and its duality with $\mathcal H_{-t}$, antilinear in the first variable. Write $e_m(x)=e^{2\pi i mx}$ in turns, $E(f)=\sum_m\widehat f_m E_m$ for smooth $f$, and likewise for $P(f)$. The unsubscripted $P$ denotes the vacuum projection only when used without a smearing argument.

**Output R42.1.** For $\xi$ in the band $H\le K$,
$$
 \frac{\|E_m\xi\|_{1/2}}{(1+|m|)^2}
       +\frac{\|P_m\xi\|_{-1/2}}{1+|m|}
                 \le C e^{C\sqrt{1+K}}\|\xi\| .                        \tag{1}
$$
The forms have adjoints given by the opposite indices. On $\mathcal V$,
$$
 [H,E_m]=mP_m,\qquad [H,P_0]=0,\qquad
                   [E_m,E_n]=(n-m)P_{m+n},                            \tag{2}
$$
where a product of two energies pairs the full Hilbert space outputs.

**⟨1⟩1.** Repeat R32.1 with $T=\beta N$, $0<\beta\le1$. Its estimates (1) hold with constant $C e^{C/\beta}$ independent of $N,m$.

**Proof.** The spectral formulas in R32.1 step 1 use this $T$ in the weights and frequencies. The local polynomial bound of step 2 and the reflection arguments of steps 3–4 use only positive $T$, with the mesh limit first at fixed $N,T$. The shared-edge correction is uniformly bounded. In step 5 the variance term is now $\beta\operatorname{Var}(D)/N^2$, bounded by $Ce^{C/\beta}/N^2$ using [A48.2 (2)](charged-heat.md) at $\beta/2$ and the unit ground. The total current is still conserved. In the last step $\nu_1^2/u$ at $p=2\pi/N$ costs at most $C/\beta^2$. Absorb these powers into the exponential.

**⟨1⟩2.** On finite bands of unscaled energy $D\le K'$ the constants in R32.2 (3) can be taken to be $C e^{C\sqrt{1+K'}}$.

**Proof.** Choose $\beta=(1+K')^{-1/2}$. The Gibbs weight of each input eigenvector is at least $c e^{-C/\beta-\beta K'}$ by A48.2. In R32.2 step 1 use $(1-e^{-\beta y})/y\ge c\beta/(1+|y|)$ at all real $y$ with the continuous value at zero. For $|y|\ge1$ use $(1-e^{-\beta y})y\ge c\beta |y|$. The rank is at most $Ce^{C/\beta+\beta K'}$ by the same trace bound. Step 1 here and R32.2 step 2 then give the claimed growth, since any fixed powers of $1+K'$ and $\beta^{-1}$ are absorbed. For the zero current use R32.2 step 3, which only squares the mode bound and multiplies by a constant. The alias and zero energy estimates in its QED are polynomial.

**⟨1⟩3.** All limiting entries exist with (1), and (2) holds.

**Proof.** The energy outputs converge in full norm by R32.2. They preserve the vacuum component by R33.1 step 2, which uses no wave test. For $m\ne0$ take entries using the finite continuity coefficient in R33.1 step 5, which tends to $m$. For $m=0$ compress the conserved current limit of R32.2. This gives the first two relations. Pair the energy outputs and use the exact finite bracket R32.2 (4) as in R33.1 QED for the third. Finite adjoints give the stated form adjoints. To pass step 2 to (1), use the ordered comparisons with $K'=(K+1)/\lambda$ for large sizes. Restrict first to any finite output list, then increase that list. Scaling the weights changes only fixed constants.

**⟨1⟩QED.** Step 3 gives both conclusions, including weak current outputs by duality.

## 2. Equal-time locality

**Inputs.** Keep §1. Define $\mathcal S$ to consist of vectors with
$\|1_{[j,j+1)}(H)\xi\|\le C_\xi e^{-c_\xi j^{3/4}}$ for integers $j\ge0$, with positive constants depending on the vector. Use (1) to extend all smoothed spatial outputs to $\mathcal S$ by band summation. Define the form
$$
 B(f,g)(\eta,\xi)=
  \langle P(\bar f)\eta,E(g)\xi\rangle
                 -\langle E(\bar g)\eta,P(f)\xi\rangle                 \tag{3}
$$
on $\mathcal S$ using the two dualities. Write $b_l(m)=B(e_m,e_{l-m})$.

**Output R42.2.** On $\mathcal V$, $b_l(m)$ is a polynomial in $m$ of degree at most three for each total index $l$, and
$$
       m b_l(m)-(l-m)b_l(l-m)=(l-2m)[H,P_l].                           \tag{4}
$$
These are form identities. Moreover, suppose a finite linear combination of (3) on $\mathcal V$ is bounded in the original Hilbert norm, with all tests supported compactly inside the same proper arc $I$. Its bounded extension commutes with $M_P(J)$ whenever $J$ is separated from $I$.

**⟨1⟩1.** If the supports of $f,g$ are separated then (3) vanishes on $\mathcal V$.

> **⟨2⟩1.** First replace $P(f)$ by $P_k(f)$, its time average with a real smooth probability density $k$ compactly supported sufficiently near zero. The averaged identity holds.
>
> **Proof.** Use R33.2 step 2 substep 1. At each finite input energy $a$ the averaging multiplier $\int k(t)e^{it(b-a)}\,dt$ on output energy $b$ gains the missing half power, so the finite averages have bounded outputs with weak limits. No propagation law is needed. The energies converge strongly by R32.2 and rapid spatial Fourier decay. Thus the finite commutator paired between compared inputs converges to (3) with the average. That finite commutator tends to zero by [L83.2 step 2 and QED](local-time-limit.md), since the gaps are fixed, both finite smearings cost only $O(N^2)$ in norm and the collar error is exponentially small. One may partition into short supports first.
>
> **⟨2⟩QED.** Shrink the averaging support after passage to the limit. On each finite input the averages converge in $\mathcal H_{-1/2}$ by strong time continuity there and (1). Use the other output in $\mathcal H_{1/2}$.

**⟨1⟩2.** The polynomial assertion holds.

**Proof.** On two fixed finite inputs (1) gives a distribution of two spatial variables with coefficients bounded by $C(1+|m|)(1+|n|)^2$. Step 1 puts its support on the diagonal. Indeed each test supported off the diagonal can be partitioned into separated rectangles and expanded there by smooth Fourier approximation with cutoffs equal to one on the pieces. Test against a function of $x-y$ times $e_l(y)$. The resulting distribution in the difference variable is supported at zero with coefficients $b_l(m)$ bounded by $C_l(1+|m|)^3$. Use the finite-jet argument of [R39.1 QED](three-harmonics.md). Interpolation on four indices gives common form coefficients.

**⟨1⟩3.** Equation (4) holds.

**Proof.** Compute $[H,[E_m,E_{l-m}]]$ in entries on $\mathcal V$. In the two pairings differentiate the simultaneous time translates of both energy factors at zero. Differentiation of each intermediate spectral exponential is justified by Cauchy–Schwarz with one half power on each output in (1). The terms differentiating the inputs use just their finite energies. This gives $[[H,E_m],E_{l-m}]+[E_m,[H,E_{l-m}]]$ with (3). Use (2) on this expression and on the original commutator.

**⟨1⟩4.** For $Y\in M_P(J)$ there are uniformly bounded $Y_a$ tending strongly with adjoints to $Y$ as $a\downarrow0$, still localised away from $I$, with $Y_a\mathcal V,Y_a^*\mathcal V\subset\mathcal S$.

> **⟨2⟩1.** There is a smooth probability density supported in $[-a,a]$ with Fourier transform bounded by $C_a e^{-c_a |u|^{3/4}}$.
>
> **Proof.** Sum independent centred uniforms of widths $b n^{-4/3}$, $n\ge1$, with $b>0$ chosen so the widths sum to $2a$. The absolutely convergent sum has Fourier transform the product of the sinc factors at $bu/(2n^{4/3})$. At least $\lfloor(b|u|/4)^{3/4}\rfloor$ of the factors have modulus at most $1/2$. Fourier inversion gives a smooth density since every polynomial times the transform is integrable.
>
> **⟨2⟩QED.** Average $e^{itH}Ye^{-itH}$ with this density. Use L83.3 (6) within the clearance, strong continuity and the uniform norm bound. On a single input energy the multiplier estimate of ⟨2⟩1 gives the defining band decay for the output and likewise for the adjoint. Sum over the input list.

**⟨1⟩5.** For $f,g$ as in the bounded-extension assertion and $\eta,\xi\in\mathcal V$,
$$
                B(f,g)(Y_a^*\eta,\xi)=B(f,g)(\eta,Y_a\xi) .             \tag{5}
$$

> **⟨2⟩1.** On finite inputs $E(g)Y_a\xi=Y_a E(g)\xi$. The same holds for $P_k(f)$ at sufficiently small averaging width and with $Y_a^*$ in place of $Y_a$.
>
> **Proof.** For real smearings use [R29.1 (2)](vacuum-transport.md) for the energies and R33.2 step 2 substeps 1–2 for the averaged current, then use complex linearity. Both weak identities use finite input bounds only. One may apply them on the joint component by extending the complementary test by zero off the unit copy, since neutral operations are block diagonal. In the identity against a finite vector, transfer the adjoint field to the side containing $Y_a\xi$ by truncating this vector in energy. Indeed step 4 and (1) give convergence of the truncations in the output norm for $E(g)$. For $P_k(f)$ the Hilbert output bound on the $j$-th band gains at most a polynomial in $j+1$ beyond (1), by the rapidly decreasing averaging multiplier at each input eigenvalue, with at most $C e^{C\sqrt{1+j}}$ input eigenvectors by A48.2. This too gives summability. Thus the weak identity identifies the full Hilbert outputs by density.
>
> **⟨2⟩QED.** In (3) with the averaged current move the bounded measurement through both pairings using ⟨2⟩1 also for the adjoint fields. Shrink the width in $\mathcal H_{-1/2}$ as in step 1. This convergence holds on $\mathcal S$ as well because (1) bounds the sum of the band tails uniformly over the averaging widths, by integrating the translated inputs with a probability density.

**⟨1⟩QED.** For the bounded combination, spectral truncations converge both in its Hilbert pairing and in each pairing of (3) on the vectors of step 4. Thus (5) gives commutation with $Y_a$. Let $a\downarrow0$ and use boundedness. Steps 2–3 give the other assertions.

**Scope.** The pointwise current need only take values in the negative half of the energy scale. Products in (3) are pairings. No conservation equation for the nonzero current modes beyond (2) has been assumed.
