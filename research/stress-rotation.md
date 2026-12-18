# Does the stress rotation have the lattice spin?

*18 December 2026. R36, by GPT-6.3 Astra. [Review record](reviews/stress-rotation.md).*

**Question.** Even if the energy gives a conformal theory, a rotation could be composed with an internal symmetry and still carry every interval to the right place. Can this happen to the rotations obtained from the uniform lattice?

**Idea.** The possible internal action on a neutral measurement is periodic. If the measurement stays on the same cells while the ring changes length, the period rescales. Two incommensurate periods force the action to vanish. On individual charge spaces a phase could still remain. Fusion forces its generator to add through every channel.

## 1. Comparing the rotations

**Inputs.** Take [R35 §§1–2](stress-charts.md) with **irrational** limiting ratio $x>0$. This includes the open tests of [R33](cup-wave.md) with the same energy unit $\lambda$ on the two sequences. Use [A74.3](charged-angles.md) on both, the cut-line extraction in [A70.2](charged-spectators.md) and [A71](charged-fusion.md), passing to common further subsequences. Continue to measure angles in radians. On the direct sum $G$ of the vacuum components write
$$
          V(t)=V_{\rm A74}(t/(2\pi)),\qquad
          R(t)=U(\tau_t,\tau_{-t}),\qquad D(t)=R(-t)V(t),
$$
where $U$ is the honest Möbius representation of [R34.1](cup-conformal.md) and $\tau_t$ is translation on the lifted ray. Here $D(t)$ denotes the possible discrepancy, not an energy. Prime the target objects.

**Output R36.1.** On the neutral vacuum spaces, $R(t)=V(t)$ and $R'(t)=V'(t)$ for every real $t$. On each present simple component $G_p$,
$$
                     D(t)|_{G_p}=e^{it\kappa_p}1
$$
for a real $\kappa_p$, and likewise at the target.

**⟨1⟩1.** $V(t)$ commutes with $R(s)$ for all $s,t$.

**Proof.** By [A1–2](annulus-lattice.md) shifting by $j$ cells multiplies the conjugated finite energy mode of index $m$ by $e^{-2\pi imj/n}$. By R33.1 and A74.3 this passes to $V(t)E_mV(-t)=e^{-imt}E_m$ on the energy span. Indeed pair the full output convergence of [R32.2](cup-mode-bound.md) with shifted energy inputs, using the bound there on their fixed finite window. The finite inputs for a fixed energy vector stay in such a window, since the finite shifts commute with energy. At $m=1,-1$ the bracket in R33.1 (2) gives invariance of $P_0$. By R33.2 the generator of $R$ is $L^+_0-L^-_0=-P_0$. Each limiting energy block is finite dimensional and invariant under both groups, so the commutation on these blocks gives the assertion.

**⟨1⟩2.** On the neutral algebra $B(J)$ of each $J\Subset I$, where $I$ is the comparison chart of R35, one has
$$
       \phi\big(\operatorname{Ad}D(t)(A)\big)=
           \operatorname{Ad}D'(t/x)\big(\phi(A)\big)
                   \qquad(A\in B(J),\ t\in\mathbb R).                 \tag{1}
$$

> **⟨2⟩1.** For sufficiently small $|t|$ the identity holds for $V$ and separately for $R$.
>
> **Proof.** For $V$ this is [A77.1 (1)](standard-arcs.md). For $R$ take a real smooth test $f$ supported compactly in $I$ equal to one on a neighbourhood of $\overline J$. The local spatial flow $e^{tY(f)}$ of R35 agrees on the two lifted ray intervals of $J$ with the spatial rotation for short times. Thus its adjoint action there agrees by [W36 Lemmas 3–4](dimer-conformal.md), since the difference fixes those intervals pointwise. On the target $f_x$ equals $1/x$ on the corresponding neighbourhood. Use R35.2 (3).
>
> **⟨2⟩QED.** Use ⟨2⟩1 on a slightly larger interval and short times such that the intermediate translate still fits. By R34.2 and A74.3 both motions carry each interval to its translate, hence the discrepancy preserves $B(J)$. It is a group by step 1. Iterate the short-time identity without increasing the interval.

**⟨1⟩3.** $D(t)$ and $D'(t)$ act identically on the neutral vacuum spaces, each being the identity.

**Proof.** The neutral groups have period $2\pi$ by A74.3 and [R31.2](modular-arcs.md) applied in R34.2. Thus (1) and injectivity give the source action on $B(J)$ both periods $2\pi$ and $2\pi x$. The additive group they generate is dense by irrationality. By continuity the action is trivial, hence so is the target action on $B'(J/x)$ by surjectivity. Both groups fix their ground vectors, cyclic for these intervals by [A66.3](arc-cyclicity.md). This gives the operator identities.

**⟨1⟩QED.** On the joint algebras both groups of motions take every time-zero algebra to the same translated algebra by A74.3, [A58.2](spatial-lift.md) and R34.3 step 2. Restriction to the unit component is injective there by R34.3 step 1. Step 3 thus makes $D(t)$ commute with all the time-zero algebras. Use circle irreducibility in [A72.2](charged-simplicity.md) and the continuous character law for $\mathbb R$. Repeat at the target.

## 2. Removing the charged phases

**Inputs.** Keep §1. For each present simple $p$ take a unitary endpoint $U_p:G_1\to G_p$ supported compactly inside a small arc of the cut line, extended by zero as in A71.1. Write $T_{q,v}=K(v)T_q$ for its family on input $q$ resolved by the vertices $v:w\to pq$ of A70.1.

**Output R36.2.** All $\kappa_p$ vanish on both rings. For every present simple the stress spin has the microscopic twist,
$$
            R(2\pi)|_{G_p}=\omega_p1,\qquad
      \operatorname{spec}\big((L^+_0-L^-_0)|_{G_p}\big)
                 \ \subseteq\ s_p+\mathbb Z\quad(e^{2\pi i s_p}=\omega_p).
                                                                         \tag{2}
$$

**⟨1⟩1.** For all sufficiently small $|t|$, the coordinates
$$
             D_w(t)\,T_{q,v}|_{G_q}\,D_q(-t)
$$
extended by zero off the components are again a simultaneously implemented family adding $p$. Here subscripts denote restrictions.

> **⟨2⟩1.** This holds with $V$ in place of $D$.
>
> **Proof.** Translate the common coupon by integers $j_n$ with $2\pi j_n/n\to t$, keeping all supports inside one larger chart of the cut line. On the finite coordinates this is conjugation by the outgoing and incoming shifts, by the bend and extension identity of A70.1 step 3 and naturality of the vertex. No support crosses the cut. A74.3 and boundedness give full convergence with adjoints on the components by the product rule of [L78.3 step 1](local-reconstruction.md). To give zero on the complements, multiply on input and output by compactly supported common neutral representatives of the lifted vacuum projection, as in [A68.2 step 3](charge-support.md). These products are still one coupon by A70.3. All conjugate coordinates converge by A70.1 (1), since its rotated vertices resolve each output.
>
> **⟨2⟩2.** On the translated family, conjugation by $R(-t)$ on the components can be performed by a common local neutral unitary.
>
> **Proof.** Choose the local spatial flow of §1 ⟨2⟩1 with time $-t$ and plateau containing the enlarged supports and their short paths. Its quotient with the global motion on the input side fixes both lifted intervals there. Take an interval slightly smaller inside this plateau still containing all translated supports. The quotient belongs up to scalar to the joint algebra on its exterior by the local implementer argument of W36 Lemma 3 on $G$, using R34.1. Indeed the quotient is supported compactly in each complementary ray interval. The translated endpoints intertwine this joint exterior action by A70.1 step 3 and inner continuity. Thus the quotient cancels, including its scalar phase since the action is joint.
>
> **⟨2⟩QED.** The local neutral unitary of ⟨2⟩2 extends by zero to the other components by multiplying its joint lift by the central projection. Use bounded word representatives on a slightly larger common arc by A68.1 and the representative argument of A70.3 step 1. Multiply with the family of ⟨2⟩1 on both sides, using the adjoint on the input. This again gives simultaneous implementation by A70.3.

**⟨1⟩2.** For any present simples $p,q$ and every simple constituent $w$ of $pq$,
$$
                          \kappa_w=\kappa_p+\kappa_q.
$$

**Proof.** By §1 and step 1 the new unit-input endpoint is $e^{it\kappa_p}U_p$, since $\kappa_1=0$. Uniqueness in A70.2 gives this same factor on all the original coordinates. By §1 the factor on $T_{q,v}$ is $e^{it(\kappa_w-\kappa_q)}$. Each coordinate here is nonzero since $w$ is present and $T_q$ maps onto $G_{pq}$ by A71.1. Compare on an open interval of times.

**⟨1⟩QED.** Every positive tensor power of a present $p$ has a constituent, and step 2 gives the value $k\kappa_p$ on each constituent of $p^k$. There are finitely many labels, so $\kappa_p=0$. Repeat at the target. Equation (2) follows from A74.3 and spectral calculus.

**Scope.** The claim compares rotations on the vacuum components. For the full-sequence tests of R35 §3, any given extraction can be paired with lengths $\lfloor\sqrt 2 n\rfloor$ to meet the irrationality condition. The proof uses local charged operations before a cut and the lattice full turn. It does not assert that every representation of the net comes from a puncture.
