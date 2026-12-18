# Can a winding probe be calibrated on a square torus?

*18 December 2026. A97, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** In a positive model with trivalent vertices a trajectory through a split need not be unique. Is there still a precise signal for the experiment in which we create a pair, take one particle round the hole and try to recombine it?

## 1. Two directions and one detector

**Inputs.** Take [A1](annulus-lattice.md), [A52.1](turned-ring.md) and [A78.1](present-dimensions.md) for a unitary fusion category $\mathcal C$. Write $\mathcal D=\sum_i d_i^2$ with $i$ running over its simples. The labels $p,z$ run over the simples of $Z(\mathcal C)$. Take a family of torus diagrams with circumferences $n,m$, ordinary trace vectors $F_z(n,m)$ and rightward turned traces $F_z(m,n)$ of the same family. Require all coordinates in both directions to be nonnegative and each vector nonzero. Consider the following explicitly chosen probability on the original sector labels,
$$
 \pi_z(n,m)=\frac{d_z F_z(n,m)}{\sum_w d_w F_w(n,m)} .
$$
Use the single-probe preparation, passage and recombination of [L90.1](coherent-loops.md), with return operator $J_p^* V_p I_p$. The passage takes place on a state in a fixed puncture, with the charge sampled according to $\pi$.

**Output A97.1.** With the rightward convention the mean return amplitude and the mean probability of return to the vacuum channel of the pair are
$$
 \mathbb E_\pi[\chi_z(p)/d_p]
        =\frac{F_p(m,n)}{d_p F_1(m,n)},\qquad
 \Pr(\text{vacuum return}\mid z,\ p\text{ sampled})=\frac1{d_z^2},      \tag{1}
$$
where in the second experiment $p$ is sampled independently with probability $d_p^2/\mathcal D^2$. The unit probabilities satisfy
$$
     \pi_1(n,m)\pi_1(m,n)=\mathcal D^{-2},\qquad
     \pi_1(n,n)=1/\mathcal D.                                          \tag{2}
$$
In particular on a square, the probability of a nonunit answer from an exact charge readout is $1-1/\mathcal D$ for this ensemble.

**⟨1⟩1.** The denominator is $\mathcal D F_1(m,n)$ and both unit traces are strictly positive.

**Proof.** Use the two unit-row identities of [A60.1](cup-pressure.md) and the input signs.

**⟨1⟩2.** The amplitudes obey the first formula of (1).

**Proof.** Put $C_{zp}=d_z\chi_z(p)/\mathcal D$ as in A78.1. The matrix is symmetric by the full trace of the inverse double crossing. Thus multiplying the amplitudes of L90.1 by $\pi_z$ and summing gives $(CF(n,m))_p/(d_p F_1(m,n))$. Apply A52.1. This number is between zero and one by the input signs and the contraction bound in L90.1.

**⟨1⟩3.** For any unit vector of label $z$ and specified probe $p$ the probability of recombination is $|\chi_z(p)/d_p|^2$.

**Proof.** Measure the projection $J_p J_p^*$ after the first passage of L90.1. Its norm squared on the returned vector is the squared modulus of the scalar in that result. Average with the indicated weights. The norm of row $z$ of $C$ is one by L90.1, giving $1/d_z^2$.

**⟨1⟩QED.** The first equality of (2) follows by multiplying the two ratios of unit traces from step 1. Use positivity on the square and sum the remaining probabilities. The charge readout can use [L90.2](coherent-loops.md).

## 2. A positive trivalent example

**Inputs.** Take the pure $\rho$ of $\mathcal H_3$ and the real self-duality of [A94 §1](trivalent-faces.md). Write $d=(3+\sqrt{13})/2$, and use
$$
       V=I+U-\lambda(P+J),\qquad 0\le\lambda\le1/z_*
$$
with $z_*=(5-\sqrt{13}+\sqrt{6(1+\sqrt{13})})/12$, the entry called $z$ in A94. Use the same $V$ on every vertex. On $2n$ sites form layers $A_n,B_n$ on alternate bonds, with $n\ge3$, in the [A1–A2](annulus-lattice.md) action on each puncture. Take
$$
            F_z(n,m)=\operatorname{Tr}_{K_z(\rho^{2n})}
                       (A_n^{1/2}B_n A_n^{1/2})^m,\qquad m\ge3 .
$$

**Output A97.2.** These traces meet §1. In particular with $\mathcal D=3(1+d^2)$ their square-torus probability of a nonunit answer is $1-1/\mathcal D$. For the sampled probe of (1), the failure probability on a square lies in
$$
 \left[(1-1/\mathcal D)(1-(3d)^{-2}),\
       (1-1/\mathcal D)(1-(2+3d)^{-2})\right].
$$

**⟨1⟩1.** The traces are nonnegative and the unit one is nonzero.

**Proof.** Both layers are products of positive operators on disjoint bonds by A95.3 of [the height calculation](positive-heights.md) and A2. The trace equals that of $(A_n B_n)^m$ by cyclicity. In the unit space take the product of adjacent standard cups on each of the two matchings. The corresponding vectors are eigenvectors of the respective layers with eigenvalue $(1+d-\lambda)^n>0$. Their overlap is nonzero since the matchings close to one loop with value $d$, using the real self-duality. Consequently the two layer supports are not orthogonal, so the positive sandwich is nonzero.

**⟨1⟩2.** The rightward turn exchanges $n,m$.

**Proof.** Use the cyclic product from step 1. Place the vertices on $(i,j)$ with $i+j$ even, modulo $(2n,2m)$, and join each to $(i\pm1,j+1)$. A horizontal cut crosses $2n$ lines and successive rows update alternate bonds. The map $(i,j)\mapsto(j,-i)$ preserves this lattice and exchanges the periods. Each coupon is read by the quarter turn of A94.1, which fixes $V$. Real self-duality identifies all incoming and outgoing strands. A52.1 step 1 moves the two cuts off the coupons. The starting parity of a layer does not affect the trace by cyclicity.

**⟨1⟩QED.** Apply §1. The simple dimensions of $\mathcal H_3$ give $\mathcal D$ and [L26 §3](central-blocks.md) gives the smallest and largest nonunit central dimensions $3d$ and $2+3d$. In the unit sector the vacuum return is certain. Bound the other terms using (1) and (2).

**Scope.** These are experiments with a probe whose winding is imposed. The dimension-weighted distribution differs from the ordinary closed-height trace, whose multiplicities are fixed by [L3](tube-paths.md). Even a constant signal on squares does not count spontaneously formed winding components. The formulas use neither a spectral Yang–Baxter equation nor a continuum limit.
