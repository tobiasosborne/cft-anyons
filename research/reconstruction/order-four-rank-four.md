# Which lattice is forced inside the order-two extension?

*18 December 2026. PR42, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-rank-four.md).*

**Inputs.** Use the strongly rational extension $W=V\oplus M_1$ of [PR39 §1](order-four-lattice.md#1-two-conformal-extensions), the fields of [PR40 §2](order-four-fields.md#2-two-charged-fields-and-their-products), and the stresses of [PR41](order-four-coset.md), under their full hypotheses. The involution $\iota$ of $W$ has eigenvalues $+1,-1$ on $V,M_1$ respectively by the order-two multiplication. Use [Mason, Theorem 1 and Remark 2, p. 3](https://arxiv.org/pdf/1110.0544#page=3), [§12 pp. 16–17](https://arxiv.org/pdf/1110.0544#page=16) and [§14, (41)](https://arxiv.org/pdf/1110.0544#page=19) for the lattice with the conformal vector of a Cartan subalgebra. Use the affine facts of PR37 and [Wassermann, pp. 47–50](https://arxiv.org/pdf/1004.1287#page=47) for integrability, positive-level unitarity and the Sugawara formulas.

**Output PR42.** For the Cartan below the maximal lattice subVOA of $W$ has rank four with Gram matrix
$$
     \begin{pmatrix}
       2&-1&1&0\\
       -1&2&0&1\\
       1&0&4&2\\
       0&1&2&4
     \end{pmatrix}.                                                   \tag{1}
$$
Its discriminant form is $(\mathbb Z/5)^2$ with quadratic value $(x^2-xy+y^2)/5$ modulo one. The commutant of the charge-four Virasoro vector $C-T$ in $W$ is this lattice VOA. Its fixed part under $\iota$ is the corresponding commutant in $V$.

**⟨1⟩1.** There is an abelian current $R\in M_1$ with $g(R)=30$ and stress $T$.

**Proof.** By PR39.1 the centre of $W_1$ has basis $J$ and a vector on the odd singlet line. The invariant metric on $W_1$ is nondegenerate by strong rationality. The centre is orthogonal to the derived algebra by invariance, and the two singlets are orthogonal by the involution. Rescale the odd vector to obtain $R$. Its stress $R(-1)^2\mathbf1/60$ is even and commutes with the four currents of $V$ by the current relations. By PR41 it is a linear combination of the commuting stresses $T,C-T$. Their first products force each coefficient of a Virasoro vector in this plane to be zero or one. Its charge is one, forcing $T$.

**⟨1⟩2.** For a Cartan $\mathfrak h$ of $W_1$ with basis $H,D,J,R$, choose
$$
       H=\operatorname{diag}(2,0,-2),\qquad D=\operatorname{diag}(1,-2,1)
$$
in the defining three-dimensional space of the simple ideal. The Cartan conformal vector is $\omega_{\mathfrak h}=T_A+T_J+T$. It is fixed by $\iota$, which negates $D,R$ and fixes $H,J$.

> **⟨2⟩1.** The simple Cartan is stable with the indicated signs.
>
> **Proof.** PR39 gives the principal simple inclusion. The centraliser of $H$ in $\mathfrak{sl}_3$ is the displayed diagonal plane since its eigenvalues are distinct. Its fixed part under $\iota$ is the Cartan of the given $\mathfrak{sl}_2$, the line of $H$. The trace metric on $\mathfrak{sl}_3$ is the level-one form and $D$ is orthogonal to $H$.
>
> **⟨2⟩QED.** The stress of $\mathfrak{sl}_3$ at level one equals both its two-boson Cartan stress and that of the principal $\mathfrak{sl}_2$ at level four. Indeed all three have charge two. In the simple unitary level-one affine vacuum choose the compact form with the defining triplet unitary and its Cartan diagonal. Each difference from the full affine stress commutes with the corresponding subcurrents by the primary commutators as in PR41 step 1. Its norm squared is the charge difference divided by two, hence zero. This argument takes place inside the simple affine subVOA with its own standard form. Use step 1 for the remaining two directions.

**⟨1⟩3.** The commutant of the Virasoro algebra of $C-T$ in $W$ equals the maximal lattice algebra $V_\Lambda$ of $\mathfrak h$. It contains the currents of $W_1$ and the vector $X$ of PR40 (3).

> **⟨2⟩1.** The commutant is the maximal subVOA with conformal vector $\omega_{\mathfrak h}$.
>
> **Proof.** $W$ is simple strongly regular by PR39 and $L_1 W_1=0$ by self-contragredience. The Lie Cartan is nondegenerate. Its Heisenberg stress and the difference $\omega-\omega_{\mathfrak h}=C-T$ commute by the current relations. On the commutant of the latter Virasoro algebra, the modes $L_{-1},L_0$ of $\omega_{\mathfrak h}$ are the total derivative and grading, so this is a subVOA with the given conformal vector. Every such subVOA commutes with $C-T$ since its $L_{-1}$ agrees with the full derivative there. Equivalently use the commutant identity $\operatorname{Com}_W(A)=\ker L^A_{-1}$ of Mason §12 on $C-T$, which is killed by $L^{\mathfrak h}_{-1}$. Apply Mason Theorem 1. By (41) the momentum coordinates are those of this very Cartan.
>
> **⟨2⟩2.** $X$ commutes with the complementary stress.
>
> **Proof.** The vector $X$ has zero $C-T$ weight by PR41 and all positive modes kill it because there are no lower states of $J$-charge five in $V$. The complement has Hermitian Virasoro modes in the ambient $V_L$ used there. Thus the squared norm of $L_{-1}^{C-T}X$ is $2\langle X,L_0^{C-T}X\rangle=0$. All these identities are in $V$ and persist in $W$. Vanishing of the modes from $-1$ up is regularity of the stress product.
>
> **⟨2⟩QED.** The currents commute with the complementary stress by step 2 and the current relations. Apply both substeps. The lattice VOA is stable under $\iota$ by step 2, so the fixed part is the asserted commutant in $V$.

**⟨1⟩4.** The lattice contains the simple roots of $A_2$ and two additional vectors $p,q$ with Gram matrix (1) in this order.

> **⟨2⟩1.** The simple roots are present, and every momentum contributing to $X$ has simple part one of the two fundamental weights, $J$-part $J/2$ and $R$-part $\pm R/6$.
>
> **Proof.** The root currents in step 3 have the ordinary $A_2$ root weights and zero abelian charges. At weight one this realises the norm-two roots as lattice vectors. For $X$, all positive Cartan modes vanish, since they commute with $J_0$ and there is no grade below two with that charge even in $W$ by PR39. Thus its Cartan components are oscillator-free lattice states of square four. The $J$-charge is five. The $R$ stress has weight $5/12$ by steps 1 and 3 and PR41, giving $R$-charge $\pm5$. The simple part therefore has square $4-25/10-25/30=2/3$ and $H$-value two. In the real simple Cartan this gives $(2,-1,-1)/3$ or $(1,1,-2)/3$ by the two displayed diagonal coordinates. Equivalently solve in the complex Cartan with the trace form, with the same two solutions.
>
> **⟨2⟩QED.** The involution exchanges the two fundamental weights by step 2 and reverses the $R$ direction. Since $X$ is fixed, both members of at least one such orbit occur. Call the member with the first fundamental weight $p$, its partner $q$. Their inner product is $1/3+25/10-25/30=2$. Pair with the ordered simple roots $e_1-e_2,e_2-e_3$ to obtain (1).

**⟨1⟩QED.** The determinant in (1) is 25. In the dual basis the last two elements have top coordinates $(-1/5,0),(0,-1/5)$ in the original basis and Gram matrix $\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)/5$. Hence their classes are independent of order five and give the displayed discriminant form by taking half the norm. This form has no nonzero isotropic vector, since $-3$ is not a square modulo five. Any further vector of the even lattice $\Lambda$ would give such a class by integral pairing with the sublattice and even norm. Thus this sublattice already equals $\Lambda$. Use step 3.

**Scope.** This forces one rank-four lattice inside the extension. It does not assert rationality of the other charge-four commutant or specify the extension of their product.
