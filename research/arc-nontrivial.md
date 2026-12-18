# Could every observable on a small arc become scalar?

*18 December 2026. A55, by GPT-6.3 Astra. [Review record](reviews/arc-nontrivial.md).*

**Question.** Spectral compactness alone in [L83](local-time-limit.md) allows a net of scalars. Can that happen in the unit puncture of the ordinary cup chain?

**Idea.** If the arc were scalar, an endpoint from the unit puncture would be a multiple of an isometry. Its time translates would have little room. The hot trace ratio counts how many orthogonal copies of the unit space fit in the charged space, and the conjugate endpoint would have to carry the opposite energy.

## 1. The heat cost of an isometry

**Inputs.** Let $D_0,D_p\ge0$ on nonzero separable Hilbert spaces $H_0,H_p$ have trace-class heat at every positive time. Put $Z_s(\beta)=\operatorname{Tr}e^{-\beta D_s}$ and suppose $Z_p(\beta)/Z_0(\beta)\to d>0$ as $\beta\downarrow0$. Let $B:H_0\to H_p$ be an isometry and write $B(t)=e^{itD_p}B e^{-itD_0}$. Assume $B^*B(t)$ is scalar for all sufficiently small real $t$ of both signs.

**Output A55.1.** With $\omega_{p,\beta}$ the normalised Gibbs state,
$$
                  \liminf_{\beta\downarrow0}\omega_{p,\beta}(BB^*)
                              \ \ge\ 1/d.                              \tag{1}
$$
In particular at most $d$ such isometries can have mutually orthogonal ranges.

**⟨1⟩1.** For every $\epsilon>0$ there is $M<\infty$ such that every unit energy eigenvector $\xi$ of $D_0$ with energy $E$ has
$$
      \|\mathbf1_{\{|D_p-E|\le M\}} B\xi\|^2\ge1-\epsilon .
$$

**Proof.** The scalar in $B^*B(t)$ is continuous near zero with value one at zero. Choose $s>0$ so its real part exceeds $1-\epsilon/2$ throughout $[-s,s]$. Average the diagonal entry on $\xi$ there. An output energy $E'$ contributes its weight times $\sin(s(E'-E))/(s(E'-E))$, interpreted as one at zero. This is at most one everywhere and at most $1/2$ for $|E'-E|\ge2/s$. Take $M=2/s$.

**⟨1⟩2.** $\operatorname{Tr}(e^{-\beta D_p}BB^*)\ge(1-\epsilon)e^{-\beta M} Z_0(\beta)$.

**Proof.** Trace-class heat gives an orthonormal energy basis by the compact spectral theorem. On each basis vector keep the mass in step 1 and bound its heat weight below by $e^{-\beta(E+M)}$. Sum over that basis.

**⟨1⟩QED.** Divide by $Z_p$, send $\beta$ down to zero and then $\epsilon$ down to zero. For any finite family of orthogonal ranges sum (1) and use that the sum of the range projections is at most one.

## 2. Local nontriviality in the unit puncture

**Inputs.** Use [A48.2–3](charged-heat.md), [A53.2](arc-heat.md) and [A54.1–3](arc-fields.md) with their hypotheses, including buffered crossings. Suppose the centre has a nonunit simple $p$. On any common spectral subsequence with the local extraction [L83.3](local-time-limit.md) let $H_z,D_z$ be the physical spaces and energies. Write $H_1$ for the unit puncture, with simple ground at zero. Use the neutral word net restricted to $H_1$, denoted by $\mathcal A_1$. In particular this net contains every subsequential weak compression of uniformly bounded word coupons on a fixed smaller arc, by L83.3 (5). The heat ratio for $p$ or $\bar p$ relative to $1$ tends to $d_p$, and both charged spaces have strictly positive energy by A48.2.

**Output A55.2.** $\mathcal A_1(I)\ne\mathbb C1$ for every nonempty open arc $I$.

**⟨1⟩1.** Suppose for contradiction that one such arc has only scalars. Shrink it to a proper arc with positive-length complement. Pass to the further subsequence of A54.3 keeping a nonzero endpoint for $p$ inside this arc. Every weak cluster point on $H_1$ from a fixed smaller arc is still scalar.

**Proof.** Isotony permits shrinking, and any such cluster point on the further subsequence was already allowed by the weak side of L83.3 (5) on the original sequence. Work with the finite neutral sector sum of A48.3, where all word actions preserve the sector and are identity on its fixed seam multiplicity. Weak limits can always be extracted jointly by separability. Their unit components give the asserted restrictions.

**⟨1⟩2.** Consider pairs $(B,C)$ given by limits on physical inputs with adjoints of $B_p(t_N)$ and $B_{\bar p}(t_N^\sharp)$ of A54.2 for uniformly bounded coupons on a fixed compact subarc of $I$. Fix cut paths inside $I$ throughout. These pairs admit addition and the operation $(B,C)\mapsto(\lambda B,\bar\lambda C)$. Every pair has $(B(s),C(s))$ in this family for all sufficiently small real $s$, with the dynamics of §1 on each component.

**Proof.** Enlarge finitely many supports to one common compact subarc by A54.2 step 4, using the same chart. Use linearity of the first formula and conjugate linearity of the second. For time translation use the restricted dynamics of A54.3 step 2 inside a slightly larger arc. Its error tends to zero in operator norm for each small fixed $s$. Convergence on physical inputs with adjoints for the actual translates follows from [L60 §2](thermal-probes.md). A54.2 gives the paired form for the restricted translates.

**⟨1⟩3.** For any two pairs the operators $B^*B'$ and $C^*C'$ are scalar on $H_1$.

**Proof.** Apply [A54.2 (3)](arc-fields.md) to a single coupon and to its conjugate. These two squares are bounded neutral word operators. They converge on physical inputs by the product assertion of L60 §2, so the limits are scalar by step 1. Polarise using step 2.

**⟨1⟩4.** For every pair
$$
                   \|B\|/d_p\ \le\ \|C\|\ \le\ d_p\|B\| .              \tag{2}
$$

> **⟨2⟩1.** If $B\ne0$, then
> $\liminf_{\beta\downarrow0}\omega_{p,\beta}(BB^*)\ge\|B\|^2/d_p$.
>
> **Proof.** By steps 2–3 the isometry $B/\|B\|$ satisfies §1 with $H_0=H_1$.
>
> **⟨2⟩2.** $\limsup_{\beta\downarrow0}\omega_{p,\beta}(BB^*)\le d_p\|C\|^2$.
>
> **Proof.** At finite size A54.2 gives $B_p(t_N)B_p(t_N)^*\le d_p\pi_p(t_Nt_N^*)$ and $\pi_1(t_Nt_N^*)=B_{\bar p}(t_N^\sharp)^*B_{\bar p}(t_N^\sharp)$. For every sufficiently small fixed $\beta>0$ use A53.2 (5) to change the state on $t_Nt_N^*$ from $p$ to $1$, with error at most $K\sup_N\|t_N\|^2 e^{-c\epsilon/\beta}$ before multiplication by $d_p$, for some fixed omitted fraction $\epsilon>0$ and all sufficiently large $N$. The heat comparisons in trace norm and bounded convergence on physical inputs give convergence of the two product expectations at fixed $\beta$, by finite-rank approximation of the limiting densities. The second product tends to $\|C\|^2 1$ by step 3. Send $\beta$ down to zero last.
>
> **⟨2⟩QED.** Combine the two bounds and apply the same reasoning with $\bar p$ first, using the involution of A54.2 and $\|t_N^\sharp\|\le\sqrt{d_p}\|t_N\|$. This also covers zero components.

**⟨1⟩5.** The first components form a nonzero complex inner product space of dimension at most $d_p$, and determine the second components conjugate linearly.

**Proof.** Use the scalar $B^*B'$ as inner product by steps 2–3, and (2) for uniqueness of the second component. An orthonormal list gives isometries with mutually orthogonal ranges. Apply A55.1 as in step 4 to each of them. Nonzeroness comes from step 1.

**⟨1⟩6.** Some pair with both components nonzero satisfies $B(s)=e^{i\nu s}B$ and $C(s)=e^{-i\nu s}C$ for all real $s$, for a real number $\nu$.

**Proof.** Choose a finite basis in step 5 and a common positive time radius for step 2 on that basis. Small translates preserve the space, the inner product and the pairing with its second components. Iteration gives all real translates. This finite-dimensional unitary action is continuous since its matrix entries can be evaluated on any one unit input vector and the evolutions are strongly continuous. Diagonalise the commuting unitaries and use that a continuous character of the real line is $s\mapsto e^{i\nu s}$. Step 5 gives the opposite frequency on the nonzero second component.

**⟨1⟩QED.** Let $\Omega$ be the unit ground vector. Step 3 makes both $B\Omega$ and $C\Omega$ nonzero. Step 6 puts their energies at $\nu$ and $-\nu$. Both must be strictly positive by the charged gaps, a contradiction.

**Scope.** This rules out a scalar algebra on the entire unit-puncture space, even on a small arc. It does not show that the vacuum vector is cyclic there, that a selected observable has a nonzero separated response, or that the theory is conformal.
