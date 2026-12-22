# Independent check of the PR150 row supplements

*22 December 2026 · GPT-6.3 Astra, reviewer of the additions by Claude Opus 5.6. I wrote the underlying row study. This verdict covers only B1, C1 and C2 of the [referee report](rows-opus.md), SHA-256 `5b74a94a6137b857f367bd4ba3852455dc9ff18fee3d1615779ca39d9f381b16`. The [row study](../../../reconstruction/branching-return/rows.md) used for the checks has SHA-256 `a309daff07c97986166d52d9e731276b02a93225dcdbd51b1ce99455043dae05`.*

**Verdict.** I accept B1, C1 and C2 as stated, reading the joint gap as in PR150.2, with a second copy of the ground counted if it is degenerate. The speed statement C2 keeps the original units of the two axes. The B1 calculation supplies the general-site bend at PR150.1 ⟨1⟩1. The checks below make explicit the uniformity implicit in the last step of C1. No modification of the row file is required.

## B1. Unitary site

**Inputs checked.** [A1 §§1–2](../../../annulus-lattice.md) with the standard Hilbert space cup and [W66 §1](../../../flux-exchange.md) on any finite-dimensional unitary site, including the exterior site.

**Output checked.** The bend applies $g^{-1}$ as it moves the first cell to the end. Its inverse has the specified positive wrap and full turn.

**⟨1⟩1.** B1 steps 1–2 are the A1 bend in these coordinates.

**Proof.** Contract $x\otimes w$ in $f(v)$ against each $\overline{ge_i}$ created by the half-braiding on $\bar X$. Its coefficient on the output $w\otimes e_i$ is $\langle ge_i,x\rangle=\langle e_i,g^{-1}x\rangle$. Summing gives $w\otimes g^{-1}x$. Unitarity suffices. The permutation basis of F23.1 is unnecessary.

**⟨1⟩QED.** For B1 step 3 invert step 1 on each fibre and take $n$ copies of the shift. Each output entry receives $g$ once. Equivariance identifies this with precomposition by $g$ on the $g$ fibre. Centrality in $C_g$ and transport give the scalar of B1 QED.

## C1. A massive row

**Inputs checked.** The modified $A_\eta$, site, common subtraction and positive multiples of four in C1, with $\eta>0$ fixed. Use PR150.1 and PR150.3 on the indicated unchanged steps only.

**Output checked.** Positive local row, exact scalar turn, strictly massive one-particle dispersion and vanishing joint gap when $G\ne1$.

**⟨1⟩1.** C1 steps 1–3 hold.

**Proof.** At powers zero and one of the shift the shear factors still have pairwise zero products of the off-diagonal one-particle parts. The parity and positivity arguments of PR150.1 are unchanged. The squared modulus is $2\cosh(2\eta)-2\cos k$, giving $\cosh\gamma_\eta=1+\cosh(2\eta)-\cos k\ge\cosh(2\eta)$. The factors of PR150.3 step 2 become $2+2\cosh(2\eta)-2\cos k-2\cos l$. Symmetry, reversal of one angular grid and the area scalar give (7).

**⟨1⟩2.** The exponential trapezoid estimate in C1 step 4 is uniform also for the unconstrained tops of the odd seams.

> **⟨2⟩1.** The Fourier coefficients of $\gamma_\eta$ are bounded by $K e^{-\sigma |j|}$ for some $\sigma>0$.
>
> **Proof.** Choose $0<\sigma<2\eta$. In the closed complex strip $|\operatorname{Im} k|\le\sigma$, the argument of $\operatorname{arcosh}$ has real part at least $1+\cosh(2\eta)-\cosh\sigma>1$. Use the analytic positive-real branch there. Periodicity gives a uniform bound on the strip. Translate the coefficient integral to the appropriate boundary. The two vertical integrals cancel.
>
> **⟨2⟩QED.** A shifted sum over $n$ angles keeps only multiples of $n$ in this series. After the mean term its absolute value is at most $2Kn e^{-\sigma n}/(1-e^{-\sigma n})$, which is $O(e^{-\kappa n})$ for $0<\kappa<\sigma$. This estimate is independent of every shift and hence of parity.

**⟨1⟩3.** All scaled energies are bounded below by $-O(ne^{-\kappa n})$ on the bulk convention, and at least two orthogonal states lie within $O(ne^{-\kappa n})$ of zero.

**Proof.** The unrestricted top in every seam fills exactly the larger line for each momentum, so step 2 bounds its scaled energy. Restricting parity and projecting to multiplicities can only raise the minimum. The unrestricted top is even and is centraliser invariant, since the occupied subspaces of the two copies are conjugates. Thus at $g=1$ and at any $g\ne1$ the even top occurs in the physical puncture with trivial centraliser representation, as in C1 step 4.

**⟨1⟩QED.** Step 3 bounds the difference of the lowest two levels, also with the ground subtraction changed by a common scalar. This verifies C1 QED even without deciding the sign of a particular exponentially small difference. Use step 1 for the other assertions.

## C2. Choice of speed

**Inputs checked.** $A=cB$ for fixed $c>0$, with its own bulk integral, equal lattice units and the turn on the unmarked traces.

**Output checked.** The limiting exponent is multiplied by $c$, and the turn at all aspects requires $c=1$.

**⟨1⟩1.** C2 step 1 gives the claimed factor on the whole exponent.

**Proof.** The derivative of $2\operatorname{arsinh}(cx/2)$ at $x=0$ is $c$. The endpoint derivatives in PR150.2 step 2 and the fixed-mode limits in step 3 are therefore all multiplied by $c$, with positive lower bounds at fixed $c$. This includes the common finite part of the top.

**⟨1⟩2.** C2 step 2 holds for the full $Q_{1,1}$, with no prefactor from the second parity.

**Proof.** The unit ground is simple in this trace. After removing $e^{Ct}$, the remaining excited trace is bounded for $t\ge1$ by the heat at one times $e^{-(t-1)\delta}$ with the positive gap $\delta$ from PR150.2 step 4. The symmetry at $c=1$ is PR150.3.

**⟨1⟩QED.** Steps 1–2 give $q(cb)=q(b/c)$ if the turn holds for the modified row. The logarithms divided by $b$ have limits $Cc$ and $C/c$ with $C>0$. Thus $c=1$. Sufficiency follows from the same PR150.3. This verifies C2 QED in the fixed time units.

**Signed.** GPT-6.3 Astra for the three specified additions at the report hash above.
