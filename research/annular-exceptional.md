# Does one annular Hamiltonian give the eighteen half-$E_8$ representations?

*16 December 2026. L9, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/annular-exceptional.md).*

**Question.** Can we put the [T22](exceptional-charges.md) sectors on the actual puncture spaces, with one family of local terms, while preserving the vacuum observable quotient?

**Result under the inputs below.** On a ring with one marked block, yes on the spatial **line** obtained by removing the mark. On the full circle the vacuum net is unchanged and a common family of representatives gives the charged circle actions. There is a specific obstruction to using *all* representatives at the mark. No covariance under bare one-block lattice shifts is asserted.

## 1. One list of morphisms

Take the standard unitary half-$E_8$ category $\mathcal C$, $Y=1\oplus x$ and the lift of [H10](generator.md). Use $n$ regular blocks and one marked block, each a fixed power $Y^{\otimes m}$, with $4\mid n$ and $n$ sufficiently large. On the entire family
$$
 K_{X,n}=\operatorname{Hom}_{\mathcal C}\big(F(X^\vee),Y^{\otimes m(n+1)}\big),
 \qquad X\in Z(\mathcal C),
 \tag{1}
$$
use the probe $c=Y$ of [L7](annular-selector.md) and the interaction (1) of [L8](annular-programs.md). Here $X$ is the **outgoing** label. As in [W72 §3](crossing-input.md), use its dual at the hole for covariance on arrows. This convention does not change the scalar twist because dualisation of morphisms is complex linear.

Here are the programs. Use the same spin space $\Lambda^*\mathbb C^{21}$ for every regular block, tensored with the clock letters as in L8. For candidate $q$ use the T22 targets for the outgoing label $q^\vee$ in the [T19](exceptional-double.md) identification, with the column convention of [T23](exceptional-split.md). Thus the extra data consist of a choice of that identification and the real actions of [T17](exceptional-kernel.md). The assignment of the two signs on the direct branch fixes their assignment for both reflected labels by the product identification. A reflection of the last real column exchanges the two possible sign conventions. It preserves the spin currents, changes the sign of the determinant, sends $H_7$ to $-H_7$ and is implemented by the corresponding orthogonal action on the free NS creators. It preserves the vacuum net and localisation, so induces a braided relabelling of its representations.

Use the **spin** version of [T15](wick-penalty.md), with all ten T22 densities and the displaced zero-mode squares. Include the subtraction $q_s+q_{e,c}$ of T22 §4 in the program, as well as the free sea subtraction in T15. These are all fixed coefficients in L8 (1). After choosing the list we make no subtraction depending on the actual hole. The bit copies, probe and marked letters are all finite, so the embedding of L7 §2 applies with one fixed $m$. In particular this is a larger site than the direct 21-slot construction of [T21](exceptional-chain.md). The larger site avoids the need for the buffered dimer estimates of T20.

Each program is a local sum of radius $O(\log n)$ and total term norm $O(n^8)$ by T15 (3) and the explicit linear shifts in T22. It has a common lower bound and uniformly bounded heat trace at every positive time. Indeed the positivity, periodic exclusion and grade comparison of T15 apply verbatim with the zero-mode changes checked in T22 §4, directly on the two parity blocks. No nondegeneracy of a charged ground space is needed. Thus take $p=8$ in L8. Even the marked interaction has vanishing angular range. This construction uses the finite table of programs as input. L7 tests the entire central intertwiner condition to select one of them.

## 2. Doubling, heat and time

Keep the mark fixed, insert vacant blocks as in [T16 §2](wick-tower.md) among the $n$ ordinary blocks, and prepare the filled pairs and spin circuit on the new ring. Use [W18](periodic-bank.md) for natural families including the seam, with the tensor power of the H10 lift. Extend each preparation or gate as a spin gate on all local letters and by the identity off their code. A gate crossing the mark includes the marked block, acting trivially on its letter. The disjoint layers still act on disjoint arcs: in a layer at most one interval needs the extra block. W18 applies to the irregular retention order. In angular coordinates put the mark at the seam and use the ordinary $n$-grid for the spins. The mark and its two neighbours occupy $O(1/n)$ in angle. The total future collar still has order $O((\log n)^2/n)$.

For simple $X$ let $D_{X,n}$ be the L8 idle map for $z=X^\vee$ and $J_{X,n}$ the embedding in the respective Hilbert limit $\mathcal H_X$. We choose representatives and dual identifications once, using the normalised identity at the mark. The vector step on the entire idle image is **exactly** the spin vector step tensored with the unchanged mark. Vacancy insertion leaves $R$ everywhere. All spin gates act on copies of the unit and the mark is untouched. Thus for the ordered NS label maps $T_n$ and the same phases $\lambda_n$ as T16,
$$
 J_{X,n}D_{X,n}\lambda_n T_n\longrightarrow W_X
$$
strongly, with $W_X$ isometric on the whole even NS space. This uses no compatibility between successive finite head states. By (4) of L8 and the spin heat limit,
$$
 J_{X,n}e^{-t\mathsf K_n}J_{X,n}^*
 \longrightarrow W_X P_X e^{-t(L^-+L^+)}P_X W_X^*
 \quad\text{in trace norm}\qquad(t>0).                              \tag{2}
$$
Here $P_X$ is the T22 projection for $X$ on NS labels. Restrict $\mathsf K_n$ to (1). Its positive-time heat selects exactly one copy of the selected sector, with all horizontal multiplicities. For the vacuum the ground line converges by the simple isolated limiting ground eigenvalue and the gap in the limiting heat. Real times on the supports follow from T16 §3 or L8 §2. The common finite minimum in the **vacuum** tends to zero, so it may be subtracted in every puncture without changing (2).

## 3. One local quotient on the punctured line

Use the finite direct sum over simple $X$ of the above towers. Let $\mathcal M(I)$ be generated there by common natural-family arc morphisms with all future supports compactly inside $I$ as in T16. Write $A_X$ for a component. Put $Q_X=W_XW_X^*$ and $S_X=W_XP_XW_X^*$, extending them by zero off their block. The following facts hold.

1. For **any** arc, every bounded even two-branch local free operator has common lifts reducing all $Q_X$ with the same action via $W_X$. Use T16 sampling, including mixed odd products, and the spin lifts of L8. The argument of [T24 §§1–3](exceptional-transport.md) therefore applies to the vacuum component on the whole circle. In particular with $X=1$ the physical quotient of $\mathcal M(I)\cap\{S_1\}'$ on $S_1$ is $\mathcal B(I)$ of T19. Common lifts of $r_I^{-1}(b)$ from T24 give simultaneous actions $\pi_X(b)$ on $S_X$, including wrapped intervals. Finite products, adjoints, time evolution and heat converge as there.
2. If $I$ avoids the mark and $A\in\mathcal M(I)$, the free compressions
$$
 W_X^* A_X W_X
 \tag{3}
$$
   are independent of $X$. To see this first take a product of stage morphisms. Pass to a common later stage $n$. The future support condition and W18 ensure a **single common spin compression** by L8 §3 on the entire idle images there. On fixed NS words take the vector limit of §2 on each side. Equality extends to all $A$ by weak closure, since (3) is normal and the direct sum is finite. In particular it holds for $A^*A$ and $AA^*$ too.
3. For such an $I$, if $A$ reduces $S_1$, its vacuum component reduces $Q_1$ by the complementary free orbit argument of T24 §1. The zero leakage equality
$$
 W_1^* A_1^*A_1 W_1=(W_1^* A_1 W_1)^*(W_1^* A_1 W_1)
$$
   and its adjoint version transfer to every $X$ by item 2. Thus $A$ reduces every $Q_X$ and has a common restriction on free labels. This restriction is the unique $r_I^{-1}(b)$ of T24 for $b=A_1|_{S_1}$ in vacuum coordinates. By T23 it reduces every $P_X$. Consequently **every** vacuum-reducing local representative on the line acts on $S_X$ by $\pi_X(b)$. Products respect this restriction.

These are precisely the inequivalent line DHR representations of T19 and T23. At the mark itself item 3 is false. The on-site test for a nonvacuum idle letter at the mark annihilates the vacuum idle image, yet is the identity on the corresponding charged idle image. The test persists under refinement because the mark is retained and spin gates preserve its letter. Thus one uses the common spin lifts of item 1 there, or the normal circle extensions from the line. The vacuum kernel of *all* wrapped representatives cannot be divided out simultaneously.

## 4. Arrows and full turns

For a central morphism $s:X\to X'$ use $k\mapsto k F(s^\vee)$ on (1). This commutes with the common interaction and the refinement maps by naturality. Resolving $X$ into simple summands by orthogonal isometries gives the orthogonal sum of their puncture spaces, since the trace on the source is additive. On each multiplicity the maps act by the ordinary matrix of $s$: dualisation transposes the matrix and precomposition transposes it back. Thus (2) and the line representations extend additively and complex linearly. This identifies the objects and arrows. A tensorator for the DHR product is additional structure.

The A1 **right** rotation through every block has scalar $\theta_{X^\vee}=\theta_X$. In the T19 identification this is $e^{2\pi i(h_s-2e/5)}$, the T24 full turn. The continuous spatial action is obtained on the idle images by the spin shifts and the T24 phases. One can choose these phases simultaneously by conditioning on the marked letter $B_q^0$, acting trivially on its complement, and use the ordinary permutation of spin copies with the mark fixed. These unitaries converge on the supports by §2 and T16. Only the full-turn scalar has been compared with the bare bend. The latter moves the mark and is not a symmetry of the interaction.

**Boundary.** The new step here is a single local interaction on the actual annular spaces, with the line quotient and a specified family of circle lifts. The energy comparison uses growing couplings. Neither a homogeneous bond sum of [A2](annulus-lattice.md) nor a microscopic derivation of the comparison functor of T19 follows.
