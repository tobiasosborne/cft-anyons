# How much positivity suffices for ordered local products?

*17 December 2026. L79, by GPT-6.3 Astra. [Reviewed by GPT-6.2 Sol](reviews/positive-lifts.md).*

**Question.** Can we split local reconstruction into an order test and a separate choice of physical states? Do we need a uniform almost-idempotence theorem for the whole algebra?

**Result.** A positive lift on each *single* observable's real functional calculus suffices if its first two moments have the right physical matrix elements. For a generating family of projections only the first moment is needed. Conversely, for an increasing union of finite algebras we can arrange exact local matrix units on a corner carrying asymptotically all the physical vectors. Neither assertion requires a small defect on the microscopic unit ball.

**Related work.** [Kitaev, (12.1)–(12.5) and Theorem 12.1, pp. 40–41](https://arxiv.org/pdf/2405.02434#page=40) studies a completely bounded defect and a corrected product. For ordinary positive maps see [almost-idempotent-positive-maps, N1 and N3 at c7aa2f0](https://github.com/tobiasosborne/almost-idempotent-positive-maps/blob/c7aa2f03bfac91c57fc2c7ec6c826e0efca07182/lean/STATEMENTS.md#L51-L103). N3 supplies a positive decoder into an abstract Jordan algebra. Here the decoder being tested is the actual compression to a specified Hilbert space. Order of multiplication refers to the ordinary product on this space. Section 3 tests a more direct use of N1.

## 1. Two moments per observable

**Inputs.** Let $V:H\to K$ be an isometry of complex Hilbert spaces, $C(X)=V^*XV$, $P=VV^*$, and $M\subset B(K)$ a unital star algebra. For each of two self-adjoint contractions $a,b\in B(H)$ take a unital positive real-linear map $\Delta_a:C(\operatorname{spec}a,\mathbb R)\to M_{\rm sa}$ and likewise $\Delta_b$. Identify real functions with their represented operators. A positive unital lift on a concrete norm-closed unital Jordan algebra containing $a,b$ restricts to such maps by polynomial approximation. For $r=a,b$ require
$$
       \|C\Delta_r(x)-x\|\le\varepsilon \qquad(x=r,r^2).
$$
Write $A=\Delta_a(a)$, $B=\Delta_b(b)$.

**Output L79.1.** With ordinary operator norm,
$$
 \|AV-Va\|\le\sqrt{3\varepsilon},\qquad
 \|C(AB)-ab\|\le5\varepsilon .                                         \tag{1}
$$
In the setting of [L78 §1](local-reconstruction.md), allow varying maps into $M_n$ and arbitrary comparisons as there. Weak convergence $V_n^*\Delta_{r,n}(x)V_n\to x$ at $r,r^2$ suffices for (1) of L78 for that lift. This holds for any number of separate tests and passes to each fixed ordered word.

**⟨1⟩1.** $A$ is a contraction and $A^2\le\Delta_a(a^2)$.

**Proof.** Contractivity follows from order. Take finite continuous nonnegative partitions of unity $g_i$ on the spectrum with mesh tending to zero and sample points $\lambda_i$ in their supports. With $F_i=\Delta_a(g_i)$ the map $W\xi=(\sqrt{F_i}\xi)_i$ is isometric. For $L=\operatorname{diag}(\lambda_i)$ on this sum, $W^*L^2W-(W^*LW)^2=W^*L(1-WW^*)LW\ge0$. Pass to the norm limit using uniform approximation of both functions.

**⟨1⟩2.** The first bound in (1) holds, and likewise for $b$.

**Proof.** Put $d(x)=C\Delta_a(x)-x$. Expand and apply ⟨1⟩1 to obtain
$$
 0\le (AV-Va)^*(AV-Va)
 =C(A^2)-C(A)a-aC(A)+a^2
 \le d(a^2)-d(a)a-a\,d(a)\le3\varepsilon\,1 .
$$

**⟨1⟩3.** The second bound in (1) holds.

**Proof.** $C(AB)-C(A)C(B)=((1-P)AV)^*((1-P)BV)$. Project the two differences of ⟨1⟩2 onto $1-P$ to bound this by $3\varepsilon$ in norm. The remaining difference costs at most $2\varepsilon$ by contractivity.

**⟨1⟩4.** In the varying setting the lifts implement $r$ in the entire output norm.

**Proof.** For a fixed $\xi$ expand $\|(\Delta_{r,n}(r)V_n-V_nr)\xi\|^2$. The upper limit of the first term is at most $\|r\xi\|^2$ by ⟨1⟩1 and the weak second moment. The cross terms tend to $-2\|r\xi\|^2$ by the weak first moment. The last term tends to $\|r\xi\|^2$ by weak Gram convergence. The lifts are self-adjoint.

**⟨1⟩QED.** Use ⟨1⟩2–4 and the product identity in L78.3 ⟨1⟩1. For a projection $r$, any effect $0\le A_n\le1$ obeys $A_n^2\le A_n$, so ⟨1⟩4 uses only its first moment.

**Example and limits.** On a qubit take $\Delta(a)=a\oplus a^{\mathsf T}$ and $V_t\xi=(\sqrt{1-t^2}\xi,t\xi)$ for $0\le t\le1$. Selecting the first block gives an exact abstract decoder. Both moments under the physical compression $C_t$ have error at most $2t^2$. For the imaginary Pauli matrix $Y$ the vector error is $2t$ since $Y^{\mathsf T}=-Y$. With the real diagonal Pauli matrix $Z$, $C_t(\Delta(Y)\Delta(Z))=(1-2t^2)YZ$. In particular the orders in (1) cannot generally be improved. Choosing only the transpose block preserves squares under the abstract transpose decoder, but reverses products. The comparison with a prescribed physical action cannot be discarded.

## 2. Simultaneous local choices on a finite algebra

**Inputs.** Use [L78 §§1–3](local-reconstruction.md). Let $F\subset B(H)$ be a unital finite-dimensional star subalgebra with a given set of matrix units. Write $\mathcal R=\mathcal R(M)$. A corner with unit $p_n$ carries asymptotically all physical vectors when $(1-p_n)V_n\xi\to0$ for every $\xi$.

**Output L79.2.** The following are equivalent.

1. For a family of projections generating $F$ there are effects in $M_n$ converging to them after weak physical compression.
2. $F\subset\mathcal R$.
3. For all sufficiently large $n$ there are projections $p_n\in M_n$ carrying asymptotically all physical vectors and injective unital star homomorphisms $\pi_n:F\to p_n M_n p_n$ implementing each $x\in F$ in the sense of L78 (1), with $\pi_n(1)=p_n$.

Under these equivalent conditions, for all sufficiently large $n$ one can also choose unital completely positive maps $\Delta_n:F\to M_n$, $\Gamma_n:M_n\to F$ with $\Gamma_n\Delta_n=\operatorname{id}_F$, such that $\Delta_n$ implements every $x$. Thus $\Delta_n\Gamma_n$ is exactly idempotent. The decoder $\Gamma_n$ need not be the physical compression.

**⟨1⟩1.** Condition 1 gives 2, and 3 gives 1.

**Proof.** Use L79.1 for projections and the von Neumann closure in L78.3. Conversely apply $\pi_n$ to the generators, then compress weakly using Gram convergence.

**⟨1⟩2.** Under 2 the diagonal matrix units have orthogonal projection representatives $p_i$ in $M_n$ summing to one. Stage indices are suppressed here and in the next two steps.

> **⟨2⟩1.** A self-adjoint representative $h$ of a projection $e$ can be rounded to $p=1_{[1/2,\infty)}(h)$.
>
> **Proof.** On $VeH$ use $\|(1-p)Ve\xi\|\le2\|(1-h)Ve\xi\|$. On $V(1-e)H$ use $\|pV(1-e)\xi\|\le2\|hV(1-e)\xi\|$. Both bounds vanish on fixed inputs. Thus $p$ implements $e$.
>
> **⟨2⟩2.** The rounding can proceed in the residual corner.
>
> **Proof.** Average each chosen representative with its adjoint and compress by one minus the projections already chosen. The product identity of L78.3 preserves its target since the targets are orthogonal. Apply ⟨2⟩1 there and take the residual itself for the last diagonal.
>
> **⟨2⟩QED.** There are finitely many diagonals over all blocks, so ⟨2⟩2 terminates.

**⟨1⟩3.** For each simple block we can choose representatives $v_i$ of its matrix units $e_{i1}$ with a common initial projection and orthogonal final projections.

> **⟨2⟩1.** Take any representatives of $e_{i1}$ and compress them to $a_i=p_i a_i p_1$ using ⟨1⟩2, with $a_1=p_1$. Put
> $$
>            D=\sum_i(a_i^*a_i-p_1)^2,\qquad
>            q=p_1 1_{[0,1/4]}(D).
> $$
> Then $q$ represents $e_{11}$.
>
> **Proof.** The compressed representatives still implement $e_{i1}$ by L78.3. Hence $D$ represents zero, is positive and commutes with $p_1$. The bound $p_1-q\le4D$ gives $\|(p_1-q)V\xi\|^2\le4\langle V\xi,DV\xi\rangle\to0$.
>
> **⟨2⟩2.** In $qM_nq$, $b_i=qa_i^*a_iq$ lies between $q/2$ and $3q/2$, and $b_i^{-1/2}$ represents $e_{11}$.
>
> **Proof.** Each summand defining $D$ gives $\|(a_i^*a_i-p_1)q\|\le1/2$. This gives the spectral bounds. The products show that $b_i$ represents $e_{11}$. Approximate inverse square root on $[1/2,3/2]$ uniformly by polynomials, with constant term evaluated at the unit $q$. Each polynomial represents its value at one times $e_{11}$. Uniform boundedness of $V$ gives the limit. The corner is nonzero eventually by Gram convergence on a unit vector in $e_{11}H$.
>
> **⟨2⟩QED.** Put $v_i=a_i q b_i^{-1/2}$. These implement $e_{i1}$ with adjoints, satisfy $v_i^*v_i=q$, and have ranges in the mutually orthogonal $p_i$. Each block uses its own $q$.

**⟨1⟩4.** Condition 3 holds.

**Proof.** Send $e_{ij}$ in each block to $v_i v_j^*$. The relations in ⟨1⟩3 and orthogonality across blocks give exact matrix units. Every block survives eventually and the sum of all diagonal images represents one. This sum is $p_n$.

**⟨1⟩5.** The asserted completely positive maps exist.

**Proof.** For a state $\tau$ on $F$ set $\Delta_n(x)=\pi_n(x)+\tau(x)(1-p_n)$. For each block choose a unit vector $\zeta$ in its $qK_n$. Compress an input $y$ to the orthonormal family $(v_i\zeta)_i$ for that block and take the direct sum of these matrices for $\Gamma_n(y)$. Each map is unital and completely positive by compression or positive scalar filling. The matrix-unit action gives $\Gamma_n\Delta_n=\operatorname{id}_F$. The extra term in $\Delta_n$ represents zero by ⟨1⟩4.

**⟨1⟩QED.** Combine ⟨1⟩1–5 and compose the maps. Only the corner multiplication is asserted exact in $M_n$.

**Consequence for increasing finite algebras.** For unital finite-dimensional $F_1\subset F_2\subset\cdots$ generating a von Neumann algebra $A$, $A\subset\mathcal R$ is equivalent to such choices on $F_{r(n)}$ for some $r(n)\to\infty$ implementing every fixed element of the union. One can use the split matrix factors of [L16 §2](net-matrices.md) for a single interval with the indicated split and continuity assumptions.

**⟨1⟩1.** If $A\subset\mathcal R$, choose the index to increase slowly.

**Proof.** For step $r$ test bases of $F_1,\ldots,F_r$ and the first $r$ vectors of a dense list. By L79.2 for $F_r$ choose a threshold beyond which their errors and adjoint errors are below $1/r$. Take the thresholds strictly increasing and use that $r$ until the next threshold. Contractivity and linearity extend convergence to every fixed element on all vectors.

**⟨1⟩QED.** Conversely (1) of L78 holds on the union, and L78.3 gives the closure. No equality of the choices between two regions or successive sizes is implied.

## 3. Why a global high-energy test is too strong

**Inputs.** Let $H_n\ge0$ on $K_n$, $\rho_n=e^{-\beta H_n}/Z_n$, $Z_n=\operatorname{Tr}e^{-\beta H_n}$ for a fixed $\beta>0$, and $\omega_n(X)=\operatorname{Tr}(\rho_n X)$. Write $P_R=1_{[0,R]}(H_n)$, $Q_M=1-P_M$. Let $\Phi_n:B(K_n)\to B(K_n)$ be complex-linear unital positive with $\|\Phi_n^2-\Phi_n\|\le\eta_n\le1/16$, and put $\delta_n=\|\omega_n-\omega_n\circ\Phi_n\|$ on Hermitian contractions. Use the corrected idempotent $P^{\rm alg}_n$ of [N1](https://github.com/tobiasosborne/almost-idempotent-positive-maps/blob/c7aa2f03bfac91c57fc2c7ec6c826e0efca07182/lean/STATEMENTS.md#L51-L74), in particular $\|P^{\rm alg}_n-\Phi_n\|_{\rm sa}\le4\eta_n$. Its Hermitian range is $R_n$.

**Output L79.3.** Put $t=\max(\eta_n,\|\Phi_n(Q_M)\|/9)$. For $t\le1/16$ and a contraction $b\in R_n$,
$$
          \|Q_M b P_R\|^2\le Z_n e^{\beta R}(223t+\delta_n).              \tag{2}
$$
But whenever $c=1-4\eta_n-2\sqrt{\|\Phi_n(Q_M)\|}>0$,
$$
      \|P_M b P_M\|\ge c\|b\|\quad(b\in R_n),\qquad
      \dim_{\mathbb R}R_n\le(\operatorname{rank}P_M)^2
                  \le(Z_n e^{\beta M})^2.                             \tag{3}
$$

**⟨1⟩1.** $\omega_n(b Q_M b)\le223t+\delta_n$ for the contractions in (2).

**Proof.** Invoke [N1, n1-holes ⟨1⟩3](https://github.com/tobiasosborne/almost-idempotent-positive-maps/blob/c7aa2f03bfac91c57fc2c7ec6c826e0efca07182/nodes/n1-holes.tex#L58-L82), also [sandwich_le](https://github.com/tobiasosborne/almost-idempotent-positive-maps/blob/c7aa2f03bfac91c57fc2c7ec6c826e0efca07182/lean/AlmostIdempotent/N1/HoleMultipliers.lean#L257-L272), at the upper bound $t$ with state $\omega_n$ and effect $Q_M$. Its premise is $\|\Phi_n(Q_M)\|\le9t$. The spectral idempotent depends on $\Phi_n$ alone. The bound controls $\omega_n\Phi_n(bQ_Mb)$, and $0\le bQ_Mb\le1$ costs at most $\delta_n$ to remove $\Phi_n$.

**⟨1⟩2.** Equation (2) follows.

**Proof.** Use $\rho_n\ge e^{-\beta R}P_R/Z_n$ against $b Q_M b$. The resulting trace controls the squared Hilbert–Schmidt norm of $Q_M b P_R$, which dominates its squared norm. Apply ⟨1⟩1.

**⟨1⟩3.** $\|\Phi_n(b-P_MbP_M)\|\le 2\sqrt{\|\Phi_n(Q_M)\|}\,\|b\|$.

**Proof.** For each state $\lambda$, apply scalar Cauchy–Schwarz in $\lambda\circ\Phi_n$ to $Q_M b+P_M b Q_M$. Each term costs at most $\sqrt{\|\Phi_n(Q_M)\|}\,\|b\|$. The sum is self-adjoint, so states norm its image.

**⟨1⟩QED.** For $b\in R_n$, $\|b-\Phi_n(b)\|\le4\eta_n\|b\|$. Apply ⟨1⟩3 and contractivity on Hermitians. Compression is then injective for $c>0$, giving the first dimension bound. Each eigenvalue below or at the cutoff contributes at least $e^{-\beta M}$ to the partition function, counted with multiplicity.

**Consequence.** With uniformly bounded $Z_n$, vanishing $\eta_n,\delta_n$ and $\lim_{M\to\infty}\limsup_n\|\Phi_n(Q_M)\|=0$, (2) gives the energy-tail condition of [L60 §2](thermal-probes.md) for these Hermitian contractions. Yet a *single* fixed large $M$ makes (3) apply at all late stages. The range dimensions then stay bounded. This rules out exhausting an infinite-dimensional local algebra by full-sequence weak compression limits from one such family.

**⟨1⟩1.** The dimension bound passes to the space of full-sequence weak compression limits.

**Proof.** If the eventual bound is $d$ and $d+1$ independent Hermitian limits exist, finitely many real and imaginary parts of matrix entries separate their span. A nonzero determinant of order $d+1$ stays nonzero at late stages, contradicting (3).

**⟨1⟩QED.** Apply (2) first at fixed $R,M$ and then let $M\to\infty$. Use ⟨1⟩1 for the second assertion. The bound concerns a linear range. It leaves open generation by products of a few limits, or separate choices on each finite family as in §2.
