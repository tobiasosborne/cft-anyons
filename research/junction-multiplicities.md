# Can consistency force the use of multiplicity spaces?

*17 December 2026. L89, by GPT-6.3 Astra. [Reviewed by Opus 5.5](reviews/junction-multiplicities.md).*

**Question.** Local word operations on a block $X$ act inside the copies of each simple in $X$. Can this restriction be obtained from boundary junctions? Can an interaction pass the low-energy tests while giving too little weight to blocks with enough copies for the desired products?

## 1. The same operation on every strip

**Inputs.** Let $\mathcal C$ be a unitary fusion category, $X$ an object (usually $Y^l$), and $\mathcal M$ range over a list of finite semisimple unitary right module categories including the regular module. Take simple boundary objects $u,v$ and the strip spaces
$$
 H^\mathcal M_{uv}(X)=\operatorname{Hom}_\mathcal M(v,u\triangleleft X),
 \qquad V_a(X)=\operatorname{Hom}_\mathcal C(a,X),\qquad
 E^\mathcal M_{uv,a}=\operatorname{Hom}_\mathcal M(v,u\triangleleft a).
$$
Here $a$ runs over the simples. Use the isometry inner product on maps out of simples and the unitary associativity constraints, suppressed. The regular boundary $(1,a)$ gives $V_a$. The junctions to be tested are
$$
 L_\gamma:V_a(X)\to H^\mathcal M_{uv}(X),\qquad
 L_\gamma f=(1_u\triangleleft f)\gamma,\quad \gamma\in E^\mathcal M_{uv,a}.
$$
These include all channels of the module functor $c\mapsto u\triangleleft c$ from the regular boundary. Give a linear operator on each strip, writing $T_a$ for its component on $(1,a)$.

**Output L89.1.** The condition $T^\mathcal M_{uv} L_\gamma=L_\gamma T_a$ for all these maps is equivalent to one unique word morphism $T\in\operatorname{End}_\mathcal C(X)$ acting by postcomposition by $1_u\triangleleft T$ on every strip. In particular the entire algebra allowed by these conditions is
$$
              \bigoplus_a B(V_a(X)),
$$
with its ordinary products and adjoints. The test can be applied to Hamiltonians or at a single positive heat time, with the same energy convention in all comparisons.

**⟨1⟩1.** The maps $f\otimes\gamma\mapsto L_\gamma f$ give a unitary
$\bigoplus_a V_a(X)\otimes E^\mathcal M_{uv,a}\to H^\mathcal M_{uv}(X)$.

**Proof.** For basis isometries $f,g$ resolving the simples in $X$, $f^*g$ is the identity for the same isometry and zero otherwise. Apply the module star functor to compute inner products. For surjectivity insert $1_u\triangleleft\sum_f ff^*$ on the output of a strip vector and take its components.

**⟨1⟩2.** Intertwining every junction is equivalent in these coordinates to the action $\bigoplus_a T_a\otimes1_{E^\mathcal M_{uv,a}}$.

**Proof.** Test on the spanning elementary tensors of ⟨1⟩1. A basis of $\gamma$ in each channel suffices.

**⟨1⟩QED.** The regular components give the unique morphism $T=\sum_{a,f,g} f\langle f,T_a g\rangle g^*$, with $f,g$ in the same orthonormal basis of $V_a(X)$. Use ⟨1⟩2. Matrix multiplication and adjoints act blockwise. For self-adjoint energies use the finite functional calculus of the exponential and its inverse logarithm on the strictly positive spectrum.

**Interpretation.** Exact junction consistency selects where the Hamiltonian can act. It does not choose a matrix within each space of copies. Conversely every word density, summed on an open chain with no end interactions, satisfies these junction identities. Independent end energies require corresponding modifications. On a ring, [L3 §2 items 4–5](tube-paths.md) gives a different decomposition. The word Hamiltonian acts on puncture spaces, and tube maps act on the seam multiplicities. Requiring commutation with those tubes alone leaves every such density available.

## 2. A thermal obstruction to local matrix units

**Inputs.** Assume [A15 §1](annulus-overlap.md) at $\beta>0$ with actual ring inclusions $j_k:K_k\to\mathcal G$, physical inclusion $J:\mathcal H\to\mathcal G$ and $V_k=j_k^*J$. Put $\rho_k=e^{-\beta H_k}/Z_k$. On a specified microscopic window use a represented unital matrix algebra
$$
          M_k=\bigoplus_a B(\mathbb C^{m_{ak}})\otimes1_{R_{ak}}
$$
on the corresponding decomposition of $K_k$. Omit zero summands. For the image of the word algebra in §1, $m_{ak}=\dim V_a(X_k)$ on the visible blocks. In a ring use the local word algebra, with the remainder of the ring included in $R_{ak}$. Let $D_{ak}$ be the ordinary partial trace of the diagonal $a$ block of $\rho_k$ over $R_{ak}$, with eigenvalues $\lambda_{ak,1}\ge\cdots\ge\lambda_{ak,m_{ak}}$. Their sum over all $a,i$ is one.

**Output L89.2.** Fix an integer $r\ge2$. If the lossless algebra of [L78 §1](local-reconstruction.md) contains a unital $M_r(\mathbb C)$, necessarily
$$
       \Delta_{r,k}=\sum_a\sum_{i>r\lfloor m_{ak}/r\rfloor}\lambda_{ak,i}
                     \longrightarrow0.                                \tag{1}
$$
This number is the exact minimum discarded probability for representing $M_r$ on a corner of $M_k$, allowing the zero corner as complete discard. For a type III factor of recoverable operations with the same unit, the total Gibbs probability of $m_{ak}\le b$ tends to zero for every fixed $b$.

**⟨1⟩1.** A projection $p=\bigoplus p_a\otimes1$ is the unit of such a corner representation exactly when each $\operatorname{rank}p_a$ is divisible by $r$.

**Proof.** In each block the $r$ diagonal units must be orthogonal and equivalent by the off-diagonal partial isometries. Conversely on rank $r l_a$ identify the range with $\mathbb C^r\otimes\mathbb C^{l_a}$ and act on the first factor. Any nonzero component gives faithfulness since $M_r$ is simple.

**⟨1⟩2.** The minimum of $\operatorname{Tr}(\rho_k(1-p))$ is $\Delta_{r,k}$.

**Proof.** The retained probability is $\sum_a\operatorname{Tr}(D_{ak}p_a)$. In the eigenbasis the diagonal entries of $p_a$ lie in $[0,1]$ and sum to its rank. The largest possible trace therefore retains the largest eigenvalues up to that rank, attained by their spectral subspace with an arbitrary choice at ties. Use the largest allowed rank in ⟨1⟩1.

**⟨1⟩3.** A unital recoverable copy gives such projections $p_k$ with $\operatorname{Tr}(\rho_k(1-p_k))\to0$.

> **⟨2⟩1.** There are corner representations with $(1-p_k)V_k\xi\to0$ for every $\xi\in\mathcal H$.
>
> **Proof.** $V_k^*V_k\to1$ strongly since $j_kj_k^*\uparrow1$. Apply [L79 §2, output L79.2](positive-lifts.md) to the given finite algebra.
>
> **⟨2⟩2.** The trace difference between $\rho_k$ and $V_k\rho V_k^*$ tends to zero in trace norm, where $\rho=e^{-\beta D}/\operatorname{Tr}e^{-\beta D}$ for the A15 Hamiltonian $D$.
>
> **Proof.** By A15.1 the extended heats converge in trace norm at $\beta$. Their traces converge to a positive number. Normalise and compress by $j_k^*$ and $j_k$.
>
> **⟨2⟩QED.** Evaluate against $1-p_k$ and apply dominated convergence in an eigenbasis of $\rho$ using ⟨2⟩1 and contractivity.

**⟨1⟩QED.** Combine ⟨1⟩2–3. A type III factor on separable space has $r$ isometries with orthogonal ranges summing to one, by proper infiniteness and equivalence of nonzero projections as used in [L38 §1](net-junction.md). Their pairwise products with adjoints give unital matrix units. Set $r=b+1$ for positive integer $b$. Every smaller block is discarded in full in (1).

**Limits.** The condition concerns a fixed sequence of allowed windows. A von Neumann algebra assembled from many different windows requires an argument that the stated operations are recoverable in the tested window. Passing (1) gives room for matrix units. It does not match prescribed outputs or enforce consistent choices of representatives across scales. It forces neither the use of the unit charge nor an extra tensor factor of prescribed size. A two-dimensional multiplicity permits a qubit even when the microscopic category has no nontrivial braiding. In [half-$E_8$](generator.md), $Y=1\oplus x$ has multiplicities $2,3,1$ on two cells. A qubit requires discarding the entire one-dimensional block and the least-weight direction of the three-dimensional one. The one-dimensional block alone already rules out a unital qubit action on the full word.
