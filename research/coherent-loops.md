# Can travelling pairs read the puncture without disturbing the ring?

*18 December 2026. L90, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** The clock of [L7](annular-selector.md) uses a ring of letters to test a proposed charge. Can one instead start with an arbitrary state of an occupied ring and return the state unchanged, with the charge written in a register at the mark?

**Idea.** For one pair, recombination need not succeed. Send a coherent sum of pairs. A change of basis at the mark makes the amplitude for any incorrect label exactly zero. Equalise the correct amplitudes by adding a spare flag and rotate into the success space by two reflections. The reflections are local at the ends of opposite traversals.

## 1. One traversal

**Inputs.** Let $\mathcal C$ be a unitary fusion category in [A1](annulus-lattice.md) conventions. Write $\mathcal Z=Z(\mathcal C)$, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$, and use $p,z$ for simple central objects, with their unitary half-braidings. The probe list is the known list of $p$. The actual puncture $z$ is unknown. Put $a=Fz$, $A_p=Fp$, $B_p=F\bar p$, identifying $\bar B_p=A_p$ by the pivotal structure. For any occupied word $X=Y_1\cdots Y_N$ put $K_z(X)=\operatorname{Hom}(a,X)$ with inner product $\operatorname{Tr}_a(g^* k)$. Use
$$
      C_{zp}=\frac{d_z}{\mathcal D}\chi_z(p),\qquad
      \chi_z(p)1_z=\operatorname{ptr}^L_p(c_{p,z}^*c_{z,p}^*)
$$
from [A78.1](present-dimensions.md), with the rightward convention. For fixed $p$ omit the index on $A,B$. Define two local pair preparations in the two different cuts, and the transport
$$
\begin{aligned}
 I_p k &= (R_B\otimes k)/\sqrt{d_p} \in K_z(ABX),\\
 J_p g &= L_B^z(\bar R_B\otimes g)/\sqrt{d_p} \in K_z(AXB),\\
 V_p &= 1_A\otimes e_X^{\bar p}:ABX\to AXB .
\end{aligned}                                                         \tag{1}
$$
In expressions on the spaces $K_z$ a word map acts by postcomposition.

**Output L90.1.** The matrix $C$ is unitary. The preparations in (1) are isometries, $V_p$ is unitary and
$$
                  J_p^* V_p I_p = \frac{\chi_z(p)}{d_p}\,1_{K_z(X)}.    \tag{2}
$$
The equality holds on the entire space, including when $Fz$ is reducible.

**⟨1⟩1.** $C$ is symmetric and unitary.

> **⟨2⟩1.** Its rows are mutually orthogonal.
>
> **Proof.** By [A52.1](turned-ring.md) and A78.1 it is invertible. Hence the characters $\chi_z$ are distinct. By A78.1 step 3 the vectors with entries $\chi_z(p)$ are simultaneous eigenvectors for the matrices with entries $(N_y)_{p q}=[yp:q]$, with eigenvalue $\chi_z(y)$ for $N_y$. These matrices are normal since $N_y^*=N_{\bar y}$ by rigidity and the fusion ring is commutative. For different rows choose $y$ with different eigenvalues.
>
> **⟨2⟩2.** All rows have norm one.
>
> **Proof.** Taking the full trace of the inverse double crossing shows symmetry by cyclicity. Thus $CC^*=C^*C$ is the same diagonal of squared norms by ⟨2⟩1. It commutes with $C$. The column $C_{z1}=d_z/\mathcal D$ has no zero entries, forcing the diagonal constant. The unit row has norm one by the dimension identity of [L3 §2](tube-paths.md).
>
> **⟨2⟩QED.** Use ⟨2⟩1–2.

**⟨1⟩2.** The three maps have the stated metric properties, and
$$
\begin{aligned}
 \sqrt{d_p}\,J_p g &=(1_A\otimes g\otimes1_B)
                         (e^z_A\otimes1_B)(1_a\otimes R_B),\\
 \sqrt{d_p}\,V_p I_p k &=(1_A\otimes k\otimes1_B)
                         ((e^p_a)^*\otimes1_B)(1_a\otimes R_B).
\end{aligned}                                                         \tag{3}
$$

**Proof.** Use the cup norms, A1 and unitarity of the half-braiding. Expand the bend in $J_p$ by A1 and cancel the outgoing cap against $\bar R_B$ by the zigzag. For the other line slide $k$ out by naturality. The cup $R_B$ is central as a map into $p\bar p$, so $(e^p_a\otimes1_B)(1_A\otimes e^{\bar p}_a)(R_B\otimes1_a)=1_a\otimes R_B$. This gives the second line.

**⟨1⟩3.** For $g,k\in K_z(X)$,
$$
 d_p\langle J_p g,V_p I_p k\rangle
            =\operatorname{Tr}_{a A}\big(
               c_{z,p}^*c_{p,z}^*(g^*k\otimes1_A)\big).
$$

**Proof.** Substitute (3) and apply A1 (P). Move $1_A\otimes g^*k$ past $(e^p_a)^*$ by naturality in $\mathcal C$. This operation does not require $g^*k$ to be central.

**⟨1⟩QED.** The right partial trace over $p$ of $c_{z,p}^*c_{p,z}^*$ is a central endomorphism of the simple $z$. Its scalar is $\chi_z(p)$ since taking the remaining trace gives the same full trace by cyclicity. Apply (P) in step 3, then steps 1–2.

## 2. A deterministic register

**Inputs.** Keep §1. Allow a marked auxiliary block, a direct sum of the finitely many required local probe letters on each block and an ordinary register with mutually orthogonal copies of the unit. Gates are morphisms on a block or two neighbours, with the [A1](annulus-lattice.md) action at the cut. For a finite alphabet of site objects all the required local summands are fixed independently of $N$. Put $d_{\max}=\max_z d_z$. Choose any integer $m\ge0$ with
$$
       \theta=\frac{\pi}{4m+2},\qquad s=\sin\theta\le 1/d_{\max}.
$$

**Output L90.2.** With $2m+1$ traversals and local gates at the ends, the same circuit on every simple puncture acts on the blank input as
$$
             |\mathrm{blank}\rangle k\ \longmapsto\ |z\rangle k
                         \qquad(k\in K_z(X)).                          \tag{4}
$$
No measurement, guess of $z$, gap, bound on strand dimension or input Hamiltonian is needed. The circuit has $O_{\mathcal C}(N+1)$ adjacent gates for fixed local site type. It acts linearly on the direct sum of punctures.

**⟨1⟩1.** There are isometries $I$ from the blank space and $J$ from the space of all output letters into the initial and final probe layouts, respectively, such that $A=VI$ satisfies
$$
               J^* A k=s\,|z\rangle k .                               \tag{5}
$$
Here $V$ transports each probe as in §1 and leaves a flag $h=0,1$ at the mark.

> **⟨2⟩1.** Use orthogonal branches $(p,h)$ in both layouts and set
> $$
>      I k=\sum_p (d_p/\mathcal D) I_{p,0} k,\qquad
>      J_q^{(h)}g=\sum_p C_{qp} J_{p,h}g .
> $$
> Then $I$ and the collection of $J_q^{(h)}$ on their direct sum are isometries, and
> $$
>         (J_q^{(h)})^* A k=\delta_{h0}\delta_{qz}\, k/d_z .
> $$
>
> **Proof.** The isometries follow from L90.1 step 1 and the unit row there. Apply (2) to obtain the inner product of rows $q,z$ of $C$, divided by $d_z$, for flag zero. The other flag has zero overlap.
>
> **⟨2⟩QED.** Set $J(|q\rangle g)=s d_q J_q^{(0)}g+\sqrt{1-s^2d_q^2}\,J_q^{(1)}g$. Orthogonality in ⟨2⟩1 gives the isometry and (5).

**⟨1⟩2.** For $P=AA^*$ and $Q=JJ^*$ one has
$$
        \big((2P-1)(1-2Q)\big)^m A k = J(|z\rangle k).
$$

**Proof.** For unit $k$ put $u=J(|z\rangle k)$. Equation (5) gives $QA k=s u$ and $Pu=s A k$. If $s=1$ the claim already holds. Otherwise take $v=(A k-s u)/\cos\theta$. In the orthonormal basis $u,v$, $P$ projects onto $(\sin\theta,\cos\theta)$ and $Q$ onto $(1,0)$. Multiplying gives $(2P-1)(1-2Q)(\sin r,\cos r)=(\sin(r+2\theta),\cos(r+2\theta))$. Now $(2m+1)\theta=\pi/2$. Extend by linearity.

**⟨1⟩3.** The operations in steps 1–2 are available locally.

> **⟨2⟩1.** The initial preparation and its range projection act at the mark and first site. The final preparation and its range projection act at the last site and mark.
>
> **Proof.** Store $A_p$ and the flag at the mark, and the moving $B_p$ just before $Y_1$ in the first block. The map $I$ inserts a normalised sum of cups there. Before the final bend, in the cut with the last site first, the map $J$ inserts $\bar R_{B_p}$ between $Y_N$ and the mark's other letters, with the coefficients of step 1. More explicitly the local map sends $Y_N\otimes|q\rangle$ to the sum of $Y_N B_p A_p$ in the labelled summands. In the cut starting at the mark this becomes precisely $J$ of step 1. Indeed moving $Y_N$ left to start the input pair and then bending $Y_N B_p$ to the end of the output cancels the two $Y_N$ bends by naturality and A1 item 3, leaving $L_{B_p}^z$ on $\bar R_{B_p}\otimes g$. Both local maps are isometries before applying them to a ring, so the two range projections are local too.
>
> **⟨2⟩2.** $V$ and $V^*$ cost one traversal each.
>
> **Proof.** Move $B_p$ at step $i$ through $Y_i$ by $e_{Y_i}^{\bar p}$ into the position before $Y_{i+1}$ on the next block. The two-block map on the used letter is the crossing tensored with $1_{Y_{i+1}}$. The last step moves through $Y_N$ into a distinct outgoing letter on that block. Their product is $e_X^{\bar p}$ by multiplicativity. Keep both flag copies throughout, so the inverse works also on the range of $J$. On each local direct sum, a map between orthogonal isomorphic summands extends to a unitary by exchanging the two via the map and its adjoint and acting identically elsewhere. The same extension works for preparations by exchanging the source with the image, using separate input and output letters.
>
> **⟨2⟩QED.** The layouts with matching probe labels and both flags are taken unitarily to each other. On the final one $2P-1=V(2II^*-1)V^*$ and $1-2Q$ is local by ⟨2⟩1. The projections preserve those layouts. Use ⟨2⟩2.

**⟨1⟩QED.** Prepare $I$, traverse by $V$, apply step 2 and decode by the inverse of the local extension of $J$. Step 3 gives one initial traversal and two for each reflection about the transported space. The final state is exactly (4) with no residual probe. All gates are independent of $z$ in the A1 sense, so direct sums follow.

**Scope.** This is a finite circuit with a distinguished mark and auxiliary letters. A charge measurement on a superposition can decohere its sectors. Equation (4) is the coherent operation before any such measurement. The construction permits arbitrary occupied words. It supplies neither critical dynamics nor a local Hamiltonian implementing the circuit in a single time step.
