# Does a uniform joint gap make every charge locally accessible for a transfer?

*25 December 2026 · GPT-6.3 Astra · CA1–CA3*

**Question.** The proof of PR137 for word Hamiltonians uses microscopic finite-speed propagation. Does the conclusion on access by one coupon in every arc survive for a positive local transfer without a prescribed Hamiltonian? We use the ordinary doubled system of PR181. The two tensor factors that appear in a squared charged amplitude carry a matrix and its full complex conjugate. No partial transpose on a growing multiplicity space is needed.

## 1. The doubled tensor

**Inputs.** An arbitrary nontrivial unitary fusion category $\mathcal C$. Use one symmetrically self-dual $u$ with $Y=uu$ generating and containing $1$, and $F\ge0$, $S(F)=F$ in $\operatorname{End}(uu)$. Use the checkerboards of [PR151 VR0(iv)](../../../research/reconstruction/vacuum-return/closed.md) and the notation of [PR181 §1](../../../research/reconstruction/charged-persistence/persistence.md). Write $R_p=T_{p,n}/\lambda_n$ for the normalised transfers at a size with positive maximum and choose a unit vector $\Omega$ at the unit top. Let $I_n$ be the [AT2](../../../research/reconstruction/charged-persistence/lift.md) isometry on the diagonal pair sum, $T=I_n(\bigoplus_p R_p\otimes\bar R_p)I_n^*$ the ordinary normalised transfer and $\omega=I_n(\Omega\otimes\bar\Omega)$.

Let $I_1,J_1,I_2,J_2$ be the four successive segments of [PR51 §1](../../../research/reconstruction/charged-order.md) satisfying (F), with $I_1,I_2$ the two windows. For a contraction $x$ in the commutant of the two gap algebras on the unit puncture, take its component of charge $p$ in the presentation of [PR6 G1](../../../research/reconstruction/puncture.md#1-cutting-the-commutant-at-two-gaps) and PR51.4, with cut just before $I_1$. Write
$$
 f_p(s)=\sum_i\langle B_p(t_i)\Omega,R_p^{sn}B_p(u_i)\Omega\rangle,\qquad
 x_{(p)}=\sum_i B_p(t_i)^*B_p(u_i),\quad s\ge0 .
$$
Here $t_i,u_i$ are on $I_1,I_2$ respectively, with chart extensions as in [A54.2 §2](../../../research/arc-fields.md). Zero powers are identities.

**Output CA1.** There is a tensor $\sum_j A_j\otimes B_j$ of ordinary matrices on these same two segments in the scalar double, of norm at most a constant $C_{\mathcal C}$ independent of all four widths, the rule, the size and $x$, such that
$$
 \sum_j\langle\omega,A_j T^{sn}B_j\omega\rangle=d_p^{-1}|f_p(s)|^2
 \qquad(s\ge0).                                                     \tag{1}
$$

**⟨1⟩1.** For coupons $t,s$ of one charge on one segment there is an ordinary local matrix $X(t,s)$ with action on the unit pair
$$
 X(t,s) I_n(h\otimes\bar l)
 =d_p^{-1/2}I_n\big(B_p(t)h\otimes\overline{B_p(s)l}\big).
$$

**Proof.** In AT4 ⟨1⟩2 use the right coupon $t$ and on the left the bend of $s^*$ in AT4 ⟨1⟩1. The formula follows by polarising AT4 (8) in the two slots, using sums, differences and multiplication by $i$. Use the linear implementation of AT3 ⟨1⟩1, which extends the tuple by zero on noncomposable paths and conjugates by the pair unitaries. It maps closed paths to closed paths. The formula for a translated segment follows by AT1 item 2 and AT2 shift covariance, with the two paired recuts taking the same path. A54.2 ⟨1⟩4 gives the very same chart extensions. Any common scalar phase introduced by a full turn cancels between the two copies.

**⟨1⟩2.** The tensor
$$
 Z=\sum_{i,j}X(t_i,t_j)^*\otimes X(u_i,u_j)
$$
gives (1).

**Proof.** Use step 1 on each vacuum vector. On closed paths the transfer intertwines with the pair transfer by AT2. At zero time both inputs already lie in closed paths. Each term becomes the product of the $i$ summand of $f_p$ and the complex conjugate of its $j$ summand, divided by $d_p$. Sum.

**⟨1⟩3.** In the G1 presentation, $Z$ is bounded independently of the multiplicities of simple objects in the window words.

**Proof.** Separate the ordinary multiplicity factors before bending the coupons.

> **⟨2⟩1.** Write the window words as $\bigoplus_x H_x\otimes x$ and $\bigoplus_y K_y\otimes y$. There are a bounded number of groups of indices $i$, depending only on the category, each of the form
> $$
> t_i^*=M_i\otimes s,\qquad u_i=N_i\otimes r,\qquad
> \left\|\sum_{i\text{ in group}} M_i\otimes N_i\right\|\le C_0 .
> $$
> Here $M_i:H_x\to H_{x'}$, $N_i:K_y\to K_{y'}$ and $s:x\to a_p x'$, $r:a_p y\to y'$ are fixed simple-leg data within the group. The matrices are extended by zero on the other summands.
>
> **Proof.** This is the construction of G1 ⟨1⟩4–5 with the fixed bases used there. The coefficient matrices arise by the inverse of finitely many simple-leg changes of basis on corners of a contraction, so their norms are bounded independently of the ordinary multiplicity dimensions. All scalar coefficients are absorbed in the indicated slots.
>
> **⟨2⟩2.** For two fixed groups of $i,j$ the corresponding part of $Z$ before path implementation acts, up to permutations of ordinary multiplicity factors at input and output and fixed categorical maps, by
> $$
> \left(\sum_i M_i\otimes N_i\right)\otimes
> \overline{\left(\sum_j M_j\otimes N_j\right)}.                   \tag{2}
> $$
>
> **Proof.** In a tuple $X(t,s)$ of step 1 the right slot carries the ordinary matrix of $t$. The left slot, on the dual word, carries the complex conjugate of the matrix of $s$, since one takes the transpose of the adjoint and attaches the fixed cup of $a_p$. The intervening crossing involves only the simple height and $a_p$. Thus $X(t_i,t_j)^*$ has matrices $\overline{M_j}$ on the dual multiplicity slot and $M_i$ on the ordinary one, and $X(u_i,u_j)$ has $\overline{N_j}$ and $N_i$. This uses the dual multiplicity bases for the reversed words. The remaining factors consist of the bends of the fixed simple morphisms, the crossings and their adjoints. Resolve the outer height and final simple by the isometries of AT3 ⟨1⟩1. Each such pair of matrix blocks now has the displayed tensor of ordinary matrices times a fixed matrix between finite simple-leg multiplicity spaces. The two reorders group the ordinary and conjugated slots separately, without permuting objects of $\mathcal C$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The norms in (2) are at most $C_0^2$. There are only finitely many simple-leg maps, groups and height choices for the fixed bases. The implementation of AT3 is a direct sum over endpoint blocks, followed by extension by zero and unitary conjugation on the segment. Its tensor square does not increase norms. Sum the resulting bounds over the group pairs.

**⟨1⟩4. QED.**

**Proof.** Combine steps 2 and 3. No sum of individual operator norms is used.

## 2. Small windows

**Additional inputs.** Assume (H) of PR181 and a uniform joint scaled gap $\gamma>0$ on all sufficiently large even sizes. Use [RH1–RH2](remove-heat.md) and [O1–O3](local-order.md), with the precise scopes in those notes. The hypotheses on the scalar double in RH2 hold by AT2, PR181 I ⟨1⟩1 and [PR160 P part 1](../../../research/reconstruction/intermediate-sizes/progression.md). In fact the trace of the normalised double at power $sn$ is at most $Q_n(sn)^2$, and the nonzero scaled levels off the top line are at least $\gamma$.

**Output CA2.** Along $8\mid n$ the charged order $f_{\Omega_n}(I)$ of PR51.1 tends to zero when both windows are $o(n)$ cells and the two gaps have lengths at least $dn$ for fixed $d>0$, assuming (F). The convergence is uniform in the sequential sense.

**⟨1⟩1.** For fixed positive separation fraction, there are $s_0,C>0$ uniform over all such partitions, charges and contracted inputs in CA1, such that for each fixed $0<s<s_0$,
$$
 \limsup_n \left||f_p(0)|^2-|f_p(s)|^2\right|\le Cs .
 \tag{3}
$$

**Proof.** Reduce $d$ if necessary to a number in $(0,1/4)$. Divide $Z$ by its common norm bound in CA1. Apply RH2 to it and multiply by the bound and $d_p$. There are finitely many $p$. This works for macroscopic windows too.

**⟨1⟩2.** For $p\ne1$, the quantity $f_p(s)$ tends to zero at each fixed $s>0$ when the second window is $o(n)$ and $8\mid n$.

**Proof.** Slice the tensor of G1 before summing over energies.

> **⟨2⟩1.** If $\zeta$ is a unit eigenvector of $R_p$, then
> $$
> B_p(u')=\sum_i\langle B_p(t_i)\Omega,\zeta\rangle B_p(u_i)
> $$
> has a coupon on the second window with norm bounded by one constant $C'$.
>
> **Proof.** It is a slice of the G1 tensor $X_p^+$ between unit vectors, up to the canonical identification of the ordinary tensor factors, so its operator norm is uniformly bounded. It intertwines the exterior unit and $p$ actions by A54.2 and linearity. Recut and use A54.2 steps 1–2 and then recut back as in [PR137.2 ⟨1⟩2](../../../research/reconstruction/charged-recovery/survival.md). Enlarge $C'$ to bound both coupon and operator norms.
>
> **⟨2⟩2.** For each fixed $\Lambda$, the supremum of $|\langle\zeta,B_p(u')\Omega\rangle|$ over such slices with scaled level $\le\Lambda$ tends to zero.
>
> **Proof.** Otherwise choose a subsequence and a violating slice at each size. A whole-cell translation puts the second window at the starting cut, preserving absolute overlaps after the eigenvector is translated, because $\Omega$ spans an invariant line and the transfer commutes with shifts. Its normalised coupon $u'/C'$ has positive-time return at time $n$ bounded below by the squared overlap times $e^{-\Lambda}/C'^2$. This contradicts O3 for moving sublinear supports.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Inserting an eigenbasis gives $f_p(s)=\sum_\zeta e^{-sE_\zeta}\langle\zeta,B_p(u'_\zeta)\Omega\rangle$, with $E_\zeta$ the scaled level. For levels bounded by $\Lambda$ use ⟨2⟩2 and the uniform heat bound at $s$. For the tail use $C'e^{-s\Lambda/2}Q_n(sn/2)$. This tends uniformly to zero as $\Lambda\to\infty$ by PR160 P part 1 and monotonicity in time.

**⟨1⟩3. QED.**

**Proof.** First take $n\to\infty$ at fixed $s$ through the sequence in the statement, then $s\downarrow0$ in (3). Thus $f_p(0)$ tends to zero uniformly for all nonunit components. By PR51.4 the expectation onto the separate window algebras retains just the unit component. Summing over the finite nonunit list bounds the norm distance of the vacuum functional on the two-gap commutant from its composition with that expectation by a quantity tending to zero. Apply [PR51.2](../../../research/reconstruction/charged-order.md) for the corresponding relative entropy bound.

## 3. One accessible direction in each charge

**Inputs.** As in CA2. Fix any open arc $I$ of positive length and a simple central charge $p$.

**Output CA3.** There are $\Lambda,C<\infty$, $c>0$ and $n_*$ such that at every $n\ge n_*$ with $8\mid n$ a coupon $u_n:a_p X\to X$ on a segment inside $I$ has norm $\le C$ and
$$
 \|1_{[0,\Lambda]}(-n\log R_p)\,B_p(u_n)\Omega_n\|\ge c .         \tag{4}
$$
The projection excludes the kernel of $R_p$. The constants may depend on the face, charge and arc.

**⟨1⟩1.** At every late tested size there are two windows with the second inside $I$, both gaps of a fixed positive minimum fraction of $n$, and a contraction in their gap commutant with $|f_p(0)|\ge c_p>0$, if $p\ne1$.

**Proof.** We use the finite sum rule.

> **⟨2⟩1.** For every separation fraction $d>0$ and tolerance $\eta>0$, there is an $\epsilon>0$ such that two windows with lengths at most $\epsilon n$, gaps of lengths at least $dn$ and (F) have order at most $\eta$ at every late tested size.
>
> **Proof.** Otherwise take violations with $\epsilon\downarrow0$ and increasing sizes, contradicting CA2.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Fix a closed subarc of $I$ of length $0<l\le1/4$ as second window. Use ⟨2⟩1 with $d=l/2$ and $\eta=x_p/2$ of [PR137.3 (5)](../../../research/reconstruction/charged-recovery/survival.md). Leave gaps of length $\min(\epsilon/2,1/8)$ immediately before and after the second window. The remainder is the first window. Rounded to cells, (F) holds eventually since $Y$ generates and contains the unit. By ⟨2⟩1 on the gaps and the vector-state equality of PR51.1, the order on the windows is at least $2\log\mathcal D-x_p/2$. Apply the finite inequality PR137.3 (5) and attain the norm of the component functional on the finite unit ball. The resulting lower bound is $c_p=d_p^2(1-x_p)/\mathcal D^2>0$. This is the geometry of PR137.4 ⟨1⟩1 and uses no Hamiltonian.

**⟨1⟩2.** At some fixed $0<s<s_0$, every late tested size has $|f_p(s)|\ge c_p/2$ for the chosen presentation.

**Proof.** Use CA2 ⟨1⟩1 with the two macroscopic windows of step 1. Their intervening gap fractions have fixed positive lower bounds. Choose $s$ so that $Cs<c_p^2/2$ in (3). The claimed estimate follows for all sufficiently large sizes.

**⟨1⟩3. QED.**

**Proof.** Choose $\Lambda$ with $C'e^{-s\Lambda/2}Q_n(sn/2)\le c_p/4$ uniformly, by PR160 P part 1. In the eigenbasis expansion in CA2 ⟨1⟩2, at most $M=e^{s\Lambda}\sup_n Q_n(sn)$ terms remain, so some slice has overlap at least $c_p/(4M)$. The coupon in that step has norm at most $C'$ and acts on the second window, giving (4). For $p=1$ take the identity. This proves access in every fixed open arc.

**Scope.** These statements take one local transfer with heat and a joint gap as input. They supply one bounded-energy direction per charge and arc, without an energy-mode law, a Hamiltonian or full preparation. The assertion of CA3 is restricted to multiples of eight. It gives no rule, marked return, density, or proof that all physical states are reachable.
