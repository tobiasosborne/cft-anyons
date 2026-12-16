# Which heat and local algebras live on the inductive limit?

*16 December 2026. L25, by GPT-6.3 Astra. [Conditional review by Claude Opus 5.5](reviews/net-gns.md).*

**Question.** Do the microscopic vacua have a limit under the unital maps of [L24](net-carriers.md)? Can one put the full finite spectra, the observable tower and the physical chiral net on the same Hilbert comparison?

**Theorem under the inputs below.** Yes, with a proper physical subspace of the GNS representation. On the full GNS spaces the actual lattice heat converges in trace norm under isometric comparisons which also implement the limiting observable representations. In each sector its support carries that sector of the given net, with exactly the common local algebra on the joint support. There are reducing representatives for every observable there. The image of the heat of an old size under the inductive representation is a different operation, and its later-size sequence actually vanishes on the physical space.

## 1. Compatible maps and states

Use [L22](net-factors.md)–L24. Form the unital inductive limits $\mathfrak A=\varinjlim(\mathfrak A_k,\alpha_k)$ and $\mathcal B=\varinjlim(\mathcal B_k,\beta_k)$. The exact identity L24 (5) gives a unital completely positive contraction $\Xi:\mathfrak A\to\mathcal B$, first on the algebraic union and then by completion. The representations $\Phi_X$ of L22 give maps
$$
                         \Psi_X=\Phi_X\Xi .
$$
For an observable $a$ of stage $k$ write $a_{X,l}=\alpha_{l,k}(a)_{X^\vee}$ when $l>k$. Take $\Lambda_{X,l}$ from [L23](net-purification.md) on the full sector space $H_X$, zero off its cutoff, with values on the microscopic ring $K_{X^\vee,l}$. Then
$$
 \Lambda_{X,l}^*a_{X,l}\Lambda_{X,l}
                   \longrightarrow\Psi_X(a)
                  \quad\text{strongly with adjoints}.                  \tag{1}
$$
Indeed by L24 (4)–(5) its compression between the two comparisons is that of the matrix $\beta_{l,k}\Xi_k(a)$ acting on the group registers. This matrix obeys L23 (3) and its sparse version with limit $\Phi_X\Xi_k(a)$. Equation (1) follows since the cutoffs tend strongly to one. In particular (1) holds on any fixed product formed first in the union. There is no claim of multiplicativity of (1) for nonreducing lifts.

Let $\Omega$ be the vacuum vector. The actual normalised vacuum-sector ground vectors differ up to phase from $\Lambda_{0,l}\Omega$ by $o(1)$ by the heat theorem [L17 §2](net-annulus.md). Thus their pulled-back states converge at every stage to $a\mapsto\langle\Omega,\Psi_0(a)\Omega\rangle$. These limits are exactly compatible. More generally any fixed unit vector $\xi$ of $H_X$ gives the same assertion with the normalised comparison vectors in that sector, or microscopic vectors within $o(1)$ of them. At a degenerate lowest energy the limit of arbitrary ground rays is not specified.

## 2. GNS representation and the local quotient

For each $X$ complete the span of $a\otimes\xi$ with $a\in\mathfrak A,\xi\in H_X$, modulo null vectors, in the positive form
$$
       \langle a\otimes\xi,b\otimes\zeta\rangle
                       =\langle\xi,\Psi_X(a^*b)\zeta\rangle .
$$
Denote this Hilbert space by $\mathcal G_X$, left multiplication by $\sigma_X$, and the isometry $\xi\mapsto1\otimes\xi$ by $J_X$. Then $J_X^*\sigma_X(a)J_X=\Psi_X(a)$. Positivity and the norm bound for left multiplication follow from complete positivity. The space is separable. Write $P_X=J_XJ_X^*$ in this study.

For any stage matrix in $\mathcal B_k$ the representative of L24 §1 has both multiplicative equalities
$$
       \Psi_X(a^*a)=\Psi_X(a)^*\Psi_X(a),\qquad
       \Psi_X(aa^*)=\Psi_X(a)\Psi_X(a)^* .
$$
These follow by reduction of the all-$\sigma_k$ copy at that stage. By expanding norms, $\sigma_X(a)$ reduces $P_X$ and its restriction is the prescribed $\Phi_X$ matrix. These matrices act irreducibly in aggregate on $H_X$ since by L22 they generate the sector's local algebras, and the sector is irreducible. Every nonzero vector is therefore cyclic for this action. It follows that $J_X\xi$ for any unit $\xi\in H_X$ generates $\mathcal G_X$ under $\sigma_X$, first generating $J_X H_X$ and then the defining dense span. This is precisely the GNS space of the indicated state.

For a proper interval $I$ form the local algebra $\mathcal M(I)$ by taking the weak closure in $\sigma=\bigoplus_X\sigma_X$ of observables supported on group windows compactly inside $I$ at any stage. This is an algebra since refinements preserve such windows and any two can be covered in a common stage inside $I$. Compression by $J=\bigoplus_X J_X$ satisfies
$$
 J^*\mathcal M(I)J
  = J^*\big(\mathcal M(I)\cap\{JJ^*\}'\big)J
  = \left\{\bigoplus_X\pi_X(b): b\in\mathcal A(I)\right\}.              \tag{2}
$$
For the upper bound apply $\Xi_k$ to a local observable. It gives a matrix in the same window, since the $\tau_k$ are products of unit-copy inclusions. L22 gives the diagonal action there and weak continuity of compression gives the inclusion. For the reverse inclusion use the reducing representatives just described on the required windows. Restriction of the reducing von Neumann algebra to $JJ^*$ is a normal representation, with weakly closed range. Apply the lower inclusion of L22. Thus every physical element has reducing representatives. It need not have an arbitrary prescribed microscopic representative with this property.

There is a genuine complement. At a single group exchange the reference offset zero of $\sigma_k$ with offset one by a unitary on the two isomorphic unit-copy subobjects, identity elsewhere. Here $R\ge2$. Then $\Xi_k(u)=0$ and $\Xi_k(u^*u)=1$, so $\sigma_X(u)$ takes the entire physical space into its orthogonal complement. In particular the latter is infinite-dimensional.

## 3. Isometries for the actual rings

There exist isometries $V_{X,l}:K_{X^\vee,l}\to\mathcal G_X$ such that
$$
 \begin{split}
 V_{X,l}\Lambda_{X,l}&\longrightarrow J_X\quad\text{strongly},\\
 V_{X,l} a_{X,l} V_{X,l}^*&\longrightarrow\sigma_X(a)
                              \quad\text{strongly with adjoints}
 \end{split}                                                           \tag{3}
$$
for every fixed union observable. No vector-step locality is asserted for these comparison isometries. Locality applies to the actual unital embeddings $\alpha$.

**Proof.** Take a countable dense list of simple tensors from the stage algebras and energy vectors, including identity tensors. The microscopic vectors $a_{X,l}\Lambda_{X,l}\xi$ have Gram matrices tending on every finite list to those of $\sigma_X(a)J_X\xi$, by (1) for $a^*b$. To align a list of length $s$, write its limiting synthesis operator as $U\sqrt{G}$ with $G$ its Gram matrix, extending the polar isometry to all of $\mathbb C^s$ using the infinite-dimensional complement of the finite span. The columns of $U\sqrt{G_l}$ have exactly the finite Gram matrix $G_l$. Sending the microscopic list to them is isometric on its span, even at a rank jump. Extend arbitrarily to an isometry of the finite ring into $\mathcal G_X$. Continuity of the finite square root permits a diagonal choice with list length tending to infinity and errors tending to zero. There is no rank requirement on the limiting list.

The resulting maps send each fixed microscopic comparison vector of that form to its target in norm, by approximation and uniform bounds. This includes products $ab$. On the span of $\sigma_X(b)J_X\zeta$, replace the input by its microscopic image and apply $a_{X,l}b_{X,l}=(ab)_{X,l}$. This proves (3) by density, also for $a^*$. In particular the range projections tend strongly to one.

## 4. Heat and spacetime

For every $t>0$ the **actual** microscopic Hamiltonians $H_{X,l}$ satisfy
$$
       V_{X,l} e^{-tH_{X,l}} V_{X,l}^*
                    \longrightarrow J_X e^{-tD_X}J_X^*
                              \quad\text{in trace norm}.                \tag{4}
$$
Use L17 (1) for the L23 programs, then (3) on finite-rank approximations to the continuum heat. The same proof applies to complex time with positive real part, by the real-time comparison on labels. The right side has support exactly $P_X$ for every $t>0$. It is a semigroup with strong limit $P_X$ at zero from the right. Unitarity at real time is claimed only on that physical space. There, $V_{X,l}e^{iuH_{X,l}}V_{X,l}^*$ and the sampled bare rotations converge strongly on vectors to their respective physical actions. Replace the input $J_X\xi$ by $V_{X,l}\Lambda_{X,l}\xi$ and use the microscopic comparisons. The vacuum ground vectors converge after phases by §1.

Products of fixed union observables and heats with at least one positive time converge in trace norm to the products in (3)–(4) by strong-star convergence and finite-rank approximation. Real times and rotations can also be inserted on the supported vectors, for example between physical reducing operations. Equations (2) and (4) recover the given chiral theory and the common sector representations on the joint physical support. The choice of whose DHR category this is comes from the input equivalence of L17.

**A failed identification.** Taking $\sigma_X(e^{-tH_l})$ for the stage heat viewed as a natural family gives a different answer. In $\tau_l$ there is **no** mark. The no-mark space is invariant, since the terms preserve the number of marks ([L10 §1](mobile-selector.md) and the mark-count sectors of L14 §3). Its energy diverges by the uniform lower bound of [L14 §3](mobile-sweep.md)–[L15 §2](sparse-sweep.md). Hence $\|\Xi_l(e^{-2tH_l})\|\to0$ and $\|\sigma_X(e^{-tH_l})J_X\|\to0$. This fact is consistent with (3), which is only for an observable at a fixed earlier scale. The statement of (4) uses the microscopic Hamiltonian at the observation scale, as in pulled-back correlations with heat inserted there. Replacing it by the inductive representation of an increasing sequence of old heat operators would lose the entire physical theory.

The same caution applies to Heisenberg evolution carried into the limit algebra. For $x\in\mathfrak A_l$ the value $\Psi_X(e^{iuH_l}xe^{-iuH_l})$ depends on $H_l$ only through its no-mark block, since $\Psi_X$ reads stage $l$ through $\tau_l$. That block carries none of the encoded spectrum. So nothing here shows that evolving a fixed observable at stage $l$ and then passing to the limit approaches the physical evolution as $l$ grows. Dynamics enters only at the observation scale, through (4) and the comparisons.
