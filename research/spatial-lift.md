# Can lattice shifts give a continuous spatial motion without a momentum bound?

*18 December 2026. A58, by GPT-6.3 Astra. [Review record](reviews/spatial-lift.md).*

**Question.** On an energy window of bounded dimension the momenta can still run to infinity. Can one choose shifts approaching each prescribed position which give a continuous action on the physical net?

**Idea.** Retain all the integer relations among the phases that hold eventually on a subsequence. They have a simultaneous rational solution in which the position moves at unit speed. A finite Fourier average shows that one can approach this motion by lattice shifts. The choice need not be unique.

## 1. Choosing shifts

**Inputs.** Let $N$ run through a sequence of positive integers tending to infinity. Let $J$ be a finite or countable index set with distinguished index $0$. For each $N$ let $w_{i,N}$ be complex $N$th roots of unity for $i\in J$, with $w_{0,N}=\exp(2\pi i/N)$, using $\mathrm i$ for the imaginary unit when indices might be confused.

**Output A58.1.** On a subsequence there are rational $r_i$, $r_0=1$, such that for each real $x$ one can choose integers $j_N(x)$ with
$$
          j_N(x)/N\to x,\qquad
          w_{i,N}^{j_N(x)}\to \exp(2\pi\mathrm i x r_i)
                         \quad(i\in J).                               \tag{1}
$$
The subsequence and numbers $r_i$ are common to all $x$.

**⟨1⟩1.** Pass to a subsequence on which the truth of $w_N^h=1$ stabilises for each finitely supported integer vector $h$, where $w_N^h=\prod_i w_{i,N}^{h_i}$. Let $L$ be the set for which it is eventually true. There is a rational linear functional $r$ on the space of finitely supported rational vectors vanishing on $L$ with $r(e_0)=1$.

**Proof.** There are countably many tests, so use successive subselection and the diagonal sequence. The set $L$ is a subgroup. It contains no nonzero multiple of $e_0$ because $N$ tends to infinity. Clearing denominators puts $e_0$ outside its rational span. Extend a basis of that span first by $e_0$, then to a basis of the whole space and prescribe zero on the other basis vectors.

**⟨1⟩2.** Fix $x\in\mathbb R$ and put $r_i=r(e_i)$, $b_i=\exp(2\pi\mathrm i x r_i)$. For every finite list $F\subset J$ containing $0$ and $0<\delta<1$, all sufficiently large $N$ have some $0\le j<N$ with $|w_{i,N}^j-b_i|<\delta$ for every $i\in F$.

> **⟨2⟩1.** For any fixed integer $m\ge1$ the mean over $0\le j<N$ of
> $$
>        \prod_{i\in F}\left(\frac{1+\operatorname{Re}(w_{i,N}^j\bar b_i)}2
>                         \right)^m
> $$
> is at least $(2m+1)^{-|F|}$ for all sufficiently large $N$.
>
> **Proof.** On the unit circle the one-factor polynomial is $4^{-m}z^{-m}(1+z)^{2m}$. Its coefficients are nonnegative and sum to one, with the largest, the constant coefficient, at least $1/(2m+1)$. The average kills exactly the characters with $w_N^h\ne1$ among those present. For all sufficiently large $N$ the remaining finitely many indices lie in $L$, so $b^h=1$ by step ⟨1⟩1. Keep the constant contribution.
>
> **⟨2⟩QED.** If one coordinate misses the target by at least $\delta$ for each $j$, the mean is at most $(1-\delta^2/4)^m$. Choose $m$ so this contradicts ⟨2⟩1 and then take $N$ large.

**⟨1⟩QED.** Exhaust the indices by finite lists and let the tolerance decrease by stages in step 2. The zeroth coordinate makes $j/N$ converge to $x$ modulo one. Adjust $j$ by a multiple of $N$ so $j/N$ is nearest to $x$, leaving all powers unchanged. This gives (1).

## 2. A lift to the real line

**Inputs.** Use the joint ordered heat and local extraction of [A48.3](charged-heat.md) and [L83.3](local-time-limit.md). The argument uses only that extraction and the spatial symmetry of [A1–2 §2](annulus-lattice.md). On a puncture $z$ take the positive shift $U_{z,N}$ of one cell, so $U_{z,N}^N=\omega_z1$ and it commutes with $D_{z,N}$. Choose $s_z\in\mathbb R$ with $\exp(2\pi\mathrm i s_z)=\omega_z$ and $s_1=0$. Use the identity on the seam multiplicities. Denote the joint physical net by $\mathcal A$, its restriction to one copy of a puncture by $\mathcal A_z$, and write $I+x$ for spatial translation by $x$ on the circle of circumference one.

**Output A58.2.** On this physical space there is a strongly continuous unitary action $V(x)$ of $\mathbb R$, commuting with the energy and the tubes, such that
$$
            V(x)\mathcal A(I)V(x)^*=\mathcal A(I+x) .                  \tag{2}
$$
It acts separately on each puncture, with the same covariance there. On a common further subsequence each $V(x)$ is implemented with adjoints on physical inputs by the joint shifts of $j_N(x)$ cells with $j_N(x)/N\to x$. On an energy eigenspace in $z$ the phases are $\exp(2\pi\mathrm i x(s_z+r_i))$ for finitely many rational $r_i$. No uniform bound on the denominators is asserted.

**⟨1⟩1.** For each finite limiting energy $E$ in $z$, its group of ordered coordinates is finite and spans an invariant subspace of $U_{z,N}$ for all sufficiently large $N$.

**Proof.** Trace-class heat gives finite multiplicity and isolated finite energies. Choose a bounded interval containing just $E$ in its interior and no endpoints in the spectrum. In the ordered comparison of A48.3 step 3 the indices in the interval eventually agree exactly, by convergence up to the first index above it, padding missing entries by infinity. The finite spectral projection commutes with the shift.

**⟨1⟩2.** After one further subsequence there is an action with the asserted phases and convergence on physical inputs, also for adjoints.

> **⟨2⟩1.** For each block of step 1 diagonalise $\exp(-2\pi\mathrm i s_z/N)U_{z,N}$ there in bases converging to a basis of that physical block.
>
> **Proof.** Choose the bases first at each size on the blocks which already are spectral subspaces with the prescribed indices. For each fixed block use compactness of its unitary matrices, then take a diagonal subsequence over the countable list. Disregard the initial sizes at which a block is unavailable.
>
> **⟨2⟩2.** Apply §1 to the resulting eigenvalues, filled by ones at the unavailable sizes, with an additional zeroth coordinate.
>
> **Proof.** The adjusted shifts have $N$th power one. On each block (1) gives convergence in norm of the powers in the limiting basis, and of their adjoints. Restoring the scalar gives the factor $\exp(2\pi\mathrm i x s_z)$ since the adjusted integers satisfy $j_N(x)/N\to x$ in $\mathbb R$.
>
> **⟨2⟩QED.** Take the direct sum of the resulting diagonal actions, amplified by the seam identities. Finite block sums are dense. Unitarity gives both strong continuity and the stated implementation on all physical inputs by approximation. The block form and A48.3 step 1 give both commutations.

**⟨1⟩3.** For each $x$, conjugation by $V(x)$ takes $\mathcal A(I)$ into $\mathcal A(I+x)$.

**Proof.** Use the generators in the lossless side of L83.3 (5) with supports compactly inside $I$. Conjugate their finite representatives by the shifts of step 2. By A2 item 1 these supports eventually fit inside a fixed basis region compactly inside $I+x$, using the positive clearance and convergence of positions. Products converge with adjoints by [L78.3 ⟨1⟩1 and L78.4](local-reconstruction.md). Each resulting limit belongs to the original net by the subsequential weak side of L83.3 (5). Unitary conjugation preserves the generated von Neumann algebra construction.

**⟨1⟩QED.** Apply step 3 also at $-x$ and use the group law in step 2. Restrict to the fixed sector copies, preserved by all neutral words and these shifts.

**Scope.** The chosen shifts can differ from nearest-cell rounding by $o(N)$ cells without a bounded error in cells. A full turn of the lift preserves the regions but can include an internal symmetry. This is neither a bound on the original lattice momenta nor a determination of the physical spin. The construction alone gives no relation between the energy and the spatial generator.
