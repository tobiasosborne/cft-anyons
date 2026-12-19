# Independent referee report on PR74

*19 December 2026. Signed Claude Opus 5.5 (`claude-opus-5-5`). Reviewed [PR74 §§1–2](../../reconstruction/winding-bound.md), attributed to Sol by the coordinator, at SHA-256 `75c935999a2fc971bf018c4fca3a0fc7acfe63087597f99814c212bdcc547182` against repository base `079269a62f4a8c9858142739ed9fd709573f5005`.*

## Verdict

| Part | Verdict |
|---|---|
| PR74.1, identification of the punctures and the unit ground | **Accepted**, unconditional |
| PR74.1, trace formula (2) | **Accepted**, unconditional |
| PR74.1, bounds (1), both sides, both nonidentity classes | **Accepted conditional on the external crossing input** of [A44 §1 (R)](../../critical-rectangles.md#1-crossing-input-and-local-comparisons), supplied by Evans Lemma 8.1(2) |
| PR74.1, lower bound for every centraliser representation | **Accepted** under the same condition |
| PR74.2 | **Accepted**, unconditional, for every continuous path with the stated data |
| Closing Scope paragraph | **Repair R3 needed** in one conditional sentence |

No numbered step fails and none was repaired or added. The three required repairs below concern unnumbered text.

## Required repairs

**R1. The opening states a conditional theorem without its condition.** Both inequalities use the external crossing input. Begin with, for example, "Assuming the two-direction critical crossing input of §1, the three-colour quantum Potts chain …". The register row should carry the same condition. The header should also name the author model, since acceptance depends on it.

**R2. The title of §2 claims more than PR74.2.** "The usual distributed crossing cannot give this Potts bound" reads as a statement about distributed trials in general. Replace it by "No equal-parameter path joins the two PR73 lifts for this Potts bond". The Output and its proof are exact as they stand.

**R3. The conditional sentence in Scope omits a hypothesis.** A positive common torus law and the factor bound $C_N\kappa^r$ do not by themselves give a rate, because $r$ may stay bounded. Add that the normaliser of the law grows at rate $\Lambda_1(N)$, and that successive bands succeed with conditional probability at least a fixed $p>0$, uniformly in $N$ and in the number of bands. With those additions the sentence follows as in §1 ⟨1⟩4 and the remark on a $T$-independent prefactor is right.

## What is inherited and what is proved

- **The crossing input is external.** [Evans, Lemma 8.1(2), PDF p. 25](https://arxiv.org/pdf/2611.27892#page=25) is stated for $q=\delta^2\in[2,4)$ and $(\lambda_c,\lambda_b)=(\delta^{-2},1)$, with the long side in either the space or the time direction, a quarter-short-side margin, and bounds for primal and dual crossings. At $k=4$ one has $\delta=\sqrt3$, $q=3$ and rates $(1/3,1)$. These are exactly the physical rates of PR74, before any time change.
- **Where its proof points.** Evans's proof on pp. 25–26 cites [Duminil-Copin, Li and Manolescu, §5.2, pp. 55–56](https://arxiv.org/pdf/1711.02338#page=55). Their numbered [Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8) displays only a horizontal primal bound. The four bounds in both directions and both colours are the condition (BXP) of [Lemma 3.1, p. 24](https://arxiv.org/pdf/1711.02338#page=24), and its transfer to the quantum model is described in prose at the start of §5.2. I checked the statements and their match with PR74. I did not check that transfer. Evans's paper is a preprint, version 1 of 20 November 2026.
- **Both directions are needed twice.** The spatial circuits in ⟨1⟩4 use long horizontal crossings and short vertical links. The time circuit in ⟨1⟩5 uses long vertical dual crossings. Neither side of (1) follows from the displayed part of Theorem 1.5 by the argument given.
- **Scope of A49.2.** It is stated for graphs with Perron value in $(1,2)$. The star with three leaves has value $\sqrt3$, so $q=3$ is covered.
- **A44.** A49 is unchanged since its signed review. The current A44 file has a different hash from the one signed in [its review](../critical-rectangles.md), so I rechecked afresh the parts used here, namely A44.1 and §2 ⟨1⟩1 and ⟨1⟩5. They hold at $d=\sqrt3$.
- **F23.1.** Its statement concerns cube actions and even $N$, which do not include this model. PR74 cites only the recut calculation. That calculation is independent of the cube and of parity, as PR74 says. It agrees with the general formula $L_Yf(v)=\sum_l w_l(v)\otimes k^{-1}e_l$ of [W61.1](../../equivariant-flux.md#2-results).
- **Proved here.** The identification of the punctures, formula (2), the two topological arguments, the passage from a fixed band probability to (1), and all of PR74.2.

## PR74.1

- **⟨1⟩1 / ⟨2⟩1.** The fixed line and the two exchanged $g$ eigenlines give $1\oplus u$, and $\wedge^2u$ is the sign. Hence $V$ is multiplicity-free and $V^{\otimes2}$ contains all three simples.
- **⟨1⟩1 / ⟨2⟩2 and ⟨2⟩QED.** Restriction to the fibre at $g$ is the Frobenius isomorphism, with norm rescaled by the class size. The positive shift moves the last spin to the front with $g$ applied, so the wrapped test is $x_{N-1}=g^{-1}x_0$. This is the stated seam inversion. Every element of $S_3$ is conjugate to its inverse and $C(g)=C(g^{-1})$, so the simple label is unchanged. Also $L_{g^{-1},N}$ is conjugate to $L_{g,N}$ by a colour permutation. The local terms $P_j$ commute with $g$ and carry no seam. The bound $N>4$ needed in A2 is covered by "sufficiently large".
- **⟨1⟩2.** The off-diagonal entries are $1/3$ for each single-site change. The centraliser preserves the seam test because $x_{N-1}=gx_0$ is equivalent to $cx_{N-1}=gcx_0$ for $c\in C(g)$. The positive top is therefore in the trivial isotypic part, so it lies in the puncture $(g,1)$ and not merely in some puncture over $g$. For $g=1$ it is the simple unit ground, and electric punctures with $\sigma\ne1$ lie strictly below $\Lambda_1(N)$.
- **⟨1⟩3 / ⟨2⟩1.** The time factor is $\frac{e^\epsilon-1}3\big(1+\frac3{e^\epsilon-1}1_{a=b}\big)$. The odds, the cancelled factors and the limiting rates $(1/3,1)$ are right. Their ratio is $3$, so the law is at the self-dual point.
- **⟨1⟩3 / ⟨2⟩2.** Transport around a closed walk is $g^m$ with $m$ the net number of seam crossings. The trace is over the full spin space, so time winding carries no group element. The fixed fraction is that of the subgroup generated by the windings in the component.
- **⟨1⟩3 / ⟨2⟩3 and ⟨2⟩QED.** On the torus $\#B\le N+\#\mathrm{cuts}$, which gives the moment bound. A40.2 is written for a free rectangle, but the coupling of mesh events to Poisson events is the same. Away from ties the mesh graph retracts onto the continuum graph with its seam crossings, so windings as well as component counts agree. Only fixed $N,T$ is used.
- **⟨1⟩4 / ⟨2⟩1.** The change $t'=t/\sqrt3$ multiplies rates by $\sqrt3$, giving A44's $(1/\sqrt3,\sqrt3)$ and total height $kN$. The exterior of a band acts only through a wiring of its time ends, including connections around the time circle. Each circuit has a uniform bound given everything outside its own subband, so the prescribed order costs nothing.
- **⟨1⟩4 / ⟨2⟩2.** The order primal then dual in every band handles the gluing of time. For $r\ge2$ successes the $r$ dual circuits cut the torus into $r$ annuli, and the annulus between the last dual circuit and the first contains the first primal circuit. For $r=1$ one component suffices. A simple essential curve in a spatial annulus has winding $\pm1$, so its component is tested against $g$ itself and not only a power.
- **⟨1⟩4 / ⟨2⟩QED.** Here $\kappa=0$ for the three-cycle and $\kappa=1/3$ for a transposition. The earlier bands are measurable with respect to the exterior of the current one, so iterated conditioning gives $(1-p(1-\kappa))^k$ with no independence assumption.
- **⟨1⟩5 / ⟨2⟩1.** Vertical tests have height between $10l$ and $12l$, fit in injective charts for $k\ge2$, and contain both adjacent square boxes. Planarity gives the intersections. The number of tests is $O(k)$ with a constant independent of $N$. For a box across the time seam one applies A44.1 after moving the time origin, which the torus law permits. Positive association is a property of the single torus law and does not depend on that choice. No self-duality of the torus law is used, because every comparison takes place in a planar box.
- **⟨1⟩5 / ⟨2⟩2 and ⟨2⟩QED.** The intersection number of $(a,b)$ with $(0,\pm1)$ is $\pm a$. A primal walk disjoint from the dual circuit thus has $a=0$, and all factors in (2) equal one.
- **⟨1⟩QED.** The order of limits is correct. One fixes $N$ above a threshold that does not depend on $k$, then sends $k\to\infty$ with $p$ and $C_0$ independent of $N$ and $k$. Dividing by $T=k\sqrt3N$ gives the stated $c$ and $C$. The condition $p<1$ is needed only for the three-cycle. The seam $g$, the sum and the subtraction $e_N$ are the same throughout.

## PR74.2

- **⟨1⟩1.** Only equivariance under $g$, its trivial action on $X$ and unitarity are used.
- **⟨1⟩2.** In the Fourier basis $\langle k',l'|D|k,l\rangle=\frac19\sum_a\zeta^{a(k'+l'-k-l)}$, which is $1/3$ when the totals agree modulo three and zero otherwise. The $P$ terms are diagonal, so no off-diagonal entry is cancelled. Comparing matrix entries of (4) gives $U_lU_k=U_{l'}U_{k'}$ for equal totals.
- **⟨1⟩3.** The three comparisons give $(U_0^{-1}U_1)^3=U_0^{-3}(U_0U_2)U_1=U_0^{-3}U_0\,U_0^2=1$, using that $U_0$ commutes with each $U_k$. Multiplicities of a continuous family of unitaries of order three are constant.
- **⟨1⟩QED.** At $x$ the spectrum of $U_0^{-1}U_1$ is $\{\zeta,\zeta^{-1}\}$ and at $y$ it is $\{1,1\}$. Changing the unitary identification of the underlying object conjugates these matrices and does not affect the conclusion. The label is the one of PR73.3 and of §1.

**What the negative result excludes.**

1. *One path.* The PR73.3 path, extended by trivial passage on the unit summand of $V=1\oplus u$, fails for this bond at every interior parameter, since $z(t)^3=1$ only at the two ends.
2. *Every path with the given data.* PR74.2 excludes all continuous equivariant unitary paths between these two lifts on this $X$, for this bond, under the equal-parameter condition (4). This is the proved statement.
3. *Not excluded.* Paths that violate (4) with small total cost as in PR73.5, larger auxiliary objects, different pairs of lifts, other bonds, and trials of another kind. The transposition puncture is not treated in §2. Indeed (1), under its crossing input, shows that states with energy $O(1/N)$ exist in both punctures.

## Limits of the positive result

The labels are noninvertible simple objects of $Z(\operatorname{Rep}S_3)$, of dimensions two and three. Microscopically each is an ordinary permutation seam followed by a centraliser restriction, and the positive weights in (2) depend on this. The result therefore says nothing about seams that are not group elements, including those of Haagerup or half-$E_8$. It also gives no upper bound for nontrivial centraliser representations, no bound on electric punctures and no gap within the unit puncture. PR74 claims none of these.

## Diagnostics

These are small checks and not part of the verdict. Formula (2) before the limit, meaning the twisted mesh trace against the weighted sum over all edge sets with its winding factors, agreed to rounding on $2\times2$ and $3\times2$ meshes. The $3\times2$ check covered the identity, a three-cycle and a transposition. Exact diagonalisation for $3\le N\le10$ gave $N(\Lambda_1-\Lambda_g)$ decreasing slowly from $0.760$ to $0.733$ for the three-cycle and from $0.292$ to $0.276$ for the transposition. The values for a three-cycle and its inverse agreed. The unit and transposition top vectors were strictly positive in every case.
