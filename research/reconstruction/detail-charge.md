# Can entanglement within an inserted Fibonacci block repair its boundary?

*19 December 2026. PR99, by Sol. Proposed.*

A single boundary cup of the ordinary negative Fibonacci chain detects a refinement that fixes the total charge of any inserted interval to the unit. This gives a size-independent upper bound strictly below one on the fine vacuum weight in the entire image. The bound is uniform in the length of the interval and allows arbitrary entanglement in its unit-charge multiplicity space.

## 1. The boundary cup

**Inputs.** In the spherical Fibonacci category take the simple self-dual strand $\tau$, $d=d_\tau=\varphi$, and a normalised cup $\beta:1\to\tau\otimes\tau$ with $\beta^*\beta=1$. Use the ordinary antiferromagnetic chain of [F1 §1](../fibonacci-tree.md#1-two-hamiltonians-on-the-same-degrees-of-freedom) on $\mathcal K_L=\operatorname{Hom}(1,\tau^{\otimes L})$, for even $L\ge4$. Write $P_j$ for the adjacent cup projections, $H_L=-\sum_jP_j$, $e_L=\min\operatorname{spec}H_L$, and $\Omega_L$ for the unique unit ground from [G3 item 3](../vacuum-circle.md#2-result). Use the cyclic convention of [G3 (P)](../vacuum-circle.md#1-setting). Denote the common expectation of the bonds in $\Omega_L$ by $m_L=-e_L/L$.

Let $B$ be any nonempty proper interval of $b$ consecutive strands. Write $p_B$ for the projection onto the total-unit summand of that word, acting on $\mathcal K_L$. Take the bond $P_j$ between its first strand and the preceding exterior strand, and set $\lambda=d^{-2}$.

**Output PR99.1.** For every such $L$ and $B$,
$$
 p_BP_jp_B=\lambda p_B,\qquad
 \|p_B\Omega_L\|^2\le
 F_\lambda(m_L):=\big(\sqrt{\lambda m_L}+\sqrt{(1-\lambda)(1-m_L)}\big)^2
 \le 1-\delta ,
 \qquad
 \delta=1-F_\lambda((1+\lambda)/2)>0.                              \tag{1}
$$
In particular (1) bounds the vacuum weight of the entire image of any synthesis isometry $V$ with $p_B V=V$.

**⟨1⟩1.** The boundary compression in (1) holds on the whole total-unit block of $B$.

**Proof.** By the cyclic convention choose the cut so the exterior strand and the block occur as $\tau\otimes(\tau\otimes Z)$, where $Z=\tau^{\otimes(b-1)}$. An orthonormal basis $u_a:1\to\tau\otimes Z$ of the unit multiplicity has $u_a=(1_\tau\otimes f_a)\beta$ for $f_a:\tau\to Z$ by rigidity. Simplicity of $\tau$ makes $f_a^*f_c$ scalar. Pairing $u_a^*u_c$ and using $\beta^*\beta=1$ gives $f_a^*f_c=\delta_{ac}1_\tau$. Thus the corresponding matrix entry of the boundary compression is
$$
 (1_\tau\otimes u_a^*)(P\otimes1_Z)(1_\tau\otimes u_c)
  =\delta_{ac}(1_\tau\otimes\beta^*)(P\otimes1_\tau)(1_\tau\otimes\beta)
  =\delta_{ac}\lambda\,1_\tau ,
$$
where $P=\beta\beta^*$. The last equality is the squared recoupling coefficient of [F1 §1](../fibonacci-tree.md#1-two-hamiltonians-on-the-same-degrees-of-freedom). Sum the matrix entries to obtain the morphism identity and extend by the remaining strands. An empty multiplicity space gives $p_B=0$. The calculation covers all block lengths, including odd lengths with a unit summand.

**⟨1⟩2.** $m_L\ge(1+\lambda)/2$ for every even $L\ge4$.

**Proof.** The unique ground is invariant up to phase under the cyclic translation, which permutes the bonds. As a trial state use the product of adjacent normalised cups. Each internal cup has expectation one. Each joining bond has expectation $\lambda$ by step 1 with $b=2$, including at the seam. The variational bound for the negative sum gives the result.

**⟨1⟩QED.** For any unit $\eta$ in $\operatorname{ran}p_B$, the two outcomes of $P_j$ have probabilities $\lambda,1-\lambda$ by step 1. Split $\langle\Omega_L,\eta\rangle$ with $P_j$ and $1-P_j$ and apply Cauchy–Schwarz to each term. Taking the supremum gives the bound on $\|p_B\Omega_L\|^2$. The square root of $F_\lambda(m)$ is strictly decreasing for $\lambda<m<1$, by differentiation, and equals one at $m=\lambda$. Apply step 2 and continuity at $m=1$. If $p_BV=V$, then $VV^*\le p_B$.

## 2. Consequence for the energy test

**Inputs.** Use the analysis/synthesis of [PR95 §1](refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin) with fine size $n$, scaled energy $D_n$, predecessor $m$, detail number $N_n$, detail cost $\gamma n$ with $\gamma>0$, and positive odd power $p$. The fine unit ring is the ring in §1. The fine unit ground has $D_n\Omega_L=0$, and the predecessor $D_m$ is nonnegative on the space used for the analysis. This holds automatically in the neutral comparison and is a conclusion on the predecessor in the joint induction of PR95.1. The synthesis preserves the unit puncture and its neutral image lies in $\operatorname{ran}p_B$ for a block as in §1, which may depend on the size.

**Output PR99.2.** Inequality (1) of PR95 requires
$$
                 \epsilon_n\ \ge\ \delta\big((1+\gamma n)^p-1\big).                 \tag{2}
$$
In particular the entangled but separately neutral blocks of [F2.2](../golden-refinement.md#2-a-mesoscopic-positive-bound) fail this whole-space comparison for any choice of positive detail cost and decaying errors. The estimate uses the actual zero-detail synthesis.

**⟨1⟩1.** The squared norm of the component of $U_n\Omega_L$ outside zero detail is at least $\delta$.

**Proof.** The zero-detail component is $V_n^*\Omega_L\otimes0_n$ by the definition of $V_n$. Because the synthesis preserves punctures, the nonunit synthesis inputs give zero components in $V_n^*\Omega_L$. Apply PR99.1 to its neutral image to obtain $\|V_n^*\Omega_L\|^2\le1-\delta$. The analysis is an isometry.

**⟨1⟩QED.** On the zero-detail subspace $1+B_n\ge1$. On the orthogonal detail subspace $1+B_n\ge1+\gamma n$, using nonnegativity of the predecessor and the integer detail number. Evaluate PR95 (1) on $\Omega_L$; its right-hand side is $1+\epsilon_n$. The two detail weights on the left and step 1 give (2). Every inserted block of F2.2 has unit total charge, so any one of them supplies the projection in §1 regardless of its internal state or the block widths.

## 3. A rotation across one boundary

**Inputs.** Keep §1 and suppose $\operatorname{ran}p_B\ne0$. Let $P=P_j$, $p=p_B$ and
$$
 C=\frac{(1-p)Pp}{\sqrt{\lambda(1-\lambda)}},\qquad G_t=e^{t(C-C^*)}.
$$

**Output PR99.3.** The unitary $G_t$ is one gate on the $b+1$ strands of the block and its preceding neighbour. For each unit vector $\eta\in\operatorname{ran}p$,
$$
 \|(1-p)G_t\eta\|^2=\sin^2t,\qquad
 \langle G_t\eta,PG_t\eta\rangle
       =(\sqrt\lambda\cos t+\sqrt{1-\lambda}\sin t)^2.               \tag{3}
$$
In particular one choice of $t$ matches the fine vacuum expectation of this one boundary bond for every such $\eta$.

**⟨1⟩1.** The span of $\eta,C\eta$ is orthonormal, and $G_t\eta=\cos t\,\eta+\sin t\,C\eta$.

**Proof.** From (1) and $P^2=P$ we have $C^*C=p$ and $pC=0$. Thus $C\eta$ is a unit vector orthogonal to $\eta$, and $C-C^*$ takes $\eta$ to $C\eta$ and $C\eta$ to $-\eta$. Exponentiate this two-dimensional rotation. Both $p$ and $P$ act on the union of the block and its preceding strand. The union is proper when $\operatorname{ran}p\ne0$, since a single exterior $\tau$ cannot combine with a unit block to give a unit ring. The gate belongs to that arc algebra and its support bound grows linearly with $b$.

**⟨1⟩QED.** The definition of $C$ gives $P\eta=\lambda\eta+\sqrt{\lambda(1-\lambda)}C\eta$. Applying $P$ again gives $PC\eta=\sqrt{\lambda(1-\lambda)}\eta+(1-\lambda)C\eta$. Inserting these entries in step 1 yields (3). As $t$ runs from $0$ to $\arccos\sqrt\lambda$, the rightmost expression runs from $\lambda$ to one and includes $m_L$ by §1 step 2.

## 4. Scope

A circuit preserving this block's unit-charge subspace still has the obstruction (1). Gates supported wholly inside the block preserve its total charge, since $p_B$ is central in the block endomorphisms. Exterior gates commute with it. If transported vectors converge in norm to the fine vacua up to phase, their norm in the nonunit subspace of the marked block is at least $\sqrt\delta-o(1)$, by (1) and the triangle inequality. The rotation in §3 shows how a cut-crossing gate can change this charge and repair one expectation. Transport of the fine vacuum and the whole-space comparison remain open for circuits that mix those charges.

[F1 §3](../fibonacci-tree.md#3-exponential-obstruction) gives exponential loss for homogeneous binary and ternary product refinements. [F2.2](../golden-refinement.md#2-a-mesoscopic-positive-bound) controls energy per bond for mesoscopic unit inserts. Here one boundary gives a fixed obstruction to the physical energy comparison even if the neutral inserts grow. [W58.3](../seam-conditioning.md#1-statement) gives stronger asymptotic vacuum loss for many small-support tests and covers dressed cups with sufficiently small spread. A growing-width circuit that mixes the block charge through a boundary falls outside this one-block compression argument.
