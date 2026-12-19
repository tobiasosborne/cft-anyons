# Does an escaping energy contribution change the measured speed?

*19 December 2026. PR64, by GPT-6.3 Astra. [Review](../reviews/reconstruction/response-estimates.md).*

A gapped dimer in each cell can leave all four reconstruction tests unchanged and still add a strictly positive term to every nonconstant static inverse-energy response. We compute this term. The same calculation separates a velocity mismatch from an invisible phase. Only the **definitions** in [PR63 §1](velocity-selection.md#1-the-test-without-a-velocity-parameter) are used here.

## 1. Dimers with a nonzero response at diverging energy

**Inputs.** Start with any nontrivial unitary fusion category and the alternating setup of [PR10 (R)](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Let $u,A,B$ be its strand and two heat generators. Assume [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) on the large even rings for the symmetric density of PR10. Take two copies of $u$ as the new strand, recording the copy by $\mathbb C^2$. Use the old cup times the standard real two-component cup. On this multiplicity let $X,Z$ denote the flip and diagonal sign and put $F=X+Z$. Use
$$
          A'=A\otimes1+1\otimes(Z\otimes Z),\qquad
          B'=B\otimes1+1\otimes(F\otimes1+1\otimes F).              \tag{1}
$$
Keep the same symmetric density prescription. On one whole cell label the two multiplicity factors left and right. Put
$$
 G=-Z_L Z_R-F_L-F_R,\qquad g=\min\operatorname{spec}G,\qquad
 d=1-g,\qquad W=\|(F_R-F_L)\psi\|^2
$$
with $\psi$ a normalised ground vector of $G$. For the sign average at harmonic $m$ use $M_{j,m,n}$ of PR63 §1, with primes for (1).

**Output PR64.1.** Equations (1) satisfy (R) and all PR1 tests with the original speed. For every fixed $m\ne0$ and all $n>|m|$ in the schedule,
$$
 M'_{j,m,n}-M_{j,m,n}
      =\frac{n^3\sin^2(\pi m/n)}{(nd)^j} W\qquad(j=1,3,5),           \tag{2}
$$
with $d,W>0$. Thus the added $M_{1,m,n}$ response tends to $\pi^2 Wm^2/d$. The unfiltered squared output norm increases by order $n$, while the combination $A_n$ and the three higher inverse moments in PR63 §1 change by $o(1)$.

**⟨1⟩1.** The finite sign and ring decompositions hold.

> **⟨2⟩1.** The turn in (1) is the tensor of the two turns. In the multiplicity leg, writing $|T\rangle$ for the vector obtained by applying $T$ on the first leg of the two-component cup, the turns of $Z\otimes Z$ and $F\otimes1+1\otimes F$ are
> $$
>        |Z\rangle\langle Z|,\qquad
>        |F\rangle\langle 1|+|1\rangle\langle F| .
> $$
>
> **Proof.** Solve the index identifications in the real cup, or move the second matrix through the cup by transpose as in [A1 (T)](../annulus-lattice.md). Both matrices are real symmetric. The first turn is positive and kills the cup since $\operatorname{Tr}Z=0$, and the second is Hermitian. The turn of an identity is its cup times its adjoint. Apply (R) for $A,B$ in the two sums.
>
> **⟨2⟩2.** In every puncture the new sum is the old sum plus independent copies $G_j$ of $G$. The new common subtraction adds $ng$.
>
> **Proof.** Multiplicity indices are ordinary copies. The [A1–A2](../annulus-lattice.md) shift moves them with their own cells by naturality. Each new across-cell term contributes $-F_R$ in its cell and $-F_L$ in the next. The two half contributions from the internal term give $-Z_LZ_R$ once. Use the resulting tensor product.
>
> **⟨2⟩QED.** The new site contains the old one and generates. Use both substeps for (R) and the spectrum.

**⟨1⟩2.** $G$ has a simple positive ground, and $(F_R-F_L)\psi$ is nonzero at energy one.

**Proof.** The two flips make a sufficiently shifted $-G$ nonnegative and irreducible. The ground vector is swap invariant, say $(a,b,b,c)$ with all entries positive in sign order. The swap-odd line has energy one, whereas $g\le-3$ by the first coordinate trial. A zero difference output requires $a-c=2b$. The eigenvector equations give $g(a-c)=-3a-c$ and $2gb=2b-2a-2c$. Substitution would imply $b=0$.

**⟨1⟩3.** Equation (2) holds.

**Proof.** For $p=2\pi m/n$ the multiplicity contribution to the mode at cell $j$ is
$$
  n e^{ipj}\left(\frac{1+e^{-ip}}2 G_j
                 -\frac{1-e^{-ip}}2 (F_R-F_L)_j\right).
$$
The first sum annihilates the product ground for $n>|m|$. In the second, the excited cells give orthogonal outputs by step 2. They have scaled energy $nd$ and are orthogonal to the old output, which leaves all dimers in their ground. Multiply their squared norm by $(nd)^{-j}$ for inverse power $j$. The opposite harmonic has the same added weight.

**⟨1⟩4.** All PR1 tests hold with the same speed.

> **⟨2⟩1.** If $\Delta>0$ is the dimer gap, all fixed bands eventually have only the old coordinates. The extra log heat is at most $3n e^{-sn\Delta}\le 3/(e s\Delta)$ at positive time $s$.
>
> **Proof.** Apply steps 1–2 and $\log(1+x)\le x$ to the product trace. The joint gap and the bounded generator energies follow.
>
> **⟨2⟩2.** Preparation holds on the full word algebra.
>
> **Proof.** Compress any effect on a segment by the fixed product of the $\psi$'s there. This is a common old word effect by the multiplicity decomposition. Vacuum probabilities are unchanged and each fixed band compression agrees eventually by ⟨2⟩1. Apply [PR2 V2](vacuum.md#2-the-test-on-a-sequence) and [PR3 M2](overlap.md#2-a-test-on-finite-chains) with the smaller-time heat bound.
>
> **⟨2⟩3.** The compressed energy and wave tests hold.
>
> **Proof.** For $K<n\Delta$ the projected modes agree with the old ones, except for a scalar $O(n^2)$ at nonzero multiples of $n$ where $|m|\ge n$. For $K\ge n\Delta$ the full norm is $O(n^2)$. This gives (II). At each fixed nonzero harmonic the extra output in step 3 has norm $O_m(\sqrt n)$ and energy $nd$. Positive heat suppresses it, giving (III).
>
> **⟨2⟩QED.** Use the three substeps.

**⟨1⟩QED.** Steps 1–4 give the assertions. Use $32\cdot9=72\cdot4$ for the cancellation in $A_n$.

## 2. Distinguishing the controls

**Inputs.** Take [PR14 §1 F-A](families.md#1-a-family-on-both-sides-of-loop-value-two) with unscaled coefficients $r_i>0$ (the $v_i$ of PR14, before multiplication by any time unit) and its analytic inputs, in particular [R63.1](../uniform-conformal.md#1-energy-measurements) and its stated hypotheses. Let $u_i=r_i/\lambda_0$, the individual frequencies per harmonic in the PR1 units, and $c=7/10$. For the single hidden phase use [PR15 X1](coexistence.md) under its own assumptions. Use $A_n,F_n,J_n,Q_n$ as defined in PR63 §1.

**Output PR64.2.** With or without the dimers, for the layers $F_n\to0$ and, with $k_i=2cu_i/3$ and $z_i=1/(9u_i^2)$,
$$
  (A_n,J_n,Q_n)\to\sum_i k_i(1,z_i,z_i^2),\qquad
  \lim_n(A_n Q_n-J_n^2)=\sum_{i<j}k_i k_j(z_i-z_j)^2 .              \tag{3}
$$
The static test accepts precisely equal speeds among these layers. For one layer with the added dimers, replacing $A_n$ by $K_{3,n}$ gives a strictly positive limiting determinant despite successful reconstruction. The static test also accepts PR15's vacuum. Its preparation failure persists.

**⟨1⟩1.** For every nonzero harmonic the single-layer squared output measure is asymptotically concentrated at $u_i|m|$ with mass $u_i^2 c (|m|^3-|m|)/12$.

**Proof.** The mass is the norm limit of R63.1 (2), after scaling back by $r_i/\lambda_0$. The heat comparison there bounds the mass outside each neighbourhood by a quantity tending to zero, since the absolute heat multiplier is bounded below there, including near infinity. The inverse moments converge against this mass by the uniform gap of [A48.2](../charged-heat.md#2-two-temperatures-on-the-torus).

**⟨1⟩2.** Before dimers the single layer contributes $cu_i/4$ and $2cu_i/3$ to $K_2,K_3$ and $k_i z_i,k_i z_i^2$ to $J,Q$ in the limit.

**Proof.** Divide the mass of step 1 by the corresponding powers of $u_i|m|$. The first-harmonic mass vanishes. Contributions of distinct layers add by the orthogonal output decomposition of PR14 F-A step 4, valid for every fixed nonzero harmonic.

**⟨1⟩3.** Equation (3) holds and retaining the contact term gives the wrong determinant.

**Proof.** Step 2 gives the limits in (3). Expand the determinant. PR64.1 step 3 only uses the product spectrum and vacuum, so (2) leaves (3) unchanged also for unequal speeds. With one layer, replacing $A_n$ by $K_{3,n}$ increases the limiting determinant by $(9\pi^2W/d) k_1 z_1^2>0$. The actual four tests hold by PR14 with a single rate and PR64.1.

**⟨1⟩QED.** For equal rates the independent-size expression tends to zero, the nonvanishing requirement holds and $\sqrt{J_n/Q_n}/3\to u_i$ by (3). The positive limiting second-harmonic mass of each layer in step 1 forces any passing speed to equal every $u_i$, since the wave errors add in squared norm and dimer outputs vanish after heat. Unequal rates violate even the diagonal choice by step 3. In PR15 all vacuum outputs remain in the original Fibonacci block, on which the density differs by a scalar, by X1 steps 2 and 4. Inverse powers there after subtraction are those of the original layer. Hence the static test passes by steps 1–2, while X1 QED gives the one-cell obstruction. These checks do not infer wave propagation from the new comparison theorem.
