# Can two strip gaps select an interaction that keeps every puncture?

*18 December 2026. A48, by GPT-6.3 Astra. [Review record](reviews/charged-heat.md).*

**Question.** Can we adapt [A41](two-strip-gaps.md) without a fibre functor, using neither a continuum Hamiltonian nor a list of desired energies? In particular, can we keep charges which never occur on the identity seam?

**Answer under the inputs below.** Use a resolution of the site into a strand and its conjugate. On the admitted class the two ends of the experiment are different. Two strip gaps select the energy. On a torus, circuits winding in time give the relative heat weights of the charges and circuits winding in space isolate the vacuum. This yields a faithful action of the whole tube algebra on finite-energy states, conditional on the crossing input. Creating a charge with a local operation remains open.

## 1. Selecting the energy

**Inputs.** Take [G5 §§1–3](alternating.md), with simple $u:A\to B$, $d=d_u>1$, $Y=u\bar u$, $Q=d^2$ and $\mathcal C=\langle Y\rangle$. The target labels are the simples of $Z(\mathcal C)$. To start with a modular category supply also a braided equivalence to this centre. The choice of resolution is input. We require no integrality of $Q$.

Take the period-two, fixed finite-range, self-adjoint interactions of [A24 §2](turned-strip.md). Impose its two cut inequalities (C) and collect the bulk terms there, discarding scalars and telescoping ends. For both orientations use these same collected bonds without extra boundary terms. Test one of the following finite-dimensional geometries.

- Both $\mathrm{End}(u\bar u)$ and $\mathrm{End}(\bar u u)$ have dimension two. Require the two collected bonds to be nonscalar.
- $1<d<2$. Require the two nonscalar collected bonds to satisfy the two-direction heat condition [A27 §1 (1)](turned-heat.md), allowing scalar shifts and different widths.

Pin a walk of length $2N$ to the same fixed vertex at both ends, once for each starting colour of the connected graph of G5. Write $\Delta_N^+,\Delta_N^-$ for the two unscaled gaps. Use the infinite-volume connectivity hypotheses in [A42 §2](path-gap.md) and, when $1<d\le2$, the buffered crossing input [A44 §1 (R)](critical-rectangles.md). Sizes in the strip tests can be restricted to even $N$.

**Output A48.1.** Both $\liminf_N\Delta_N^+$ and $\liminf_N\Delta_N^-$ vanish exactly when $1<d\le2$ and the collected energy, up to scalar and a common positive time unit, is
$$
                  H_N=-\sum_{j=1}^{2N} U_j.                              \tag{1}
$$
This formula is for the ring, deleting the closing bond on a strip. Both strip gaps are then between $c/N$ and $C/N$ for large $N$ and some $0<c<C$. With either geometry the accepted rule is read off from the finite input. The gap tests explain its selection.

**⟨1⟩1.** The collected energy is a negative cup sum with two strictly positive strengths $\alpha,\beta$.

**Proof.** By A24.2 the range is at most two fine strands and the single-strand interactions are scalars by simplicity. In the first geometry A24.2 gives the signs and the nonscalar tests exclude zero. In the second, A27.3 gives exactly the two negative cup bonds since $1<d<2$. All reductions are identities of local word morphisms. They give the same collected density on every puncture by [A2 §2 items 1–2](annulus-lattice.md).

**⟨1⟩2.** If $\alpha\ne\beta$, or if $\alpha=\beta$ and $d>2$, at least one of the two lower limits is positive.

**Proof.** In the unequal case start with the stronger bond. In the equal case either start works. A42.2 gives a size-independent gap on the full pinned path space in that orientation.

**⟨1⟩3.** Equal positive strengths pass the two local tests for the specified geometry and give both gap bounds when $1<d\le2$.

**Proof.** The centred negative cup passes (C) by the last calculation in A24.2. For the second geometry use the one-gap width rule in A27.3. Apply [A46.3](path-excitation.md) on the G5 graph from each chosen vertex, including the lower bound of [A45.1](path-heat.md). Multiplying by the common strength rescales the bounds.

**⟨1⟩QED.** Steps 1–3 prove the equivalence and the stated converse. For the spectral results below it suffices to start with (1), even when the selection hypotheses are absent.

## 2. Two temperatures on the torus

**Inputs.** Take [A47 §§1–3](torus-words.md) with $1<d\le2$, without the simplicity or two-bond assumptions of §1, and assume A44 (R). Write $L_z=\sum U_j$ on $K_{z,N}=\mathrm{Hom}(Fz,Y^N)$, with the seam translation of [A1–A2](annulus-lattice.md). Let $\Lambda_N$ be the maximum on all closed walks of the even base colour. Use this same reference on every puncture. Put
$$
 D_{z,N}=N(\Lambda_N-L_z),\quad Z_{z,N}(\tau)=\operatorname{Tr}\exp(-\tau D_{z,N}),
 \quad \mathcal D=\sum_{b\in\mathrm{Irr}\,\mathcal C}d_b^2 .
$$
For $T=N\tau$, use the blue periodic-time law of [A43 §2](heat-gluing.md), on the spatial circle, cut rate $1/d$, bridge rate $d$, component weight $Q$. Use its activity integral $Z_\circ$ with no Poisson scalar. Write $\mathbb E_\circ$ for expectation in this law, $p_\circ$ for the no-hit probability of A43 §1 and $B_N=e^{-T\Lambda_N}Z_\circ$.

**Output A48.2.** Uniformly in $z$ and $N\ge3$, with positive constants depending only on the categorical data and crossing input,
$$
\begin{aligned}
 Z_{z,N}(\tau)&\le C e^{C/\tau} &&(0<\tau\le1),\\
 |Z_{z,N}(\tau)-\mathbf1_{\{z=1\}}|&\le C e^{-c\tau} &&(\tau\ge1).
\end{aligned}                                                         \tag{2}
$$
For all sufficiently small **fixed** $\tau>0$,
$$
 \limsup_{N\to\infty}
 \left|{Z_{z,N}(\tau)\over Z_{1,N}(\tau)}-d_z\right|\le C e^{-c/\tau}.
                                                                         \tag{3}
$$
In particular for all sufficiently large $N$ every $z\ne1$ has
$c\le\min\operatorname{spec}D_{z,N}\le C$ after changing the constants. The unit sector has a simple zero and a positive uniform gap in these units.

**⟨1⟩1.** The unit maximum is $\Lambda_N$ and
$$
             Z_{z,N}(\tau)=B_N\,\mathbb E_\circ f_z,\qquad
             0<B_N\le p_\circ^{-1}.                                   \tag{4}
$$

**Proof.** [A45.2 step 1](path-heat.md) puts the closed-walk ground in the unit puncture. Expand $e^{TL_z}$ in ordered event times at fixed $N,T$. The trace of every list is the activity $d^{-n_o+n_e}Q^k$ times $f_z$ by A47.3. This gives (4) by absolute convergence, since the correction is uniformly bounded. A43.1 and A43.2 steps 1 and 3 bound $p_\circ Z_\circ$ by $e^{T\Lambda_N}$.

**⟨1⟩2.** Consider disjoint parallel bands in the torus. In each band ask for one simple blue circuit and one simple red circuit along the band, in two ordered disjoint subbands, in the same colour order in every band. If $b\ge1$ bands succeed then all nonzero ranks in A47.2 are one, with common slope along the bands, and there are at least $b$ such blue components.

**Proof.** A red circuit is disjoint from the blue graph. A blue cycle with independent homology would have nonzero intersection with it. Each successful blue circuit has nonzero homology. When $b\ge2$ cutting the torus along the selected red circuits separates the selected blue circuits into distinct annuli by their cyclic order. For $b=1$ the blue circuit alone supplies one component.

**⟨1⟩3.** For $\tau\ge1$ one has
$|\mathbb E_\circ f_z-\mathbf1_{\{z=1\}}|\le C e^{-c\tau}$.

**Proof.** Use $\lfloor\tau\rfloor$ time bands of height $N$. A44.2 step 5 gives the two horizontal circuits in ordered subbands with conditional probability at least $p>0$ given the exterior. For the constant $0<\gamma<1$ of A47.3, successive conditioning of the product of the band factors gives
$$
             \mathbb E_\circ\gamma^b\le(1-p(1-\gamma))^{\lfloor\tau\rfloor}.
$$
By step 2 and A47.3 the absolute error on each configuration is at most $C\gamma^b$, using the uniform bound when $b=0$.

**⟨1⟩4.** For sufficiently small fixed $\tau>0$ and all $N$ sufficiently large depending on $\tau$,
$|\mathbb E_\circ f_z-d_z/\mathcal D|\le C e^{-c/\tau}$.

> **⟨2⟩1.** A spatial band of width $\lceil T\rceil$ contains both ordered vertical circuits with conditional probability at least a fixed $p'>0$ for large $T$.
>
> **Proof.** Use two separated subbands of width $T/3$, rounded inwards. In either one put $h=\lfloor T/100\rfloor$ and divide the time circle into $\lfloor T/(7h)\rfloor$ equal intervals. For large $T$ their lengths lie in $[6h,8h]$. In a common strip of width $2h$ about a central lattice line require vertical crossings from $2h$ before each division time to $2h$ after the next. A crossing of a box extended to height $12h$ suffices. At each division time require a horizontal crossing of that width and height $4h$ centred at the division time, to connect the two adjacent crossings. All boxes with small fixed proportional buffers fit inside their subband in injective planar charts, including at the time seam. For red use the corresponding dual lines. A44.1 and (R) give a fixed positive lower bound for each colour's joint event by positive association in a bounded number of boxes. This comparison holds conditionally on the exterior of its subband. Condition successively on the two subbands, without multiplying unconditional probabilities of opposite colours. In the periodic cover the connected crossings join a point to its time translate, hence contain a simple winding circuit as in A44.2 step 1.
>
> **⟨2⟩2.** The number $b$ of successes among $\lfloor N/\lceil T\rceil\rfloor$ disjoint bands satisfies $\mathbb E_\circ\gamma^b\le C e^{-c/\tau}$.
>
> **Proof.** For $T\ge1$ the band count is at least $1/(2\tau)-1$. Apply successive conditional expectations as in step ⟨1⟩3, using ⟨2⟩1.
>
> **⟨2⟩QED.** Apply step ⟨1⟩2 and the vertical estimate of A47.3 on successes. Use its uniform bound when $b=0$. The error is bounded by $C\gamma^b$ in both cases. This uses crossings in both directions, without assuming that rotation preserves the microscopic law.

**⟨1⟩5.** Bounds (2)–(3) hold.

**Proof.** Combine (4), the boundedness in A47.3 and [A44.2 (1)](critical-rectangles.md) for small times. For large times use $p_\circ\ge p_0>0$ by A44.2 (2), and step 3 for $z\ne1$. The unit bound follows by restriction from A45.1 with the same simple ground. In step 4 the mean at $z=1$ is at least $1/(2\mathcal D)$ for small enough fixed $\tau$ and large $N$. Divide the two means in (4), cancelling the unknown $B_N$, to obtain (3).

**⟨1⟩6.** The lowest energy in every nonzero nonunit space is at least $c$. For all sufficiently large $N$ these spaces are nonzero and the lowest energies are bounded above.

**Proof.** In the second estimate of (2) send $\tau\to\infty$ at fixed $N$ and retain a single lowest eigenvalue. For the upper bound fix $\tau_*\in(0,1)$ small enough in (3) that for all large $N$,
$Z_{z,N}(\tau_*)\ge d_z/2$, using $Z_{1,N}\ge1$ and the finiteness of the list. This excludes empty spaces. With $E_{z,N}=\min\operatorname{spec} D_{z,N}$,
$$
 d_z/2 \le e^{-\tau_* E_{z,N}/2} Z_{z,N}(\tau_*/2).
$$
Use the first estimate of (2) at the fixed time $\tau_*/2$.

**⟨1⟩QED.** Steps 5–6 and A45.1 give all assertions. The order in (3) is large size first and then small physical inverse temperature.

## 3. What composes

**Inputs.** Use §2 on the finite direct sum of [L3 §2](tube-paths.md) seam spaces $H_s(Y^N)$, one for each simple $s\in\mathcal C$. Write $M_z=\bigoplus_s\mathrm{Hom}(s,Fz)$ with the L3 inner products. Use [L6 §2 items 2–5](tube-product.md) for the finite tube algebra and [L83 §§2–3](local-time-limit.md) for local extraction.

**Output A48.3.** One fixed finite energy cutoff carries a faithful representation of the entire tube algebra for every sufficiently large $N$. Every sequence of sizes tending to infinity admits a subsequence with a common heat limit at every positive time, with nonzero physical space in every puncture. On this space the tubes keep their products, adjoints, and commutation with time evolution. The joint neutral word algebras admit the subsequential local theory of L83.3.

**⟨1⟩1.** On the seam sum the energy acts by $\bigoplus_z D_{z,N}\otimes1_{M_z}$ and the tubes act by every matrix $\bigoplus_z 1\otimes T_z$, $T_z\in\mathrm{End}(M_z)$.

**Proof.** Apply L3 items 1–5 to the internal and boundary terms collected into one two-cell density and L6 item 5 to the list of all simple seams. Take $N$ large enough for L3 item 4. Every $M_z$ is nonzero by decomposition of $Fz$.

**⟨1⟩2.** The tube action on a common bounded-energy window is faithful.

**Proof.** Take a cutoff strictly larger than the upper bound of A48.2 step 6 and zero. In every block the spectral projection is a nonzero projection tensored with $1_{M_z}$. Thus the action of each matrix block is isometric there, and the compression preserves multiplication and adjoints.

**⟨1⟩3.** One subsequence gives the asserted heat and tube limits.

**Proof.** In each $K_{z,N}$ use ordered eigenvectors and pass to simultaneous limits of all ordered eigenvalues in $[0,\infty]$, padding missing eigenvalues by infinity. Keep the finite coordinates and tensor by the unchanged $M_z$. For every $t>0$ the sum of heat eigenvalues beyond index $j$ in that puncture is at most $Z_{z,N}(t/2)^2/(j+1)$ as in A45.2 step 2. Thus heat converges in trace norm on the common coordinate space at every positive time. Step 2 keeps every matrix block. On the finite-energy coordinates the matrices act without changing the energy index, so they and their adjoints converge on vectors and compose without an intervening heat operator. They commute with the limiting evolution.

**⟨1⟩4.** The local extraction applies on a further common subsequence.

**Proof.** Use the algebra generated by all word intervals contained in the tested region, acting jointly on the sectors. Locality holds by A2. The mesh $1/N$, at most two adjacent cells per summand, norm at most $Nd$ per scaled term, bounded overlap and $O(N^2)$ total norm after dropping the scalar satisfy L83.2. A48.2 and the fixed finite multiplicities give L83.3. Use the eigenbases from step 3 in that extraction. Its further subsequence preserves step 3.

**⟨1⟩QED.** Steps 1–4 give the claimed representation and extraction. In each limiting puncture (3) gives the heat ratio $d_z$ as $\tau\downarrow0$, since the traces converge at fixed positive $\tau$.

**Open.** These tubes can change a seam and preserve the puncture. A local field changing the puncture would be a different operation. A next test is a uniform lower bound on
$$
 \sup_{\|A\|\le1}\|e^{-\tau D_{z,N}/2}A e^{-\tau D_{1,N}/2}\|_2 ,
$$
for maps from the unit to $z$ intertwining the exterior of a fixed proper arc. Test the desired microscopic junctions separately inside this larger space. An arbitrary exterior observable can spoil positivity in the diagram sum of §2. There is no estimate here for that insertion, no canonical comparison between sizes, and no claim of conformal covariance or identification of localised sectors.
