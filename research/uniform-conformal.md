# Do the uniform negative cups give a conformal scaling limit below loop value two?

*18 December 2026. R63, by GPT-6.3 Astra. [Review record](reviews/uniform-conformal.md).*

**Question.** For which resolved inputs can one give the lattice energy and its time unit in advance, and recover the physical local algebras, conformal time and categorical charges together?

**Construction.** Take [G5 §§1–3](alternating.md), in particular a finite unitary rigid spherical 2-category with simple units, standard cups $R,\bar R$ for $u:A\to B$ and its dual, and the compatible trace there. Supply the resolution with $1<d=d_u<2$. Put $Y=u\bar u$ and $\mathcal C=\langle Y\rangle$ in $\operatorname{End}(A)$. If starting with a modular category, the identification with $Z(\mathcal C)$ is additional input. For simple $z\in Z(\mathcal C)$ and $F$ the forgetful functor take
$$
 K_{z,N}=\operatorname{Hom}(Fz,Y^N),\qquad
 L_{z,N}=\sum_{j=1}^N(U_{2j-1}+U_{2j}),\qquad
 H_{z,N}=\lambda_0 N(\Lambda_N-L_{z,N}).
$$
Here $U_{2j-1}=RR^*$ on a cell and $U_{2j}=m^*m$ on neighbouring cells with $m=1_u\otimes\bar R^*\otimes1_{\bar u}$. Use the seam conventions of [A1–A2](annulus-lattice.md) including the last bond, and the common ground subtraction of [A48 §§2–3](charged-heat.md). Use one copy per simple puncture. The time and charge constants are
$$
 d=2\cos\gamma,\qquad \gamma=\frac{\pi}{h+1},\qquad
 \lambda_0=\frac{\gamma}{\pi^2\sin\gamma},\qquad
 c_h=1-\frac6{h(h+1)}.                                                \tag{1}
$$
The integer $h\ge3$ is determined by [A49.1](crossing-source.md). Use the buffered crossing estimate [A44 (R)](critical-rectangles.md) at this $d$, supplied by A49.2 with its cited external lemma. The extra local tests for the *selection* statement of A48.1 are unnecessary when the displayed interaction is taken as the prescription.

## 1. Energy measurements

**Inputs.** Use the construction above. Write $\Omega_N$ for the unit ground, $H_N=H_{1,N}$ and $E_{m,N}$ for the centred energy mode at time unit $\lambda_0$ of [R33 §1](cup-wave.md). Thus the local density is $-U_{2j}-(U_{2j-1}+U_{2j+1})/2$, and the scalar subtraction is added at index zero. Each index below is fixed as $N\to\infty$.

**Output R63.1.** On the entire size sequence, for every integer $m$ and $t>0$,
$$
 \|(e^{-tH_N}-e^{-t|m|})E_{m,N}\Omega_N\|\longrightarrow0,\qquad
 \|E_{m,N}\Omega_N\|^2\longrightarrow\frac{c_h}{12}(|m|^3-|m|).         \tag{2}
$$

**⟨1⟩1.** Both finite norms agree at every sufficiently large size with those on the diagram input at this $d$.

**Proof.** By [A80.1](common-disk.md) the disk of noncrossing pairings reduces each bond on the unit puncture, with the diagram action, same ground line and same $\Lambda_N$. Thus both the energy mode on the ground and its spectral multipliers are in this common disk with identical actions. The diagram graph is the finite path by [A84.2 step 1](height-vacuum.md), with precisely $h$ vertices by its Perron value. All crossing inputs on it use the same $d$.

**⟨1⟩2.** On the diagram input the first assertion of (2) holds.

**Proof.** At scale $N$ take auxiliary rings with $M=N^2$ cells. [R62.2](plane-weight.md) gives the support condition of [R60.1](plane-wave.md) there, along the full sequence. Use R60.1 with $r=1$ to recover the assertion at the original lengths.

**⟨1⟩QED.** On the diagram input apply [R61.3](virasoro-growth.md) to step 2 for the second assertion. Return both norms by step 1. In particular both tests (1) and (3) of R33 hold.

## 2. Physical scaling limit

**Inputs.** Keep §1. Use the joint ordered heat and local extraction of A48.3 and [L83.3](local-time-limit.md). Denote its heat spaces by $H_z^{\rm phys}$ and the limiting generators in the units of (1) by $\lambda_0 D_z$. The time-zero algebras use all inner word measurements of L83.3 (5). Use the orientation of [A75](charged-braiding.md) for exchange on a line obtained by removing a point of the circle.

**Output R63.2.** Every sequence of sizes tending to infinity admits a subsequence with the following conclusions, and each joint heat and local extraction admits the necessary further subselection preserving its spaces and inner algebras.

- The unit time-zero algebras and their physical time translates give a local conformal net on the cylinder, with single-diamond Haag duality. The two ray charges are both $c_h$. The sum of the two rotation generators is $\lambda_0 D_1$ on the whole unit space.
- Each prescribed simple puncture gives an irreducible locally normal positive-energy representation on its whole heat space with time generator $\lambda_0 D_z$. Distinct labels are inequivalent. The stress spatial rotations agree with the microscopic ones, with full turn $\omega_z$ in the convention of [A74](charged-angles.md).
- On the chosen cut line the generated braided category with all bounded intertwiners is equivalent to $Z(\mathcal C)$. Local charge changes from the vacuum are dense in each $H_z^{\rm phys}$ on every proper arc.
- For two sequences with a finite positive limiting size ratio one can take a joint comparison extraction. Its unitaries identify the vacua, the physical nets and time, and the local charge operations with the coordinate correction of [R37](conformal-refinement.md).

**⟨1⟩1.** These joint extractions exist and the vacuum component in each label equals the entire heat space.

**Proof.** Use A48.3 for existence. The global dimension $\mathcal D$ of $\mathcal C$ exceeds one. Indeed every simple summand of $u$ has dimension at least one by the unit in its product with its dual and multiplicativity, so $d<2$ makes $u$ simple. The unit occurs once in $Y$ by rigidity, and $d^2>1$ leaves another summand. Apply [A85.2](vacuum-exhaustion.md) for exhaustion and the arc orbit. The strong and weak descriptions in L83.3 (5) preserve the inner algebras on further subsequences.

**⟨1⟩2.** The conformal net, ray charges, time and charged representation assertions hold.

**Proof.** Take the mode extraction of [R32.2](cup-mode-bound.md). By (2), R33 §§1–3 give the two commuting Virasoro actions with central charge $2(c_h/12)(8-2)=c_h$ each. [R34 §§1–3](cup-conformal.md) gives geometric covariance, the stated duality, generation by the original measurements and time translates, and the representations with the indicated physical energies. Step 1 identifies all the spaces in that result. The further selection for the charged operators is available from [A70.2](charged-spectators.md).

**⟨1⟩3.** The braided category and rotation assertions hold.

**Proof.** Use A85.2 with A70–A75 on the common cut and [A82.2](line-arrows.md) for all bounded intertwiners. To compare rotations pair the chosen lengths $N$ with $\lfloor\sqrt2\,N\rfloor$. Both have (2) in the same units. Pass to the comparison extraction of [R35 §§1–2](stress-charts.md), A74.3 and A70.2. [R36 §§1–2](stress-rotation.md) applies at this irrational ratio and gives equality, including the twists, on every component. All already chosen comparison limits persist under this subselection.

**⟨1⟩QED.** For any fixed pair as in the final assertion take the common extractions of [A81](charged-charts.md), R35 and R37, available by (2). Apply R37.1–2 and step 1. If desired perform step 3 also with an auxiliary irrational ratio for each member. Steps 1–3 give the other assertions.

## 3. Two resolutions

**Inputs.** Use the standard half-$E_8$ resolution $Y=1\oplus x$ and the Fibonacci resolution $u=\tau$ of [A79.2](all-vacuum-labels.md), in the construction of §1.

**Output R63.3.** The half-$E_8$ resolution has $c_h=144/145$ on each ray and carries the eighteen prescribed simples. The Fibonacci resolution has $c_h=7/10$ on each ray and carries the four prescribed simples.

**⟨1⟩1.** The two values of $h$ are $29$ and $4$, respectively.

**Proof.** A79.2 and its QED give $d=2\cos(\pi/30)$ and $d=(1+\sqrt5)/2=2\cos(\pi/5)$, respectively. Apply (1).

**⟨1⟩QED.** Substitute into (1) and use §2 with the label counts in A79.2.

**Scope.** The measurements (2) are full-sequence statements. The net and state comparisons here use extractions. This does not classify representations beyond the generated category, give a canonical identification of unrelated extractions, or address $d=2$ or a resolution with larger loop value. The comparison uses a change of coordinate on the target arc. Identical cells alone need not preserve its vacuum by [A77](standard-arcs.md).
