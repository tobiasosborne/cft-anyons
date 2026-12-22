# Can a positive row select a massless transfer in every flux?

*PR150.1–3 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Marked return](return.md)*

**Question.** Can a single short stencil on finite sites supply the seeds, including their common vacuum scalar and all nonabelian seams? We calculate the energies from the row. The arguments here and in [PR150.4–6](return.md) do not require a comparison to any other dynamics.

## 1. The input and one row

**Categorical input.** Take $\mathcal C=\operatorname{Rep}G$ for a finite nonabelian group, in this presentation or with a unitary tensor equivalence to it. In particular use the ordinary representation tensor product, including all its multiplicities and changes of coupling basis. Write $\rho$ for the left regular action on $V=\mathbb C[G]$, $d=|G|$, $F=V\oplus\bar V$, $D=2d$, $R=\rho\oplus\bar\rho$. The double flavour is used for control of gauge phases. Put
$$
 Y=\Lambda(\mathbb C^2\otimes F),\qquad \Lambda W=\bigoplus_{j=0}^{\dim W}\bigwedge^j W .
$$
The two components in $\mathbb C^2$ are the two legs of a shear. The unit and every simple are summands of $Y$, by the empty state and one regular summand. There are repeated labels.

**Conventions.** A centre object is a unitary $G$-equivariant $G$-graded space. The braiding on homogeneous vectors is $u_h\otimes v_k\mapsto h v_k\otimes u_h$. Simples are a conjugacy class with a unitary simple $\pi$ of $C_g=C_G(g)$ at one representative $g$, with twist $\pi(g)$. See [W66 §1](../../flux-exchange.md) and [F23.1 steps 1–2](../../faithful-spins.md). Use [A1 §2](../../annulus-lattice.md) with the positive shift moving the last cell to the front.

Use the sum of punctures with their ordinary vector-space multiplicities. At $n$ cells it can be represented as one copy of $Y^{\otimes n}$ per $g\in G$, with grade $g$ and group action conjugating $g$ and acting on the sites. For a simple source take $\operatorname{Hom}_{C_g}(\pi,Y^{\otimes n})$ on its representative fibre. Keep both parities $(-1)^a$, $a=0,1$, of total exterior degree. Use the ordered wedge identification
$$
 Y^{\otimes n}=\Lambda(\mathbb C^n\otimes\mathbb C^2\otimes F).
$$
For each seam $(a,g)$ write $T=(-1)^a\rho(g)$, $\widehat T=T\oplus\bar T$. Let $u$ on position and flavour send cell $j$ to $j+1$, applying $-\widehat T$ at the wrap. Position indices start at zero. Write $\Gamma$ for exterior powers including degree zero.

**Supplied choices.** Use four cells per reference length unit and four elementary rows per time unit. More generally the same arguments use $n=4NL$ cells at refinement $N$ of an $L$-unit ring, and $4Nt$ rows at integer time $t$. Choose one $\lambda\in[0,1]$ for all sizes and labels. Form on the one-particle space
$$
 B=1-u,\qquad A=B(1+\lambda B^*B),\qquad
 M=\begin{pmatrix}1&A\\0&1\end{pmatrix},\qquad
 T_n^{\rm raw}=\Gamma(MM^*).                                            \tag{1}
$$
In each seam restrict to parity $a$. The conditions of using a difference, a shear and a common coefficient in both directions of the product are choices of the search. In particular the difference has a protected zero. No claim concerns arbitrary positive rows. The bulk scalar is fixed in (4) below.

**Inputs PR150.1.** The above finite data and choices.

**Output PR150.1.** Equation (1) is one positive definite row on all the actual punctures, assembled from bounded-range invariant factors with the categorical wrap. Its transfer is reflection positive in the time direction, also for reflected words of bounded insertions. The row need not be entrywise nonnegative.

**⟨1⟩1.** The fibre description and wrap give precisely the source multiplicities, parity and shift of (1).

> **⟨2⟩1.** A map from a simple graded representation to the tensor word, intertwining $G$, is determined by its map from the fibre at $g$, intertwining $C_g$.
>
> **Proof.** Transport that component by coset representatives. Independence of the representatives is exactly $C_g$-equivariance. The trace norm squared of the map in the categorical Hilbert product is the Hilbert–Schmidt norm squared on the fibre times the class size. Equivalently decompose the graded sum above by the ordinary isotypic decomposition on each orbit, as in F23.1 step 1.
>
> **⟨2⟩2.** On parity $a$ the ordinary spin shift applying $g$ at the wrap equals $\Gamma(u)$, with the legs carried unchanged.
>
> **Proof.** The half-braiding gives that spin shift by F23.1 step 2, using its bend on the dual of $Y$. Moving $p$ exterior entries from the last cell to the front past the other $m-p$ entries costs $(-1)^{p(m-p)}=(-1)^{p(a+1)}$ for $m\equiv a\bmod 2$. The extra sign on $u$ cancels it. Its full turn on the simple is $\pi(g)$.
>
> **⟨2⟩QED.** The two parities exhaust the physical space once on each fibre. The choice of $\widehat T$ is correlated with the parity throughout.

**⟨1⟩2.** The shear is the same product of local factors in every seam.

**Proof.** Expand $A$ in the powers $u^j$, $-1\le j\le2$. Each matrix unit in position going from the lower to the upper leg, with the prescribed coefficient and identity on flavour in a lifted chart, has zero product with every other such unit. Adding the units to the identity therefore gives a product for $M$. Exterior powers preserve products and adjoints. Each factor is even, $G$-invariant and supported on its at most three consecutive cells, since it is an exterior map there with the identity elsewhere. At a wrap translate by the shift of step 1. Equivalently periodise the hopping with $u$. This also works for $n=4$. Thus all factors have the categorical cut convention and preserve parity.

**⟨1⟩3.** The transfer is positive definite, and reversed half-words with adjoints give positive matrices.

**Proof.** $\Gamma(M)$ is invertible. Multiply it by its adjoint and use step 2. A reflected matrix before closing any seam has entries $X_i^*X_j$, with any positive middle interval split by its square root. This is a Gram matrix also for words changing the puncture. A positive scalar per row leaves this property intact.

**⟨1⟩QED.** Use steps 1–3. Reflection positivity here means operator positivity and the stated time reflections. A scalar change of reading of unmarked rectangles will be proved separately.

## 2. Reading the row and its bulk term

**Inputs PR150.2.** PR150.1. Work first with both parities available inside each seam, and then impose the physical parity. For the first flavour copy use $\alpha\in(-1/2,1/2]$ on the eigenspaces of $T$ of eigenvalue $e^{2\pi i\alpha}$. In the conjugate copy use $-\alpha$ on the conjugate eigenspace. The sign of a representative at the endpoint of the interval matters below. Let
$$
 r\in\mathbb Z+\tfrac12,\quad |r|<n/2,\quad k=2\pi(r+\alpha)/n,\qquad
 x=|1-e^{ik}|,\quad f=x(1+\lambda x^2),\quad
 \gamma_\lambda(k)=2\operatorname{arsinh}(f/2).
$$
Use the representative for the actual copy in the formula for $k$. Use $\varepsilon=\pm1$ for the two eigenlines at each momentum. A reference wedge occupies $\varepsilon r<0$. A flip creates a particle at an empty line or removes one at an occupied line. Let $N_{\varepsilon,r,\alpha}$ count flips, including the dimension of each eigenspace as independent slots. In sums over $\alpha$ without a flip count, count both copies with multiplicity.

**Output PR150.2.** Relative to the reference wedge in that seam the row ratios are
$$
 \exp(-E_{n,T}/n),\qquad
 E_{n,T}=\sum_{\varepsilon,r,\alpha} n\gamma_\lambda(k)\,N_{\varepsilon,r,\alpha}.
                                                                         \tag{2}
$$
The common subtraction and the limiting constants are
$$
 \begin{aligned}
 F_\lambda&=\int_0^1\gamma_\lambda(2\pi y)\,dy,\qquad
 C=\pi D/6,\qquad \Delta_T=2\pi\sum_\alpha\alpha^2,\\
 E_T&=\Delta_T+2\pi\sum_{\varepsilon,r,\alpha}|r+\alpha|\,N_{\varepsilon,r,\alpha}
 \qquad (r\in\mathbb Z+\tfrac12).
 \end{aligned}                                                          \tag{3}
$$
Use
$$
 T_n^\circ=e^{-nD F_\lambda} T_n^{\rm raw}.                              \tag{4}
$$
On every seam use the flip Fock space, with the finite box embedded by leaving other slots vacant. Restrict its parity to $a$ for the physical space. Write $E$ for the sum by blocks of $E_T$. The physical transfers $(T_n^\circ)^{m_n}$ at $m_n/n\to b>0$ converge in trace norm to $e^{-b(E-C)}$, uniformly in $\lambda$. At $b=0$ they converge strongly. Here and below extend by zero off the embedded physical spaces. On removing the common unit top there is a uniform simple joint vacuum gap at all large $n$, with every simple at bounded energy. The same holds in the limit. The logarithm of the joint ground-subtracted heat trace is at most $K/\beta$ for $0<\beta\le1$, with $K$ independent of $n,\lambda$. The estimates hold with or without the fixed multiplicities.

**⟨1⟩1.** On momentum $k$ the one-particle eigenvalues are $e^{\pm\gamma_\lambda(k)}$. The following orthonormal eigenvectors, tensored with a flavour eigenvector, give the occupation rule above.

Set $z=(1-e^{ik})/x$ for $x>0$, $\theta=\frac12\arctan(f/2)$ and
$$
 U_\lambda(k)=
 \begin{pmatrix}\cos\theta&z\sin\theta\\-\bar z\sin\theta&\cos\theta\end{pmatrix},
 \qquad w_\varepsilon(k)=2^{-1/2}\binom{1}{-i\varepsilon e^{-ik/2}} .
                                                                         \tag{5}
$$
Use $U_\lambda(0)=1$. Take the spatial wave $n^{-1/2}e^{-ikj}$ with leg vector $U_\lambda(k)w_\varepsilon(k)$.

> **⟨2⟩1.** These are the required waves of $u$ and the eigenvectors of (1).
>
> **Proof.** $e^{ikn}=-e^{2\pi i\alpha}$ gives the wrap. In the two legs $MM^*$ has diagonal $(1+f^2,1)$, off-diagonal $fz$ in the upper slot and determinant one. Its trace is $2+f^2$. The matrix $H=\left(\begin{smallmatrix}0&z\\\bar z&0\end{smallmatrix}\right)$ has eigenvalue $-\varepsilon\operatorname{sgn}(k)$ on $w_\varepsilon(k)$ for $0<|k|\le\pi$. Direct multiplication gives $U_\lambda H U_\lambda^*=H\cos(2\theta)+\operatorname{diag}(1,-1)\sin(2\theta)$, the direction of the traceless part of $MM^*$. At zero both eigenvalues are one.
>
> **⟨2⟩2.** Occupying $\varepsilon r<0$ fills exactly the larger eigenvalue when it is strict and one line at a tie.
>
> **Proof.** $r+\alpha$ has the sign of $r$ or vanishes. Conjugation of the spatial wave pairs $(\varepsilon,r,\alpha)$ with $(-\varepsilon,-r,-\alpha)$ in the second copy. It preserves the occupation rule, including at a tie. The reference wedge has $nD$ particles in all, hence even parity.
>
> **⟨2⟩QED.** The exterior powers multiply occupied eigenvalues. Removing or adding one relative to this wedge multiplies by $e^{-\gamma_\lambda(k)}$, proving (2).

**⟨1⟩2.** For the reference wedge, $n$ times the logarithm of its (4) eigenvalue equals $C-\Delta_T+O(n^{-1})$ uniformly in $\lambda$ and the seams.

> **⟨2⟩1.** For $l(y)=\gamma_\lambda(2\pi y)$ on $[0,1]$ and $0\le\delta\le1$,
> $$
> n\left(\sum_{j=0}^{n-1}l((j+\delta)/n)-n\int_0^1 l\right)
> =\tfrac12(\delta^2-\delta+1/6)(l'(1)-l'(0))+O(n^{-1}).
> $$
>
> **Proof.** On the closed interval $x=2\sin(\pi y)$, so three derivatives are uniformly bounded, with one-sided values at the ends. For $h=1/n$ expand the sample minus the cell mean about $jh$. It is $h(\delta-1/2)l'(jh)+h^2(\delta^2/2-1/6)l''(jh)+O(h^3)$. Telescoping the cell increments of $l$ and using $l(1)=l(0)$ gives $h\sum l'=-h^2\sum l''/2+O(h^2)$ at the same left endpoints. Also $h\sum l''=l'(1)-l'(0)+O(h)$. Substitute.
>
> **⟨2⟩2.** The formula gives $\pi/6-2\pi\alpha^2$ to leading order per eigenline.
>
> **Proof.** Take $\delta=1/2+\alpha$ and use periodicity for the grid in ⟨1⟩1, also at $\delta=0,1$. The endpoint derivatives are $2\pi,-2\pi$.
>
> **⟨2⟩QED.** Sum ⟨2⟩2 with multiplicity. This uses exactly (4) on every seam.

**⟨1⟩3.** With constants independent of $\lambda,n$ one has
$$
 c|r+\alpha|\le n\gamma_\lambda(k)\le c'|r+\alpha|,
 \qquad n\gamma_\lambda(k)\longrightarrow 2\pi|r+\alpha|
$$
uniformly at each fixed label.

**Proof.** Bound $2|\sin(k/2)|$ between $2|k|/\pi$ and $|k|$. On $[0,2]\times[0,1]$ the quotient $\gamma_\lambda/x$ extends positively and continuously with value one at zero. This also proves the stated limit.

**⟨1⟩4.** There is only one joint ground in the limit and at all sufficiently large finite sizes. With the common subtraction the gap is bounded below and every simple has a bounded upper energy witness.

> **⟨2⟩1.** Only $(a,g)=(0,1)$ has $\Delta_T=0$.
>
> **Proof.** The regular matrices are faithful and contain no $-1$. The minimum positive $\Delta_T$ therefore exists and is strictly positive by finiteness. Inside the identity seam there are no zero modes and the reference wedge is invariant under $G$, since each determinant is paired with its conjugate. Steps 2–3 give the joint gap, also at large $n$ after subtracting the finite identity top.
>
> **⟨2⟩2.** Every centraliser simple occurs at bounded energy.
>
> **Proof.** In the even seam at $g$, excite two distinct positive half-integer indices on the $\varepsilon=+$ branch of the first copy. At either index the flavour space, summed over its $\alpha$'s, transforms as $V|_{C_g}$ because centralising elements preserve the eigenspaces. Use the invariant line in one and the regular restriction in the other. The reference is invariant by the same determinant cancellation. Thus all simples occur, since the restriction contains the regular action of $C_g$. These finite indices fit for all large sizes and have bounded cost by steps 2–3.
>
> **⟨2⟩QED.** Apply PR150.1 step 1 to both assertions. A seam can have zero-cost flips over its own reference, but this cannot give another joint ground.

**⟨1⟩5.** The heat and convergence assertions hold.

> **⟨2⟩1.** The diagonal weights at aspect $\beta>0$ have a summable common majorant on the countable set of finite flip patterns.
>
> **Proof.** Use the bounded offset from step 2 and the lower bound of step 3. Dropping the parity constraint costs at most the unrestricted product. Its logarithm, apart from the finite seam sum and offset, is bounded by
> $$
> \sum_{\varepsilon,r,\alpha} e^{-\beta c |r+\alpha|}
> \le K_1(1+\beta^{-1})
> $$
> by two geometric series per eigenline, with the finitely many possible zero modes included. This proves the claimed growth including the common top removal.
>
> **⟨2⟩2.** At positive limiting aspect the convergence is in trace norm. At zero it is strong.
>
> **Proof.** Each finite pattern eventually fits, with uniform convergence of the diagonal coefficient by steps 2–3. At positive aspect use ⟨2⟩1 with $b/2$ on the flip cost and a uniformly bounded scalar for the offset. At zero use bounded operator norms and density of finite pattern vectors. The same diagonal argument gives strong convergence for the real-time unitaries of the extracted ground-subtracted energies, locally uniformly in time.
>
> **⟨2⟩QED.** Restrict to physical parity in each seam and then to any centraliser multiplicity, since the flip identifications respect the centraliser action by step 4.

**⟨1⟩QED.** Steps 1–5 prove the claims. In particular the offset and linear frequency are outputs of the local stencil and the subtraction.

## 3. An unmarked quarter turn

**Inputs PR150.3.** Use PR150.1–2. Let $n,m$ be positive multiples of four and $g,h$ commuting elements of $G$. Set
$$
 Q_{g,h}(n,m)=\sum_{a=0}^1
 \operatorname{Tr}_{a,g}\big[\Gamma(R(h))(T_n^\circ)^m\big],
 \qquad
 Z_{g,\pi}(n,m)=\frac{1}{|C_g|}\sum_{h\in C_g}\overline{\chi_\pi(h)}Q_{g,h}(n,m),
                                                                         \tag{6}
$$
using physical parity $a$ in the first trace. The group matrix acts on every cell and leg. $Z$ is the trace on the indicated multiplicity space.

**Output PR150.3.** At $\lambda=0$,
$$
 Q_{g,h}(n,m)=Q_{h^{-1},g}(m,n).
                                                                         \tag{7}
$$
This gives the scalar turn of labelled traces by substituting $\sum_\sigma\chi_\sigma(g) Z_{h^{-1},\sigma}(m,n)$ for $Q_{g,h}$ in (6), with $\sigma$ over the simples of $C_h$. Its unit column is $|[g]|\dim\pi/|G|$. The same turn holds at every limiting aspect $b>0$ for the traces of $e^{-b(E-C)}$ from **all** shapes. No marked or operator turn is claimed here.

**⟨1⟩1.** Projecting the parity in (6) gives half the sum over $a,b'\in\{0,1\}$ with sign $(-1)^{ab'}$ of the unrestricted traces for spatial seam $-\widehat T$ and insertion $\Gamma((-1)^{b'}R(h))$.

**Proof.** The projection onto parity $a$ is $(1+(-1)^a\Gamma(-1))/2$ and commutes with the transfer. Character orthogonality in the $C_g$ decomposition gives the second part of (6) and its inverse as used in the statement.

**⟨1⟩2.** For a joint eigenline of $\widehat T$ and $(-1)^{b'}R(h)$ with eigenvalues $\tau,\nu$, the unrestricted raw trace contributes
$$
 \nu^n\prod_{e^{ink}=-\tau,\ e^{iml}=-\nu}
          (4-2\cos k-2\cos l)
$$
at $\lambda=0$, with angles taken modulo $2\pi$.

**Proof.** The product over the two leg eigenlines at each $k$ is $(1+\nu e^{m\gamma})(1+\nu e^{-m\gamma})$. Dividing by $\nu$ gives $2\cosh(m\gamma)+\nu+\nu^{-1}$. This equals $\prod_{e^{iml}=-\nu}(2\cosh\gamma-2\cos l)$ by factoring each term as $e^{-\gamma}(e^\gamma-e^{il})(e^\gamma-e^{-il})$ and using the monic root polynomials. By (1), $2\cosh\gamma=4-2\cos k$ for this shape. The computation allows a vanishing factor.

**⟨1⟩3.** The full product gives (7).

**Proof.** The $\nu^n$ factors cancel by the conjugate copy. Exchange the two grids, reversing the sign of the old temporal angles, and interchange $a,b'$. The signs in step 1 and the area scalar from (4) are unchanged. This gives the two commuting group elements on the right of (7).

**⟨1⟩QED.** Apply steps 1–3. For the unit on the turned side only $h=1$ contributes, with coefficient $\dim\pi/|C_g|$. Send both lengths to infinity with $m/n\to b$ by PR150.2. All shapes have the same limits with their own prescribed scalar (4).
