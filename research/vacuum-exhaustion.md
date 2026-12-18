# Does the vacuum reach every state kept by the heat limit?

*18 December 2026. A85, by GPT-6.3 Astra. [Review record](reviews/vacuum-exhaustion.md).*

**Question.** The diagram sector inside a general cup chain can carry only a small fraction of its heat. Does the vacuum nevertheless generate the entire neutral heat space? Do all charged states lie in the corresponding local charged orbit?

**Idea.** There are two uses of the planar diagrams. On an interval they give a positive conditional expectation with a length-independent lower bound. On a circle they act through a finite tube algebra, so the energy-window norms seen in all the diagram punctures already dominate their norms in any ambient puncture. Together these transfer [the path comparison](height-vacuum.md) beyond path graphs.

## 1. Two finite comparisons

**Inputs.** Use the diagram input $\mathcal T$ of [A80.1](common-disk.md) for a [G5](alternating.md) resolution in $\mathcal C$ with $1<d<2$. Let $J:\mathcal T\to\mathcal C$ be evaluation, preserving tensor products, adjoints, cups and traces as in A80.1 step 1. Write $Y=J(Y_0)$ and $\theta_k$ for evaluation on endomorphisms of $Y_0^k$. Use $\theta_k E_k$ for trace-orthogonal projection onto that subalgebra in $\operatorname{End}(Y^k)$. Use the representations $\pi^X_{z,N}$ of an arc coupon in $K^X_{z,N}$ for $X=\mathcal T,\mathcal C$ from [A1–2](annulus-lattice.md). For either input write $L^X_{z,N}$ for the positive uniform cup sum. Put $\Pi^X_{z,N,K}=1_{(-\infty,K]}(N(\Lambda_N-L^X_{z,N}))$ with the common reference of A80.1.

**Output A85.1.** There is $c_0<\infty$ independent of $k$ such that
$$
          0\le B\le c_0\,\theta_k E_k(B)\qquad(0\le B\in\operatorname{End}(Y^k)).
                                                                         \tag{1}
$$
For $k<N$, every diagram word $A\in\operatorname{End}(Y_0^k)$ on any arc, real $K$ and simple ambient puncture $z$,
$$
 \|\Pi^{\mathcal C}_{z,N,K}\pi^{\mathcal C}_{z,N}(\theta_k A)
                                 \Pi^{\mathcal C}_{z,N,K}\|
 \ \le\
 \max_{w\in\operatorname{Irr}Z(\mathcal T)}
      \|\Pi^{\mathcal T}_{w,N,K}\pi^{\mathcal T}_{w,N}(A)
                                 \Pi^{\mathcal T}_{w,N,K}\| .           \tag{2}
$$

**⟨1⟩1.** Equation (1) holds.

> **⟨2⟩1.** Resolve $Y_0^k$ into multiplicity spaces $V_i$ for simples $i$ of $\mathcal T$, and let $n_{ia}$ be the multiplicity of the ambient simple $a$ in $J(i)$. In the ambient $a$-block use the decomposition $\bigoplus_{i,\mu\le n_{ia}}V_i$. Then for $V_i\ne0$
> $$
>            E_k(B)_i=\frac1{d_i}
>                \sum_{a,\mu\le n_{ia}}d_a\,B_{a;i\mu,i\mu}.
> $$
>
> **Proof.** In these coordinates the evaluation of a matrix at $i$ acts identically in every one of its copies. The categorical traces weight ordinary block traces by $d_i$ and $d_a$ respectively. Test the orthogonal projection against an arbitrary matrix at $i$.
>
> **⟨2⟩QED.** For $B\ge0$ each indicated diagonal block is bounded above by $(d_i/d_a) E_k(B)_i$. In each ambient block $B_a$ is at most $\sum_i n_{ia}$ times its block diagonal. Indeed apply Cauchy–Schwarz to the sum of the images of the components of a vector under $B_a^{1/2}$. Take $c_0=\max_a(\sum_i n_{ia})\max_{i,a}(d_i/d_a)$ using only the two finite simple lists.

**⟨1⟩2.** At $X=Y_0^N$, evaluation induces a unital star homomorphism
$$
             \operatorname{Tube}^{\mathcal T}_{\{X\}}
                  \longrightarrow \operatorname{Tube}^{\mathcal C}_{\{JX\}} .
$$

> **⟨2⟩1.** For a tube disk $t:Xc\to cX$ on any side object $c$, the map takes $[t]$ to $[Jt]$ with the resolutions of [L6 §§1–2](tube-product.md).
>
> **Proof.** Define the map by this rule on simple side summands and extend by linearity. On applying $J$ to a resolution of $c$ the isometries still have orthogonal ranges summing to the identity. Resolve each of their domains further into ambient simples. In the definition of $[Jt]$ use the composites of these isometries. The result is the sum of the images of the simple side terms of $[t]$. Independence of the resolution follows by unitary changes of basis, or by L6 item 2 and faithfulness of the block list.
>
> **⟨2⟩QED.** In L6 item 3 the product stacks the two disks, then resolves their tensor product side. Apply ⟨2⟩1 to this side and use tensoriality. The same computation permits arbitrary side objects before resolving, by composing their isometries with the resolutions of each pair. The adjoint of L6 item 4 bends the adjoint disk using the chosen cups, preserved by $J$. The identity has unit side and is preserved.

**⟨1⟩3.** Simultaneous time actions on all punctures identify the opposite of the diagram tube algebra in step 2 with the full direct sum of matrix blocks on $K^{\mathcal T}_{w,N}$. The ambient time actions give the corresponding identification for $\mathcal C$.

**Proof.** By [A52.1 step 2](turned-ring.md) time action is the algebraic transpose of the L6 representation on $\operatorname{Hom}(X,Fw)$ under the trace pairing with $K^{\mathcal T}_{w,N}$. With the L6 normalisations the adjoint map $k\mapsto\sqrt{d_w}\,k^*$ identifies these two Hilbert spaces antiunitarily. Thus transposition respects adjoints and reverses multiplication. Apply L6 item 5. The proof in the ambient category uses $JX$ and its simple central labels.

**⟨1⟩4.** In the time actions of step 3 the homomorphism of step 2 sends every diagram word on an arc to its evaluation on that arc and the cup sum to the ambient cup sum.

**Proof.** A word starting at the cut acts by a disk on the full ring with identity padding and unit side. The one-cell bend has side $Y_0$ and disk $1_{Y_0^{N+1}}$. Indeed the first formula in A52.1 step 2 gives the A1 bend with $X$ there replaced by one cell, by naturality at its cup as in that same step. Evaluation therefore preserves the bend and its inverse. Conjugate to obtain words at every position including the periodic bond. Sum the evaluated cups.

**⟨1⟩QED.** The induced map on the two direct sums of time actions is a unital star homomorphism, since transposition occurs twice. It preserves the spectral projections in (2) by finite functional calculus and step 4, using the common scalar subtraction. It is contractive, since $T^*T\le\|T\|^2 1$ is preserved. Restrict its output to block $z$ and use the maximum norm of the source blocks.

## 2. Full support

**Inputs.** Use §1 with [A48 §§2–3](charged-heat.md) under [A44 (R)](critical-rectangles.md), including the use of this same crossing input at $d$ for the diagram resolution. Take any joint heat and local extraction of the ambient uniform cups, one copy per simple puncture as in [A68](charge-support.md). Denote by $P$ the unit vacuum projection of [A66.3](arc-cyclicity.md), and by $\mathcal F_z(I)$ the bounded local endpoints of A68.3. Write $H_z$ for the entire physical heat space of label $z$.

**Output A85.2.** For every nonempty proper open arc $I$ and every simple puncture $z$,
$$
          P=1,\qquad
          \overline{M(I)\Omega}=H_1,\qquad
          \overline{\{B\Omega:B\in\mathcal F_z(I)\}}=H_z .             \tag{3}
$$
Every label is present, and the hot projection of [A69.4](charge-unitaries.md) is the identity. On the common further extraction and cut of [A70](charged-spectators.md) through [A75](charged-braiding.md), their generated braided category with local arrows is equivalent to all of $Z(\mathcal C)$, on the full physical spaces. In particular this conclusion requires no restriction on integral subcategories.

**⟨1⟩1.** If positive contractive ambient words $B_N$ on a common compact subarc satisfy $\langle\Omega_N,B_N\Omega_N\rangle\to0$, then for each fixed $K$
$$
          \max_z\|\Pi^{\mathcal C}_{z,N,K}\pi^{\mathcal C}_{z,N}(B_N)
                                     \Pi^{\mathcal C}_{z,N,K}\|\to0 .
$$

**Proof.** The diagram words $A_N=E_{k_N}(B_N)$ are positive contractions. Their ground expectations are identical by A80.1 step 3 and QED, using the unit disk embedding. By [A84.2 (5)](height-vacuum.md) their compressions on every diagram puncture go to zero uniformly in the finite label list. Apply (2), then (1) in the ambient action and compress by the same spectral projections. The constant $c_0$ is independent of the arc size.

**⟨1⟩2.** The projection $1-P$ vanishes.

**Proof.** It is in the global commutant by A66.3. By A68.2 step 3 choose positive contractive representatives with clearance in one proper arc implementing its common lift. Their vacuum expectation tends to zero. Step 1 on the unit puncture forces every diagonal entry of $1-P$ on the ordered physical eigenbasis to vanish, since each basis vector has finite energy and the cutoff can be chosen strictly larger. Use positivity.

**⟨1⟩3.** The global unit commutant is scalar, the hot projection is one and (3) holds.

**Proof.** Apply irreducibility and cyclicity in A66.3 with step 2. A69.4 gives a nonzero central projection, which must be the identity. A68.1 gives $\pi_z(P)=1_{H_z}$ in every puncture, so A68.3 gives the last equality. These spaces are nonzero by the upper bound on the lowest energies in A48.2.

**⟨1⟩QED.** Step 3 makes every simple present. Use [A71 §§1–2](charged-fusion.md), [A72.2](charged-simplicity.md) and A75.1–2 with $G_z=H_z$. The conventions are those of A75, where the letter $x$ uses the puncture $\bar x$.

**Scope.** The conclusion concerns the heat spaces of this prescription with $1<d<2$. It does not classify representations outside the generated category, prove the stress tests, or identify unrelated extractions. At $d=2$ the diagram input need not be finite.
