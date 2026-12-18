# Which punctures carry the two phases of the square?

*18 December 2026. A109, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** What does a cluster filling both cycles of the torus contribute to each charge? What is the actual probability of winding for the integrable vertex on the sum of all six Haagerup simples?

## 1. The two constant trace vectors

**Inputs.** Use a **simple** half cell $u$ as in [A47 §§1–3](torus-words.md) with $Y=u\bar u$, $\delta=d_u$, $Q=\delta^2$, $\mathcal C=\langle Y\rangle$. Write $d_z$ and $\omega_z$ for the dimensions and twists of the simples of $Z(\mathcal C)$, and $\mathcal D=\sum_{i\in\mathrm{Irr}(\mathcal C)} d_i^2$. Use [A1–A2](annulus-lattice.md) on $K_z(Y^N)=\operatorname{Hom}(Fz,Y^N)$, $N\ge3$. The notation $f_z(\Gamma)$ denotes the **normalised** graph factor in A47.3. Put $n_z=\dim\operatorname{Hom}(Fz,1)$ and let $w_z$ be the value $\Phi_z$ of a connected cellular grid of A47.2.

**Output A109.1.** On rank zero $f_z=n_z$ and on rank two $f_z=w_z/Q$. The nonnegative integers $w_z$ obey
$$
   w_z=\operatorname{rank}\prod_{j=1}^N\frac{U_{2j}}{\delta},\qquad
   \omega_z w_z=w_z,\qquad
   w_1=1,\qquad \sum_z d_z w_z=\mathcal D .                            \tag{1}
$$
In the product the index $2N$ is the boundary bond. The vector $w$ is fixed by the turn of [A52.1](turned-ring.md).

**⟨1⟩1.** The two values of $f_z$ follow by removal of disk components.

**Proof.** By A47.2, on rank zero all $k$ components contribute $Q$ each and the empty graph contributes $n_z$. On rank two $k-1$ components contribute $Q$ each and the remaining cellular one has value $w_z$. Divide by $Q^k$.

**⟨1⟩2.** $w_z$ is the rank in (1).

**Proof.** Use $N$ vertical circles with one bridge across every consecutive pair in cyclic order in a short time interval, separating the vertex times. This is a connected torus grid with disk faces. Each bridge is $U_{2j}/\delta$ by A47.1. These operators are commuting orthogonal projections by [G5 §2](alternating.md) and the annular action, including at the seam by A47.1. Their product is a projection. Its time closure is the rank.

**⟨1⟩3.** A full spatial shear fixes the grid value, and so does a quarter turn.

> **⟨2⟩1.** In an interval of time away from the bridges let every circle move one full positive spatial period as time increases. The new evaluation is $\omega_z w_z$ using the positive translation convention of A1.
>
> **Proof.** In the band the points retain their cyclic order. Each passage at the seam is the one-cell translation by A47.1 step 2. There are exactly $N$ passages. A1 items 3–4 give the twist for the full power, with the opposite shear giving its inverse.
>
> **⟨2⟩QED.** The shear is a homeomorphism of the torus and carries a cellular grid to a cellular grid. The same holds for the orientation-preserving quarter turn. The vertices in either image have the same cyclic tensors by A47.1 step 1. Apply A47.2 step 6 in the fixed coordinates to each image. A52.1 identifies the second operation with the turn of the trace vector.

**⟨1⟩4.** The vector $w$ is nonzero and $w_1\le1$.

> **⟨2⟩1.** The product in step 2 is nonzero on the ordinary closed paths.
>
> **Proof.** In the graph of G5 choose an edge and take the alternating walk along it and its reverse $N$ times. All factors have nonnegative entries and strictly positive diagonal entry on this walk by G5 §3 steps 3–4. The diagonal entry of the product is therefore positive. The trivial-seam decomposition of [L3 §2](tube-paths.md) gives a nonzero summand in some puncture.
>
> **⟨2⟩2.** Dropping the wrapped factor leaves an image in the unit puncture of dimension one.
>
> **Proof.** On the open word the $N-1$ inner pairs $\bar u u$ are disjoint. Each projection inserts the standard cup divided by $\sqrt\delta$ after contracting against its adjoint. Their product has image on $\operatorname{Hom}(1,Y^N)$ isometric to $\operatorname{Hom}(1,u\bar u)$, of dimension one by simplicity.
>
> **⟨2⟩QED.** Use step 2 and the inclusion of images of the two commuting products.

**⟨1⟩QED.** The turned unit row [A60.1](cup-pressure.md) gives $\mathcal D w_1=\sum_z d_z w_z$ by step 3. The right side is strictly positive by steps 2 and 4. Thus $w_1=1$. The preceding steps give (1).

## 2. All six labels

**Inputs.** Take [A101.1](sum-vertex.md), [A107.1](height-twist.md), [A108 §§1–2](twisted-graphs.md) and the dimension and twist conventions of [L26 §3](central-blocks.md) and [HJ7 §2](haagerup-names.md). In particular $a,c_0$ are the two twist-one labels of dimension $1+d^2$ for $d=d_\rho$. Here $c_0$ is the one with two unit copies on forgetting. Denote by $e_z$ the coordinate vectors.

**Output A109.2.** For the sum of the six simples of $\mathcal H_3$,
$$
       n=e_1+e_b+2e_{c_0},\qquad
       w=e_1+e_b+e_{c_0}+e_a.                                          \tag{2}
$$

**⟨1⟩1.** The ordinary and shifted height traces of the projection of §1 step 2 are four and one respectively.

**Proof.** Its diagram has rank two. Using A108.2 steps 1–3, the residual region can carry any of four odd labels, or only $u$ with the shift. Explicitly the $N$ bridges with no cuts give $\ell=2-2+N=N$ boundary circles in the Euler count of A103.1, all contractible. The disk factor $\delta^N$ is cancelled by the normalisation of the projections. Equivalently, on closed paths each projection replaces the even height between equal odd heights by a rank-one backtrack. A common odd height gives one line in the product and $P$ permutes those lines by A108.1.

**⟨1⟩2.** $w_{c_0}=w_b=1$ and $w_a+w_{c_1}+w_{c_2}=1$.

**Proof.** By A107.1 the two readings of step 1 are $w_1+w_b+2w_{c_0}$ and $w_1+w_b-w_{c_0}$. Use $w_1=1$ from (1). The turned reading of the second trace in A107.1 gives the last identity since $w$ is fixed by a turn.

**⟨1⟩QED.** The two nontrivial twists of $c_1,c_2$ exclude those labels by (1). The four coefficients now found already have weighted sum $1+d^2+2(1+d^2)=\mathcal D$. All remaining coefficients vanish by positivity. Use A107 §1 for $n$.

## 3. The square at zero staggering

**Inputs.** Let $u$ be as in §1 with $\delta>2$. Take the grid of [A103.1](vertex-winding.md) with $M=N$, $N$ even, $t=\lambda/2$, $\delta=2\cosh\lambda$ and zero staggering. Write $F_z(N)$ for its **whole** trace in puncture $z$, with the common normalisation of A103.1. Use [R73.2](square-interfaces.md), hence the six-vertex inputs of [R72](massive-rows.md). For the six-label conclusions use §2 and the ordinary and shifted height readings $Z_0,Z_1$ of A108.2. Here $W$ means spatial winding by an occupied blue cluster.

**Output A109.3.** For some $\epsilon>0$ depending on the input, along all even $N$,
$$
       \frac{F_z(N)}{F_1(N)}
            =\frac{n_z+w_z}{2}+O(e^{-\epsilon N}).                    \tag{3}
$$
For the six-label sum the nonzero limiting ratios in order $1,b,c_0,a$ are $1,1,3/2,1/2$. In the ordinary closed-height law,
$$
 \begin{aligned}
   \mathbb P_{\rm cl}(W)&=2/5+O(e^{-\epsilon N}),\\
   Z_1/Z_0&=1/10+O(e^{-\epsilon N}),\\
   \mathbb P_{\rm cl}(\text{a spatially winding interface})
                     &=e^{-\Theta(N)} .                               \tag{4}
 \end{aligned}
$$

**⟨1⟩1.** With $p_i$ the ordinary periodic random-cluster ranks,
$$
 \frac{F_z(N)}{\delta^{-N^2}Z_{\rm FK}}
       =p_0(n_z+w_z)+O(e^{-\epsilon N})
$$
uniformly in the finite label set.

**Proof.** In A103.1 (2), $a=1$. Apply §1 to the two constant terms and $p_2=Qp_0$. On rank one use the uniform bound of A47.3 and the upper bound from R73.2. This does not require the separate charged graph weights to be positive.

**⟨1⟩2.** Equation (3) follows, including the four ratios for the six-label sum.

**Proof.** $p_0$ tends to $1/(1+Q)$ by R73.2 and $n_1=w_1=1$. Divide step 1 by its unit case and substitute (2).

**⟨1⟩3.** For the six-label sum the ordinary closed-height ranks two and zero have masses $4/10$ and $6/10$ up to exponentially small errors.

**Proof.** Before normalisation these two masses are $4p_0$ and $6p_0$ by A108.2. Rank one has weight at most $2p_1$ there. Apply R73.2.

**⟨1⟩QED.** The winding event contains rank two and excludes rank zero. For the shift keep a quarter of the rank-two mass and at most all the rank-one mass by A108.2. Its graph multiplier for ordinary heights is bounded above and below by positive constants, so both exponential bounds for the spatial interface transfer from R73.2. This proves (4).

**Scope.** The two constant vectors arise from different topologies in the statistical sum. The square has a fixed aspect ratio. Ratios of these traces alone do not measure splittings between individual eigenvalues. The result uses neither a nonzero staggering nor the pure $\rho$ bond.
