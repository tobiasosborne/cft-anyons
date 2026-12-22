# Can a rotation-invariant face be blocked in both directions?

**PR125 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR126](physical.md) tests comparison back to a fixed ancestor, and [PR129](scale.md) treats the actual transfer at a fixed physical time. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Main distinction.** Blocking a square of positive self-dual faces works exactly. A fixed equation for its compression has a great deal of freedom. One can even make every face sufficiently near the ordinary cup face a fixed point by a suitable choice of a single boundary isometry. The missing ingredient is fidelity on the physical cylinder.

There is also a constructive comparison for an actual Hamiltonian. I lead with this because it gives a quantitative target for the choice of boundary maps. It controls one step to a *different*, explicitly compressed density. It leaves open uniform return to the same microscopic interaction. In particular it selects no velocity, stress or charged tower.

## 1. Keeping the low open-block energies

**Inputs.** A nontrivial unitary fusion category in [A1 §§1–2 and A2](../../annulus-lattice.md) conventions. A generating site $Y$ containing the unit, with a symmetric standard cup $r$ and dimension $d>1$. Let $\tau$ be categorical trace divided by the dimension of the word. Use nested cups for powers, adjoint $*$ and linear dual transpose $\vee$. Call a map between these self-dual words real if $\bar W=(W^\vee)^*=W$. This includes the reversal of tensor order. On adjoint-preserving words this bar means the categorical conjugation, without choosing real splitting bases.

Take a fixed nearest-neighbour density $h=h^*=h^\vee\in\operatorname{End}(Y^2)$ with $\tau h=0$ and $\|h\|\le J$. The scalar convention has no effect after ground subtraction. Write
$$
 H_q^o=\sum_{i=1}^{q-1}h_{i,i+1},\qquad a_q=\min\operatorname{spec}H_q^o.
$$
Assume the open-word gain $a_q\le -b q$ eventually with $b>0$. On $n$ sites use the actual ring $H_n$ of [PR1 §1](../principle.md) with all simple punctures $z$ of the centre once on $K_{z,n}=\operatorname{Hom}(Fz,Y^n)$. Assume that its unit minimum $e_n$ is a joint minimum. Write
$$
 D_n=n(H_n-e_n),\qquad Z_n(s)=\operatorname{Tr}e^{-sD_n}.
$$
Only the open gain is needed for §1. The joint minimum enters §2. Both assumptions hold e.g. for the literal symmetric two-site heat bond $T=-h$ up to scalars, with strictly positive uncentred turn as checked in §6 below. More generally the sign of the joint minimum can be supplied by [PR10 T-A](../pressure.md) on its schedule.

**Output S1.** There are $\delta,c>0$ and a rational $0<\alpha<1$, depending only on the fixed data, such that for every sufficiently large $q$ and $l=\lfloor\alpha q\rfloor$ there is a real isometry $W_q:Y^l\to Y^q$. Its range projection $P_q$ commutes with $H_q^o$ and
$$
        P_q\ \ge\ 1_{(-\infty,a_q+\delta q]}(H_q^o).
                                                        \tag{1}
$$
In each simple isotypic summand it contains a lowest copy of energy at most $a_q+C_0$ with $C_0$ independent of $q$. The left side of (1) is a proper compression. The statement works unchanged for $l=\alpha q+O(1)$ with any fixed rounding bound. The gain assumption is automatic unless the ring density is a scalar plus a telescoping endpoint difference.

**⟨1⟩1.** The asserted gain follows for nonexceptional densities.

> **⟨2⟩1.** There is an orthogonal decomposition $h=g+a\otimes 1+1\otimes b_1$ with $a,b_1$ traceless and both partial traces of $g$ zero.
>
> **Proof.** Use the commuting normalised endpoint trace-and-padding projections of [A24 §2 step 2](../../turned-strip.md). Their product is zero on $h$.
>
> **⟨2⟩2.** If $g\ne0$, one has $a_q\le -c_1\lfloor q/2\rfloor$ for fixed $c_1>0$.
>
> **Proof.** Relative to $\tau$ use the product of $1-\eta g$ on disjoint consecutive pairs with an identity on any leftover site. Choose $0<\eta<1/\|g\|$. This is a positive density of mean one by the tensor trace. On each chosen pair the mean of $h$ is $-\eta\tau(g^2)$. Across the pairs the mean is zero by the endpoint traces. Use the variational bound.
>
> **⟨2⟩QED.** For $g=0$ and $a+b_1\ne0$ take the one-site product density with factor $1-\eta(a+b_1)$ for small $\eta>0$. Its mean per bond is $-\eta\tau((a+b_1)^2)$. If also $a+b_1=0$ the ring sum vanishes by A1–A2 and the open sum has bounded norm by telescoping.

**⟨1⟩2.** For small fixed $s>0$ the bound $\tau(e^{-s H_q^o})\le e^{C s^2 q}$ holds.

> **⟨2⟩1.** In any finite direct sum of matrix blocks with positive trace weights, $\tau(e^{A+B})\le\tau(e^A e^B)$ for Hermitian $A,B$.
>
> **Proof.** For positive definite $X,Y$ take a triangularising orthonormal basis for $XY$ in each block. Its eigenvalues are positive by similarity to a positive sandwich. Each diagonal entry to the power $2m$ is bounded by the corresponding diagonal entry of $((XY)^*XY)^m$ by Cauchy–Schwarz and convexity on spectral weights. Summing and cycling gives $\tau((XY)^{2m})\le\tau((X^2Y^2)^m)$. Use $X=e^{A/(2m)},Y=e^{B/(2m)}$, iterate on dyadic $m$ and use the finite-dimensional product limit. The limit follows by telescoping the $O(1/m^2)$ Taylor remainder with bounded products.
>
> **⟨2⟩QED.** Take $A,B$ the alternating disjoint layers multiplied by $-s$. Apply ⟨2⟩1 then trace Cauchy–Schwarz. Within each layer use tensor multiplicativity and $\tau(e^{-2sh})\le 1+C s^2$ by centring and Taylor's formula.

**⟨1⟩3.** For $\delta=b/2$ the right side of (1) has categorical trace at most $d^q e^{-c q}$ for some $c>0$.

**Proof.** Apply step 2 on energies at most $-b q/2$ with $s>0$ so small that $s b/2-C s^2>0$. In particular the ordinary multiplicity in any simple block obeys this same upper bound since the simple weights are at least one.

**⟨1⟩4.** For all large $m$ the multiplicity of each simple in $Y^m$ is at least $c_2 d^m$. Also, the least energy in each simple block of $H_q^o$ is at most $a_q+C_0$.

> **⟨2⟩1.** Choose $r_0$ with every simple in $Y^{r_0}$.
>
> **Proof.** By generation, self-duality and unit padding, all the finitely many necessary exponents can be raised to a common one. For any simples $x,y$, $y$ occurs in $xY^{r_0}$ by taking a summand of $\bar x y$ and bending. Sum over the copies of $x$ in $Y^{m-r_0}$, whose total ordinary multiplicity is at least $d^{m-r_0}/\max_x d_x$. This proves the first assertion.
>
> **⟨2⟩QED.** Extend a lowest copy in $Y^{q-r_0}$ to the required simple using ⟨2⟩1. The missing terms have total norm at most $r_0 J$ and $a_q\ge a_{q-r_0}-r_0 J$ by the same norm estimate. Take $C_0=2r_0 J$.

**⟨1⟩5.** Choose $\alpha$ with $(1-\alpha)\log d<c$. The spectral projection on the right of (1) extends to a bar-invariant commuting projection with exactly the ranks of $Y^l$.

> **⟨2⟩1.** For the ranks in ordinary complex blocks this follows from steps 3–4 and $Y^l\subset Y^q$ by unit padding.
>
> **Proof.** The ratio of the upper bound in step 3 to the lower one in step 4 tends to zero, including any fixed change in rounding.
>
> **⟨2⟩2.** If symmetric words $X,Z$ admit an injective map, they admit a real isometry. The same holds for a bar-stable subobject of $Z$ as target, with complex rank feasibility.
>
> **Proof.** In either Hom space the bar is an antilinear involution by the two zigzags with nested cups. Its real part spans over $\mathbb C$ by splitting a vector into half sum and half difference divided by $i$. In simple blocks, simultaneous nonvanishing of a suitable product of full-column minors is a nonempty polynomial open condition. In a real basis this nonzero polynomial cannot vanish on every real point, by induction in the coordinates. Take such a point $A$ and normalise by $A(A^*A)^{-1/2}$, which respects bar.
>
> **⟨2⟩3.** The target ranks in any self-conjugate block of quaternionic type are even.
>
> **Proof.** By ⟨2⟩2 applied to the inclusion in ⟨2⟩1 they occur in a bar-stable projection. On an invariant full matrix block bar is implemented by an antiunitary $J_0$ with square $+1$ or $-1$. Indeed compose with coordinate conjugation, send a system of matrix units to its image by a unitary obtained from their common column, and use that $J_0^2$ commutes with all matrices. The resulting scalar has modulus one and commutes with $J_0$, hence is real. For square $-1$, each vector and its image form an orthogonal pair and their orthogonal complement is stable. This gives even rank.
>
> **⟨2⟩QED.** The open Hamiltonian is bar-invariant by reflection and $h=h^\vee=h^*$. Fill spectral subspaces in a pair of conjugate blocks together. In a fixed block of square $+1$ use an orthonormal real basis in each eigenspace. In square $-1$ fill orthogonal pairs as in ⟨2⟩3. The starting projection and ending ranks satisfy those parities. The added subspaces may split a degenerate energy.

**⟨1⟩QED.** Use step 5 / ⟨2⟩2 on the resulting projection. Step 4 puts a lowest copy of each simple inside (1) for large $q$. Strict dimension loss follows from $d^l<d^q$. Steps 1–3 supply the energy and rank estimates.

## 2. A whole-space comparison with a charge-preserving detail cost

**Inputs.** Take S1 on an allowed fine ring. Partition it into at least three consecutive blocks $i$, with lengths $q\le q_i\le 2q$ and $q$ large. Put $l_i=\alpha q_i+O(1)$ with S1 rounding, $m=\sum l_i$. Let $V$ be the tensor of the $W_{q_i}$ applied by postcomposition on every puncture. Put
$$
    H'_m=V^* H_n V,\quad e'_m=\min\operatorname{spec} H'_{1,m},
    \quad D'_m=n(H'_m-e'_m),\quad \Delta=n(e'_m-e_n).
$$
The subscript $1$ in $H'_{1,m}$ denotes the unit puncture. This uses the fine energy factor $n$, equivalent to multiplying the unscaled coarse interaction by $n/m$ in the $m$-site convention. For equal blocks use identical maps. An open internal energy becomes a single-block term. A boundary bond becomes a two-block term, also across the seam, by A1–A2. Thus the range is at most two blocks, or $4q$ coarse letters. With unequal blocks the coarse word need not be periodic in one block. With equal blocks the symmetry is translation by one block. It is not assumed to be translation by one letter.

**Output S2.** There are constants $\gamma,c,C>0$ independent of size and of the partition. There is an isometry $U:K_n\to K_m\otimes\mathcal F$ preserving every puncture, with $U V\xi=\xi\otimes 0$. The finite detail space has nonnegative integer number $\mathcal N$, unique zero vector $0$ up to scalars, and multiplicities at $j$ bounded by $\binom{n}{j}d^j$. On the whole fine space,
$$
 U^*\left[(D'_m+\Delta)\otimes 1+\gamma n\,1\otimes\mathcal N\right]U
 \ \le\ (1+C/q^2)D_n+\eta,\qquad
 \eta=Cn^2 e^{-c q},\qquad 0\le\Delta\le\eta .                  \tag{2}
$$
Here and below a scalar added to an operator denotes scalar padding. The first term in the bracket is nonnegative. For $s>0$, $a=1+C/q^2$, and traces restricted to any single puncture or summed over all,
$$
 Z'_m(s)\le e^{s\Delta} Z_n(s),\qquad
 Z_n(s)\le e^{s(\eta-\Delta)/a}Z'_m(s/a)
         \prod_i(1+d^{q_i}e^{-s\gamma n q_i/a}),                  \tag{3}
$$
where $Z'_m(s)=\operatorname{Tr} e^{-sD'_m}$. No prior purity, gap above the ground, heat-growth or preparation input enters these inequalities.

**⟨1⟩1.** A boundary bond $M$ touching one block with open energy $A=H_{q_i}^o$ satisfies
$$
 \|e^{\pm s A} M e^{\mp s A}\|\le C_J
$$
for some fixed $s>0$.

**Proof.** In the $j$th commutator with $A$ there are at most $j$ choices of overlapping bonds for each previous ordered list, beginning with one at the end of the block. Disjoint supports commute by A1–A2. Therefore $\|\operatorname{ad}_A^j M\|\le J(2J)^j j!$. Sum the exponential series for $2Js<1$. The argument uses the unwrapped word at that boundary, so is uniform in the puncture.

**⟨1⟩2.** Put $B=A-a_{q_i}$ and on this block set
$$
 f=(1+\exp[-2s(B-\delta q_i/2)])^{-1/2},\qquad g=(1-f^2)^{1/2}.
$$
Then $\|f^{-1}M f\|,\|f M f^{-1}\|\le C_1$, and $Q_i=1-P_{q_i}\le2 f^2$.

**Proof.** The squared norm uses $f^{-2}=1+\exp[-2s(B-\delta q_i/2)]$. Bound its first summand by $J^2$. For the second, move the exponential through $M$ by step 1 and use $\|\exp[-s(B-\delta q_i/2)] f\|\le1$. Use adjoints for the other bound. The last claim follows from (1) and commutation.

**⟨1⟩3.** The many-block estimate
$$
         \sum_i f_i^2\ \le\ \frac{C_2}{q}(H_n-e_n)+C_2 n e^{-c q}
                                                                  \tag{4}
$$
holds on the joint ring.

> **⟨2⟩1.** Choose an orthonormal isometric decomposition $s_\ell:x_\ell\to Y^{q_i}$ of open eigen-copies, refining $P_{q_i}$. For each simple $x$ choose a lowest copy $u_x$ in $P_{q_i}$ as in S1. The following replacement on observables is unital and positive, including on the ring,
> $$
> \mathcal E_i(X)=gXg+\sum_\ell L_\ell^* X L_\ell,\qquad
>                L_\ell=u_{x_\ell}s_\ell^* f.
> $$
>
> **Proof.** All coupons are endomorphisms of the block. The Kraus squares sum to $g^2+f^2=1$. In particular replacement does not discard the total charge of a block. It acts within every actual puncture. Actions on disjoint blocks commute.
>
> **⟨2⟩2.** There are constants $b_2,c_2,C_3>0$ with
> $$
>      \mathcal E_i(A)-A\le -b_2 q_i f^2+C_3 q_i e^{-c_2 q_i}.
> $$
>
> **Proof.** On an eigen-copy the change is $f^2$ times the difference between the least energy of its charge and its energy. If $B\ge\delta q_i/4$ this is at most $-(\delta q_i/4-C_0) f^2$ by S1. Below that threshold it is nonpositive and $f^2\le e^{-s\delta q_i/2}$.
>
> **⟨2⟩3.** On a boundary bond, $\mathcal E_i(M)-M\le C_4 f^2$.
>
> **Proof.** The Kraus sum using the $L_\ell$ is bounded above by $J f^2$. For $g M g-M=(g-1)M g+M(g-1)$ sandwich by $f^{-1}$ and use $1-g=f^2/(1+g)$ and step 2. This gives a constant norm bound after sandwiching.
>
> **⟨2⟩QED.** Apply the product of the $\mathcal E_i$ to $H_n$. For a boundary shared by two blocks telescope their changes. A change bounded by a multiple of $f_i^2$ keeps that bound under the map on the other block. Sum the internal estimates and two incident boundary estimates per block. The result is at least $e_n$ since $H_n\ge e_n$ and the maps are unital and positive. Absorb the boundary constants into $b_2 q_i/2$ for large $q$ and divide by the common lower scale $q$. This gives (4).

**⟨1⟩4.** There is an isometry $U$ with the asserted detail properties. The observable replacement represented by $U^*(H'_m\otimes1)U$ on $H_n$ is now the product of
$$
    \mathcal K_i(X)=P_i X P_i+
       \sum_{\ell\subset Q_i} (u_{x_\ell}s_\ell^*)^* X
                                             (u_{x_\ell}s_\ell^*),
       \qquad P_i=P_{q_i}.
$$

**Proof.** On a kept block take $W_{q_i}^*$ and a zero flag. On each discarded copy $s_\ell$ use $W_{q_i}^* u_{x_\ell}$ and its own orthogonal flag. These maps are isometries on their indicated domains and together give a local isometry. Assemble them using the tensor order, with the flags denoting ordinary direct sums of identical output words. On a given list of flags the output is a categorical morphism, hence respects the puncture and the seam crossing. Embedding the letters back by $V$ on each list gives the indicated Kraus operators. Give every nonzero flag on block $i$ number $q_i$ and sum numbers. A list with total number $j$ chooses a union of blocks of $j$ sites, in at most $\binom nj$ ways. The number of discarded copies on each is at most $d^{q_i}$, giving the count. One has $U^*(1\otimes\mathcal N)U=\sum_i q_i Q_i$.

**⟨1⟩5.** For large $q$ the internal energy change under $\mathcal K_i$ is at most $-\delta q_i Q_i/2$. For any fixed $\beta>0$ the change on an incident boundary is at most
$$
               (2J+\beta q_i)Q_i + C_\beta q_i^{-1} f_i^2 .
$$

**Proof.** The first bound uses (1) and S1's charge-specific lowest copy. For the second, both terms wholly on the discarded component cost at most $2JQ_i$ in total. The off-diagonal part in absolute quadratic form is bounded by $2\|Q_i\xi\|\|Q_i M P_i \xi\|$ on a vector $\xi$. By step 2, $\|Q_i M P_i f_i^{-1}\|\le\sqrt2 C_1$. Apply scalar Young's inequality to the product with weights $\beta q_i$ and its reciprocal.

**⟨1⟩6.** Inequality (2) holds.

**Proof.** Telescope the boundary changes as in step 3 and choose $\beta=\delta/16$. For sufficiently large $q$ a fixed saving $\gamma q_i Q_i$ remains on each block after paying the two incident costs, for instance $\gamma=\delta/8$. Bound the remaining error by $C q^{-1}\sum f_i^2$ and apply (4). Multiply by $n$ and use step 4. Since $H'_m=V^*H_n V$, its unshifted minimum is at least $e_n$. On a fine unit ground, the left side of (2) is at least $\Delta$, because every flag stays in the unit puncture. This gives both bounds on $\Delta$.

**⟨1⟩QED.** The increasing eigenvalues of $D'_m+\Delta=V^*D_nV$ dominate the corresponding first eigenvalues of $D_n$ by min–max. This gives the first comparison of (3). Use min–max for (2) in the other direction, extending the sum of exponentials to the entire coarse space with flags. The flag partition function is bounded by the displayed product by step 4. This yields the second comparison, also within each puncture.

## 3. Exponentially accurate bands and heats

**Inputs.** S1 and S2, with no bound assumed on $Z_n$. Write $\Pi=VV^*$ on the fine ring, $\Pi_K=1_{[0,K]}(D_n)$. Let $\|\cdot\|_1$ denote ordinary trace norm on the joint ring or in one specified puncture. Allow $q$ to grow. Constants below are independent of $n,q$.

**Output S3.** For constants $c_3,c_4,C>0$, all sufficiently large $q$, and $0\le K\le c_3 n q$,
$$
 \|(1-\Pi)\Pi_K\|\le C n e^{-c_4 q},\qquad
 \|(D'_m V^*-V^*D_n)\Pi_K\|\le C n^3 e^{-c_4 q}.                   \tag{5}
$$
After decreasing $c_4$, if $C n^3 e^{-c_4 q}\le 1/4$, every ordered fine eigenvalue up to $c_3 n q$ in any puncture has a coarse counterpart of the same index within $C n^3 e^{-c_4 q}$, and every coarse eigenvalue obeys the lower bound by the fine one minus $\Delta$. For fixed $s>0$ the joint and individual comparisons satisfy
$$
 \left\|e^{-sD_n}-V e^{-sD'_m}V^*\right\|_1
 \ \le\ C_s n^3 e^{-c_5 q} Z_n(s)
      +C_s\sqrt{Z_n(s)\,d^n e^{-s c_3 n q}}                        \tag{6}
$$
for some $c_5>0$, with $Z_n$ taken on the same labels as the norm. This is a relative estimate for the joint trace since $Z_n\ge1$ there. In a disappearing individual puncture the second term is an absolute estimate. A joint uniform heat bound at $s$ gives absolute convergence at that $s$ for $q\ge A\log n$ with $A$ sufficiently large. Taking $A$ larger gives any fixed inverse-power rate. No uniformity as $s\downarrow0$ is claimed in (6). The finite inequalities (3) work at all $s>0$.

**⟨1⟩1.** Delete the two boundary bonds of a chosen block, writing the remaining operator as $G$ and the deletion as $M=H_n-G$. On any open-block eigen-copy of energy $\lambda$ and simple label $x$, the restriction of $G$ is at least
$$
                 e_n-2J+\lambda-a_{q_i}-C_0 .
$$

**Proof.** $G$ preserves each copy. Replacing it by $u_x$ of S2 step 3 preserves the energy of the complement by the disjoint-support rule and the natural seam crossing. Equivalently compare by the partial isometry $u_xs_\ell^*$ on that block. The replacement decreases its internal energy by at least $\lambda-a_{q_i}-C_0$ and $G\ge e_n-2J$.

**⟨1⟩2.** For some $s_0>0$, $\|e^{s_0 G}e^{-s_0 H_n}\|\le C$ uniformly.

**Proof.** For one deleted bond the number of choices in the $j$th nested commutator with $G$ is at most $j+2$ on each prior list, by contiguity. The bound by a constant times $(2J)^j(j+2)!$ gives a uniform convergent series for $e^{uG}M e^{-uG}$ on $0\le u\le s_0$ small. The derivative of $e^{uG}e^{-u H_n}$ is left multiplication by $-e^{u G}M e^{-u G}$. Integrate the norm inequality, starting at the identity.

**⟨1⟩3.** The estimates (5) hold for $c_3=\delta/2$.

**Proof.** On $Q_i$ the lower bound in step 1 exceeds $e_n+\delta q_i-2J-C_0$. Since $Q_i$ commutes with $G$, insert $e^{-s_0 G}(e^{s_0 G}e^{-s_0 H_n})e^{s_0 H_n}$ between $Q_i$ and $\Pi_K$. Steps 1–2 give $\|Q_i\Pi_K\|\le C e^{-s_0\delta q/2}$. Use $1-\Pi\le\sum_i Q_i$ or telescope their complements. For the second estimate use $D'_m=V^*D_n V-\Delta$ and $\|D_n\|\le2Jn^2$, together with (2).

**⟨1⟩4.** For every unit vector $\xi$ in the band, $\Pi\xi/\|\Pi\xi\|$ exists and its mean $D_n$ differs from that on $\xi$ by at most $u=Cn^3e^{-c_4 q}$ under the stated smallness condition.

**Proof.** The norm distance of the two vectors is at most twice the first bound of (5). Use the norm bound of step 3 and enlarge $C$. Thus $V^*$ acts injectively on the band. Apply min–max to the spans of the first $j$ fine eigenvectors in a puncture and their images. For the other direction use min–max on the compression as in (3). Include $\Delta$ using (2).

**⟨1⟩5.** Let $R=e^{-sD_n/2}$ and $S=V e^{-s(D'_m+\Delta)/2} V^*$. Then
$$
       \operatorname{Tr}(RS)
          \ge (1-C_s u)\bigl[ Z_n(s)-C d^n e^{-s c_3 n q}\bigr]
$$
when $C_s u\le 1$. For larger $C_s u$ one can use the same estimate with the last bracket replaced by the exact low-band trace.

**Proof.** For each fine eigenvector of energy $\lambda\le c_3 n q$ apply scalar Jensen to the spectral measure of the compression in the normalised vector $V^*\xi/\|V^*\xi\|$. By step 4, $\langle\xi,S\xi\rangle\ge\|\Pi\xi\|^2 e^{-s(\lambda+u)/2}$. Multiply by $e^{-s\lambda/2}$ and sum. All omitted terms of $\operatorname{Tr}(RS)$ are nonnegative in this eigenbasis. The ordinary dimension is bounded by $C d^n$ since each $Fz$ is fixed and simple weights are at least one.

**⟨1⟩QED.** By (3), $\|S\|_2^2\le\|R\|_2^2=Z_n(s)$ in ordinary Hilbert–Schmidt norm. Step 5 gives $\|R-S\|_2^2\le 2 C_s u Z_n(s)+2 C d^n e^{-s c_3 n q}$. Use $\|R^2-S^2\|_1\le(\|R\|_2+\|S\|_2)\|R-S\|_2$ by trace Cauchy–Schwarz. Restoring $\Delta$ costs at most $(e^{s\Delta}-1) Z_n(s)$ by (3). Decrease $c_5$ and enlarge $C_s$. This proves (6).

**What survives the compression.** Take identical blocks and a heat bond $T=-h$ up to scalars with $S_Y(T)\ge0$. Use $Z=Y^l$ and $X=Y^q$. The internal heat term after compression is $K=W_q^*(-H_q^o) W_q$. The boundary term $L$ is the compression by $W_q\otimes W_q$ of $T$ on the middle two letters of $XX$. Absorb constant shifts into $K$. Write $S_X$ for [A24 §1](../../turned-strip.md) with the nested cup. All $*$ and $\vee$ here use the physical word.

**Output S3b.** $K=K^\vee=K^*$, $L=L^\vee=L^*$ and $S_Z(L)\ge0$. The compressed sum can be represented in the [PR10 T-A](../pressure.md) reflected form on pairs of $Z$. There is generally a rank loss in the turn.

**⟨1⟩1.** For a map $W:Z\to X$ with $\bar W=W$ and $B\in\operatorname{End}(XX)$,
$$
 S_Z((W\otimes W)^* B (W\otimes W))
              =(W\otimes W)^* S_X(B) (W\otimes W).
                                                               \tag{7}
$$

**Proof.** In A24.1 move one input $W$ and one output $W^*$ across the bending cup and cap by [A1 §1 (T)](../../annulus-lattice.md). They become $W^\vee=W^*$ and $(W^*)^\vee=W$. The two stationary maps retain their original order. This uses no interchange of adjacent objects.

**⟨1⟩2.** The asserted symmetries and influence of the turn hold.

**Proof.** Reflection reverses the internal sum and preserves the middle bond. Use S1 reality and (7). By the padding formula A24.1 the middle turn before compression is $d^{q-1} J_1 S_Y(T)J_1^*$ with $J_1$ the nested isometry of that formula. Hence after compression it is positive with categorical support dimension at most $d^2$, whereas $d_{ZZ}=d^{2l}$. For $l>1$ it cannot be strictly positive.

**⟨1⟩3.** Let $A$ be $L$ centred at both endpoints. There is a self-adjoint $D=D^\vee$ on $Z$ such that the same total sum uses $A$ on one matching and $B=A+D\otimes1+1\otimes D$ on the other.

**Proof.** The trace-and-padding decomposition of S1 step 1 gives $L=A+cI+w\otimes 1+1\otimes w^\vee$ with $w=w^*$ and $c$ real. Use $D=K+cI+w+w^\vee$. The two matching sums of $A$ cover every link and the matching carrying $D$ covers each site once, including at the seam.

**⟨1⟩QED.** By A24.1, $S_Z(A)=(1-p_0)S_Z(L)(1-p_0)$ for the cup projection $p_0$. It is positive and kills the cup. $S_Z(B)$ is Hermitian by $B=B^\vee=B^*$ and [PR20 §1 step 4](../cut-bonds.md). This is (R) of PR10. The statement concerns the finite algebraic reflection condition for the compressed interaction. PR10's size limits require a *fixed* interaction on its prescribed schedule.

**Scope and remaining obstruction.** In [PR95 §1](../refinement-energy.md) notation (2) gives the form of the $p=1$ comparison with error $C/q^2+\eta$, since $\Delta\ge0$. For $q=\lceil A\log n\rceil$ with large $A$ it is summable along any geometric predecessor chain by comparison with $\sum_{j\ge1}j^{-2}$. For $q\asymp n^\theta$, $0<\theta<1$, it has the power form there. In either case the angular widths $O(q/n)$ are summable on such chains. The new density can have norm of order $q$ and depends on $q$ through its blocks. Replacing the next step's compression by a fresh copy of the original density is an extra intertwining requirement. Even if $m/n$ is held exactly constant, that replacement has not been justified by S1–S3. Those estimates compare two real quantum dynamics on one step without assuming a CFT or a good sector spectrum. They do not iterate a uniform PR95 hypothesis.

## 4. The square recursion and its actual cylinder

**Inputs.** Let $Y,r,d$ be as in §1. Fix $F=F^*>0$ in every simple block of $\operatorname{End}(YY)$ and $S_Y(F)=F$. The label of a puncture always uses the forgetful functor of PR1, which is unrelated to the letter used here for the face. Use [A24 §1](../../turned-strip.md) for bends and [A97 §2 step 2](../../square-detector.md) for the lattice with centres on $(i,j)$, $i+j$ even, nearest edges $(\pm1,1)$. Choose the parity origin to start on odd bonds. A face is a two-input, two-output gate on the horizontal cut through its diamond. All labels on reversed strands use the actual dual. Assume $W:Z\to X=Y^q$ is a real isometry for a symmetric word $Z$ with its chosen standard cup. No braiding or central lift of $Y$ is used.

On a segment of $2q$ fine letters put $L_k$ equal to the product of $F$ on the disjoint bonds with left endpoints
$$
     q-k,\ q-k+2,\ldots,q+k,\qquad 0\le k\le q-1 .
$$
Define
$$
 D_q=L_{q-1}^{1/2} L_{q-2}\cdots L_0,\qquad
 B_q(F)=D_q^*D_q,\qquad
 R_{q,W}(F)=(W\otimes W)^* B_q(F)(W\otimes W).                  \tag{8}
$$
In this section $D_q$ denotes a half of a diamond, not the scaled Hamiltonian of §1. Use (8) without normalisation when comparing partition functions. For iteration divide the output e.g. by its largest eigenvalue, recording the factor for each coarse face. If $Z=Y$ this is a closed map on the strict invariant cone with the same $W$ at every step.

**Output S4.** Formula (8) is the connected $q$ by $q$ square of $q^2$ microscopic gates, cut at the two lower and two upper sides. It preserves positive definiteness and exact quarter turns on all channels. In particular
$$
    B_2(F)=F_{23}(F_{12}F_{34})F_{23}.
$$
If the extreme eigenvalues of $F$ are $0<a\le b$, then
$$
 a^{q^2}1\le B_q(F),R_{q,W}(F)\le b^{q^2}1 .
$$
With $W=1_X$, tiling the coarse checkerboard is exact in every puncture, with $q$ fine periods per coarse period. With truncation it inserts $WW^*$ along *jagged* cuts, as specified below. The operator between successive straight central cuts has an exact positive two-step product and a precise relation to the coarse positive transfer.

**⟨1⟩1.** The centres in (8) form a square in the lattice of the two slanting edge directions.

**Proof.** The bottom corner has one gate. At slant distance $k$ upward the width increases by one gate through $q$ gates, then decreases in reverse order. Equivalently a centre with slant coordinates $0\le u,v<q$ has bond coordinate $q+u-v$ and time coordinate $u+v-(q-1)$. This gives the layers of $D_q^*D_q$, with $q(q-1)+q=q^2$ vertices. Adjacent layers share exactly the incident strand edges, padded by identities on the waiting exterior legs. The two incoming strings of $q$ letters each run along the two lower slanting sides in their planar order. The middle horizontal layer meets all $2q$ letters.

**⟨1⟩2.** $S_X(B_q(F))=B_q(F)$, $S_Z(R_{q,W}(F))=R_{q,W}(F)$ and the bounds hold.

**Proof.** A rightward turn carries the square of step 1 to itself, acting by $S_Y$ at every vertex. On an entire side the cap is nested, so that reversing the order is exactly the dual of $Y^q$. This is the local disk equality of [A52 §1 step 1](../../turned-ring.md) with the cuts at corners, or follows by cancelling the internal caps against cups edge by edge in A24.1. Use (7) for compression. In $D_q$ multiply the bounds on the largest and smallest singular values of all factors, counting the central square roots with weight one half. Square them for $B_q$ and compress by an isometry.

**⟨1⟩3.** On $2Nq$ fine letters let $D_A,D_B$ be products of $D_q$ on the two alternating matchings of pairs of $X$ letters. For $D_A$ use the first $2q$ fine letters as one pair. Put $C_i=D_i^*D_i$ for $i=A,B$. Then, on the fine ring in every puncture,
$$
      D_A D_B^*D_B D_A^* = T^q,\qquad
      T=A^{1/2} B A^{1/2},                                         \tag{9}
$$
where $A,B$ are the two disjoint fine layers, $A$ on odd bonds. For even $q$, $D_B D_A^*=T^{q/2}$.

> **⟨2⟩1.** $D_B D_A^*$ is the propagation from the flat centre of one row of diamonds to the flat centre of the next. At each intermediate time it contains one full fine matching.
>
> **Proof.** At time $1\le j<q$ from the first centre the remaining layer of the first matching uses offsets between $-(q-1-j)$ and $q-1-j$ in steps of two from each centre. The incoming layer of the next matching uses offsets between $-(j-1)$ and $j-1$ in steps of two from its centres, displaced by $q$. These two lists interlace by adjoining their endpoints at a spacing of two, with no gaps or overlaps. The factors meeting this time level can be grouped together since the $A$-diamond and $B$-diamond regions meet on the slant sides. More explicitly a $B$ layer at time $j$ and an $A$ layer at any time $j'>j$ have nearest bond centres at distance at least $q-(j-1)-(q-1-j')=2+j'-j$. Their gates commute, including by A1 at a wrapped bond.
>
> **⟨2⟩QED.** The two outer layers are matching square roots. The second matches the first for even $q$ and has the opposite parity for odd $q$. The reverse half is the adjoint, so the two half layers at the joining centre make a full layer. Counting gives (9). The right-to-left product order uses the actual chronological order.

**⟨1⟩4.** Let $J$ be the tensor of the $2N$ copies of $W$ into the slanted boundary word. Put $P=JJ^*$, $X_i=D_i J$, $C'_i=X_i^*X_i=J^* C_i J$. Then the positive two-step transfer between flat $A$ centres is
$$
 T_P=(D_B P D_A^*)^*(D_B P D_A^*)=X_A C'_B X_A^* .
$$
It is the isometric image of $(C'_A)^{1/2} C'_B(C'_A)^{1/2}$ under $X_A(C'_A)^{-1/2}$, annihilating the orthogonal complement.

**Proof.** On each matching $C'_i$ is exactly the disjoint product of the compressed faces in (8) by functoriality and the A1 crossing rule. Multiplication gives the formulas. Strictness of $C'_A$ follows from step 2. Thus for cylinders with free ends the correct boundary operators are $X_A(C'_A)^{-1/2}$ and its adjoint in the symmetric positive convention. For powers $m\ge1$ the same isometry intertwines the powers. Only between $D_B$ and $D_A^*$, or at the reverse crossing, is it the raw projection $P$.

**⟨1⟩QED.** For $P=1$ use (9), so no time rescaling other than $q$ periods is hidden. In general step 4 gives all positive-time traces. Rotating a torus of the coarse faces exchanges its periods by step 2 and [A52.1](../../turned-ring.md), just as for A97. On an open strip the insertions on the corresponding boundaries in step 4 must also be carried along. This proves the claimed geometry and the two positive readings.

**Scope of positivity.** Here reflection positivity uses positive transfer across the stated cuts, with reflection of the coupons by adjoint. For any compatible bottom insertion $Z_0$ and its reflected insertion the reflected form is positive since it is $Z_0^* C Z_0$ with $C$ the positive gate or symmetric transfer of the corresponding reading. This works over the matrix blocks of all punctures whenever the transfer is on a cylinder. It is not a claim of entrywise positivity in a path basis. Taking positive semidefinite faces in place of strict ones gives the same positive products by continuity. If a normalisation vanishes the iteration there is undefined. In the polar formula of step 4 one uses the inverse on the support, with zero elsewhere. For example $F$ the projection onto the two-vacancy word and $W$ orthogonal to the all-vacancy side give zero output if such an embedding is chosen. The norm-one closed cone is compact in finite dimension, but the normalised map need not extend to it. Even on the strict cone the bound on the condition number after one step is only $\kappa(F)^{q^2}$.

## 5. Every face near the ordinary cup face can be a fixed point

**Inputs.** Use $Y$ of §1, $U=rr^*$, $F_0=1+U$, $E=\{X=X^*\in\operatorname{End}(YY):SX=X\}$. Here $S=S_Y$ and $\Pi_4=(1+S+S^2+S^3)/4$. Use the unnormalised trace Hilbert norms, with real part for real vector spaces. A bend is isometric for these norms by the trace definition and the zigzags, as in [PR79 §1 step 1](../twist-determinant.md). On four-leg words $S$ is unitary, $S^2(X)=X^\vee$ and $S(X)^*=S^{-1}(X^*)$ by the same trace closure and PR20 §1 step 4. Thus $\Pi_4$ is the orthogonal turn average. Take the symmetric isometry
$$
 W_0=\frac{r\otimes1+1\otimes r}{\sqrt{2(d+1)}}:Y\longrightarrow Y^3 .
$$

**Output S5.** For all $F$ in an open neighbourhood of $F_0$ in $E$ there is a real isometry $W(F):Y\to Y^3$, with $W(F_0)=W_0$, depending real-analytically on $F$, and a positive scalar $\lambda(F)$ such that
$$
                  R_{3,W(F)}(F)=\lambda(F) F .                      \tag{10}
$$
One can keep this same $W(F)$ at every iteration from that ray. All these faces may be taken to satisfy $F>0$ and $S(\log F)>0$. The fixed point condition therefore allows genuine departures from the cup algebra. This is a local surjectivity statement for *choosing the isometry*, without any assertion of attraction for a prescribed $W$.

**⟨1⟩1.** $W_0$ is a real isometry and (10) holds at $F_0$.

**Proof.** The two cup placements have squared norm $d$ as maps and cross inner product $1$ by the zigzags. They are exchanged by bar. Expanding (8) at $W_0,F_0$ gives only noncrossing pairings of four exterior legs, hence a linear combination of $1,U$. They are independent since $d>1$, and the turn exchanges them. By S4 the result is strictly positive and the coefficients equal.

**⟨1⟩2.** Define the bend $b(X)=(1\otimes X)(r\otimes1)$, with values in $\operatorname{Hom}(Y,Y^3)$. Let $p$ be the projection on $Y^3$ onto the joint kernels of $r^*\otimes1$ and $1\otimes r^*$. For $X\in E$, $b(X)$ is real, $\bar p=p$ and
$$
                       p b(X)=0\quad\Longleftrightarrow\quad X\in\mathbb R F_0 .
                                                                    \tag{11}
$$

> **⟨2⟩1.** For $SX=X$ one has $b(X)=(X\otimes1)(1\otimes r)$.
>
> **Proof.** Unbend the rightmost output of $b(X)$ by the final cap of A24.1. The result is $S(X)$. Undo that bend. Since $\bar X=X$ for $X\in E$, bar exchanges the two readings of $b(X)$. Bar also exchanges the two kernels and fixes $p$.
>
> **⟨2⟩2.** $p b(X)=0$ implies $b(X)=r\otimes a+b_1\otimes r$ for some $a,b_1\in\operatorname{End}(Y)$.
>
> **Proof.** The span of the ranges of the two cup placements is the complement of the joint kernel. Their Gram matrix is $\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\otimes 1_Y$ and is invertible. This gives the factorisation.
>
> **⟨2⟩3.** In this factorisation $a,b_1$ are equal scalars.
>
> **Proof.** By ⟨2⟩1 and the zigzags the two inverse readings give
> $$
> \begin{split}
> X&=(r^*\otimes1_{YY})(1\otimes b(X))
>      =1\otimes a+r\,r^*(1\otimes b_1),\\
> X&=(1_{YY}\otimes r^*)(b(X)\otimes1)
>      =b_1\otimes1+r\,r^*(a\otimes1) .
> \end{split}
> $$
> Thus $L=1\otimes a-b_1\otimes1$ has range in $rr^*/d$. For the traceless parts $a',b_1'$ and scalar difference $s=\tau a-\tau b_1$, its squared trace Hilbert norm is $d^2|s|^2+d(\|a'\|_2^2+\|b_1'\|_2^2)$. The squared norm after left projection by $rr^*/d$ is at most $|s|^2+2(\|a'\|_2^2+\|b_1'\|_2^2)/d$ by applying $L^*$ to $r/\sqrt d$, using the cup trace and trace invariance of transpose. Since $d\ge2$ by the nontrivial generating summand and the unit, equality forces $s=a'=b_1'=0$.
>
> **⟨2⟩QED.** The first reading of ⟨2⟩3 gives a scalar multiple of $1+U$, real by Hermiticity. Conversely $b(1+U)=r\otimes1+1\otimes r$ by a zigzag, so $p$ kills it.

**⟨1⟩3.** For any real $T:Y\to Y^3$ with $pT=T$, the derivative at $W_0$ of $R_{3,W}(F_0)$ along $T$ is
$$
                 c_0\,\Pi_4(b^{-1} T),\qquad c_0>0
                                                                  \tag{12}
$$
where $c_0$ is independent of $T$.

> **⟨2⟩1.** In the term varying the lower left side, every surviving pairing connects the three fine legs of $T$ to the three other coarse external legs, in the unique noncrossing order.
>
> **Proof.** Expand all copies of $1+U$ and the three remaining copies of $W_0$ or $W_0^*$. A pairing between two legs of the consecutive triple must pair two neighbours, since an arch enclosing only the middle leg would leave it unpaired. Either neighbouring cap kills $T$. After removal of closed loops only the claimed pairing remains. Unbending gives $b^{-1}T$ or a cyclic turn of it according to the starting corner. The order is planar throughout.
>
> **⟨2⟩2.** Its coefficient is strictly positive.
>
> **Proof.** Each loop has value $d$ and the cup placements have positive coefficients. In the six-letter expression choose $U$ on just the bottom gate at bond 3, with identities everywhere else. On the lower right choose a through leg at 4 and cup at 5,6. On the upper left use through leg 1 and cap at 2,3. On the upper right use through leg 4 and cap at 5,6. The third input of the triple meets the lower right, the first reaches the upper left, and the second reaches the upper right through the cap at 2,3 and the upper bend of $U$. The spare pair closes into a loop.
>
> **⟨2⟩QED.** Varying the other three sides rotates the same single insertion by (7), with the adjoint supplied when an input becomes an output since $\bar T=T$. More explicitly pulling a varied leg through a cup gives $T^\vee=T^*$. Sum the four rotations. This gives (12). The variation is tangent to the isometries since $W_0^*T=0$.

**⟨1⟩4.** Let $E_0=E\cap F_0^\perp$. Vary $W$ by
$$
 W(X)=(W_0+p b(X))\,\bigl(1+b(X)^*p b(X)\bigr)^{-1/2},
                         \qquad X\in E_0 .
$$
The derivative of the compressed face followed by orthogonal projection to $E_0$ is an isomorphism at $X=0$, $F=F_0$.

**Proof.** These are real isometries with the variation in step 3. Pairing (12) with $X$ gives $c_0\|p b(X)\|_2^2$ by the isometry of bending and orthogonality of the turn average. This is strictly positive for nonzero $X\in E_0$ by (11). The finite-dimensional endomorphism is invertible.

**⟨1⟩5.** The analytic equation in $(X,\lambda)$ given by (10) has a unique small solution for $F$ near $F_0$, in the chart of step 4.

**Proof.** Its derivative in $X,\lambda$ maps onto $E$ by step 4 and the scalar column $-F_0$. For clarity, the local analytic inversion used here and in §7 follows by taking real coordinates and complexifying the convergent power series. In the unknowns $x$ write the equation as $G(x,y)=0$ and use the iteration $x\mapsto x-(\partial_x G(x_0,y_0))^{-1}G(x,y)$. In a small closed ball about the base solution the derivative in $x$ has norm below $1/2$ by continuity, and the centre moves by less than half the radius for parameters close enough. The iterates from the centre converge uniformly by the geometric series and give a unique solution. On a smaller polydisk analyticity follows by the power series from the Cauchy integral on its boundary, passing the uniform limit under the integrals. Reality follows by uniqueness. The inverse square root in the chart has the convergent binomial series there.

**⟨1⟩QED.** Steps 1–5 give (10). At $F_0$ one has $\log F_0=(\log(1+d)/d)U$ with strictly positive turn by A24.1. Both strict inequalities persist on some neighbourhood by continuity in the finite-dimensional algebras.

**A branching check.** Suppose $Y=1\oplus A$ with no unit in $A$, $r=i+R$, $i$ the marked pair of vacancies and $R$ a symmetric cup on $A$. Let $x,y,a$ be nonunit simple summands with a specified isometric inclusion $a\to xy$. Denote the two orthogonal placements in $YY$ by $l:a\to1a$ and $f:a\to xy$. A branch exists in the fixed set of S5 with $f^*(\log F)l\ne0$. All vacancy hops and the vacuum pair conversion can be present as well.

**⟨1⟩1.** $Z=f l^*$ has exactly one vacant external slot. The four turns move it to four different positions and kill the unit block.

**Proof.** This is the refined projection rule of [PR61 §1 step 2](../interaction-seed.md). In every orientation one of the two sides is a vacancy and a nonunit simple. Thus $f^*\Pi_4(Z)l=1_a/4$.

**⟨1⟩2.** Some Hermitian $X\in E$ killing $r$ has $f^* X l\ne0$, and one may add all vacancy hops.

**Proof.** At least one of $\Pi_4(Z+Z^*)$ and $\Pi_4(i_{\mathbb C}(Z-Z^*))$, with $i_{\mathbb C}^2=-1$, works by complex linearity. The hopping operator moving $1A$ to $A1$ by the identity of $A$ turns into its adjoint by the vacancy zigzags, and the reverse turn is its original orientation. Add its Hermitian sum, disjoint in slot support. For any finite list of specified nonzero entries, a real linear combination can avoid their proper linear kernels by the polynomial argument of S1 step 5.

**⟨1⟩QED.** Take $F=F_0+\epsilon X$. Since $UX=XU=0$, $\log F=\log F_0+\epsilon X+O(\epsilon^2)$. The first term contains the vacuum conversion and the specified new entries are nonzero for small positive $\epsilon$. Apply S5. This covers the full splitting space, without a real-gauge restriction. Hops and the chosen one-to-two entries lie outside $\operatorname{span}(1,U)$. Presence of an entry alone gives no extensive energetic gain.

## 6. Which boundary losses cannot vanish?

**Inputs for S6a.** In S4 take an untruncated ring of $2Nq$ fine sites, $N$ even and $N\ge4$, $q=2p$ even. Write $\kappa=b/a$ for the condition number of the fixed fine face. Use the actual positive row $T$ of (9) in the *unit* puncture.

**Output S6a.** For any placement of a full $q$-letter block starting on an odd bond of the first matching there is a normalised top vector $\Omega$ of $T$, independent of the test on that block, with
$$
          \langle\Omega,E\Omega\rangle
                \ge \kappa^{-6q^2}\tau_{Y^q}(E)
              \qquad(0\le E\in\operatorname{End}(Y^q)).              \tag{13}
$$
In case of a simple unit top it holds on its unique line. In other cases the tested placement can affect the choice of vector. This is a quantitative faithfulness estimate on the **flat physical cut**.

**⟨1⟩1.** There is a nonzero positive matrix $X_0$ on $N$ bundles of $q$ letters representing a top eigenvector of $C_B C_A$ on the unit ring. The matrix of a corresponding top vector of $T$ is $D X_0 D^*$ where $D$ is the product of $D_q$ on the $A$ pairs in the right half.

> **⟨2⟩1.** Place the first bundle at the tested block by translating the fine origin by an even displacement. Vectorise the unit space across the two cuts bisecting the $B$-matching gates, as in [PR103 §1 steps 1–2](../branching-turn.md).
>
> **Proof.** Since $N$ is even, $C_A$ acts by congruence with the right-half $A$ product. For $C_B$ the open pairs again act by congruence. Each of the two remaining cut gates $M=B_q(F)$ acts by a positive map. At the left end this is
> $$
>        X\longmapsto J^*(S_{Y^q}(M)\otimes X)J,\qquad
>        J=1_{Y^q}\otimes R_{Y^q}\otimes1_{\text{remaining bundles}},
> $$
> with the symmetric nested cup $R_{Y^q}$. The other end has the reversed formula. These are precisely the cut identities of PR103, valid for one gate without requiring the three spectral tests there. Positivity uses S4. The product thus preserves the matrix positive cone. $D_A$ acts by $X\mapsto D X D^*$ because $\overline{D_q}=D_q$ by the symmetric layers, including the central square roots.
>
> **⟨2⟩QED.** The product $C_B C_A$ is similar via $D_A$ to $T^q$ by (9), so divided by its top and raised to integer powers it converges to a nonzero idempotent. That idempotent preserves the positive cone and cannot kill it since the cone spans. Take $X_0$ in its positive image. The positive definite $T$ and $T^q$ have the same top space.

**⟨1⟩2.** For a nonzero positive $C$ on all but the first bundle,
$$
             a^{q^2}(1\otimes C)\le X_0\le b^{q^2}(1\otimes C).
                                                                    \tag{14}
$$

**Proof.** Apply the left end cut gate of $C_B$ last in the eigenmatrix equation of step 1. Its input is positive by that step. By S4 its turned matrix is between $a^{q^2}1$ and $b^{q^2}1$. Substituting identity into the cut formula takes a partial trace on the first bundle followed by identity padding. Divide by the positive eigenvalue to obtain $C$.

**⟨1⟩3.** For even $q=2p$ the map $D_q$ factors as
$$
                D_q=(L\otimes R)M_0,\qquad
                M_0=1_{Y^p}\otimes B_p(F)\otimes1_{Y^p}.
                                                                    \tag{15}
$$
Here $L,R$ act separately on the two full bundles, $M_0>0$ and $\kappa(L\otimes R)\kappa(M_0)\le\kappa^{q^2}$. Condition numbers of non-Hermitian factors refer to singular values.

**Proof.** In the slant coordinates of S4 step 1 the lower triangle comprises $u+v\le2p-1$, with square roots on the equality line. Take first the entire square $0\le u,v<p$. It is a downward-closed subset in the product order, since both incoming legs reduce one coordinate by one. Thus it can be evaluated first by commuting disjoint gates. Its centre is on the middle bond of $2q$ letters and it uses $p$ letters on either side. The two remaining triangles $u\ge p$ and $v\ge p$ act wholly on different sides, since the bond coordinate $q+u-v$ is respectively above or below $q$. This gives (15). The singular-value bound follows by counting the gate factors with square roots weighted by one half, at most $q^2$.

**⟨1⟩4.** Put $Z=1\otimes C$ and let $M>0$ be any positive invertible word operator on this half. Suppose $A$ satisfies $\alpha Z\le A\le\beta Z$, $\alpha,\beta>0$. Then for positive $E$ on the first bundle,
$$
 \|(E^{1/2}\otimes1)M A M\|_2
       \ge\alpha\,\lambda_{\min}(M)^2\sqrt{\tau(E)}\ \|Z\|_2 .
                                                                    \tag{16}
$$

> **⟨2⟩1.** With $P=E\otimes 1$ and $U_0=Z^{1/2}MZ^{1/2}$ one has $\operatorname{tr}(P U_0^2)\ge\lambda_{\min}(M)^2\operatorname{tr}(P Z^2)$.
>
> **Proof.** $U_0\ge\lambda_{\min}(M)Z$. Pair with the positive $PZ$ and use trace Cauchy–Schwarz on $\operatorname{tr}(P Z U_0)$, since $P,Z$ commute.
>
> **⟨2⟩QED.** Pair $M A M$ with $PZ\ge0$. This gives at least $\alpha\operatorname{tr}(P U_0^2)$ by cyclicity. Cauchy–Schwarz bounds the same pairing above by $\|P^{1/2}M A M\|_2\sqrt{\operatorname{tr}(P Z^2)}$. Use $\operatorname{tr}(P Z^2)=\tau(E)\|Z\|_2^2$, with the zero case immediate.

**⟨1⟩QED.** Absorb the $D_q$ on all other pairs of the right half into $X_0$ by congruence in (14). This just changes $C$. Write $A$ for the resulting matrix and $N_0=L\otimes R$ on the first pair with identity elsewhere. The physical vector has matrix $Y_0=N_0 M_0 A M_0 N_0^*$. Put $P=E\otimes1$. In $\|P^{1/2}Y_0\|_2$ remove the final $N_0^*$ at cost $\sigma_{\min}(N_0)$ as a lower factor. Use $N_0^*P N_0\ge\sigma_{\min}(R)^2(L^* E L\otimes1)$, then (16) and $\tau(L^* E L)\ge\sigma_{\min}(L)^2\tau(E)$. Divide by $\|Y_0\|_2\le b^{q^2}\|N_0\|^2\|M_0\|^2\|Z\|_2$. Thus the ratio is at least $\kappa^{-q^2}\kappa(N_0)^{-2}\kappa(M_0)^{-2}\sqrt{\tau(E)}$. Square and use (15). Unit vectorisation computes exactly this ratio squared for the local expectation.

**Inputs for S6b.** A synthesis isometry on a fine ring has a missing local projection if a nonzero word projection $Q$ on $k$ consecutive sites kills its entire image. Use either the positive row of S6a, or a continuous Hamiltonian with a uniform lower bound on local probabilities of the form [PR103 §3 (5)](../branching-turn.md). For the latter assume the hypotheses of PR103 or its strict turn specialisation proved below.

**Output S6b.** A missing projection with fixed $k$ prevents convergence of the synthesis image to the full fine ground space in either setting. This includes any proper product of local isometric truncations followed by a unitary circuit of bounded light cone, even if its gates cross the block cuts. In particular with nonnegative predecessor energy it prevents the [PR95 §1 (1)](../refinement-energy.md) comparison with decaying losses for those synthesis maps. This remains true for $k\le(1-\epsilon)\log\log n/\log B_0$ on the PR103 schedule, where $B_0$ is its base. In the fixed-width row setting a polynomial upper bound $O(n^{-a})$, $a>0$, on the missing ground probability necessitates $k=\Omega(\sqrt{\log n})$ on the dyadically divisible sequence specified below. This tests a proposed *flat* synthesis and imposes no assertion that the isometry $X_A(C'_A)^{-1/2}$ is generally the raw $W$.

**⟨1⟩1.** For a literal symmetric site containing the unit and a Hermitian heat bond $T_0$ with $S(T_0)>0$, PR103's finite simplicity and short-word proof work with $B_0=8$.

> **⟨2⟩1.** $T_0=T_0^\vee$ and its left-centred version $T_0^\circ$ of PR103 §1 has $S(T_0^\circ+1)$ invertible.
>
> **Proof.** Use PR20 §1 step 4 and A24.1. The turn is $(1-p_0)S(T_0)+d p_0$, triangular with positive invertible diagonal blocks.
>
> **⟨2⟩2.** The two polynomial uses for the support and propagation in PR103 §§1–2 can be replaced by $p(T_0)=T_0$ and $p^\circ(T_0^\circ)=T_0^\circ+1$.
>
> **Proof.** In PR103 §1 step 3 / ⟨2⟩3 the cut map itself dominates a positive multiple of partial trace and padding since $S(T_0)>0$. In §1 step 4 / ⟨2⟩2 the necessary commutation is still available for the shifted centred bond, and ⟨2⟩1 gives the cancellation. In §2 step 4 / ⟨2⟩2 take $p(t)=t$, with both positive middle matrices now strictly positive. These are exactly the uses of the leading projections in the support and uniqueness proofs. All other terms in the cut sum and in the two squares are the same.
>
> **⟨2⟩QED.** In PR103 §3 steps 2–4 the degree bound is now one and the first cut map supplies the domination in step 4 / ⟨2⟩3. Thus (5) there holds with base $4(1+1)=8$. The joint minimum and strict finite simplicity used in §1 here follow from ⟨2⟩2. The open gain holds by S1 step 1 since an endpoint-only bond has zero complementary turn by A24.1, contrary to strictness.

**⟨1⟩2.** The squared distance of at least one fine ground vector from the image is at least $(c d^{-k})^{B_0^k}$ in the continuous setting, and at least $\kappa^{-6q^2}d^{-k}$ in the row setting if a tested $q$-block contains its support.

**Proof.** $Q$ is dominated by the complementary projection of the synthesis image. Its local trace is at least one before normalisation, and padding does not change its normalised trace. Apply PR103 §3 on a fine ground or (13). A product of proper local isometries has such a $Q$ on any truncated block. After a circuit, conjugate that projection by the circuit. By successive cancellation of gates outside the light cone this is still a nonzero word projection supported on the enlarged interval. It remains nonzero in the unit representation when the complement contains all simples by [PR20 §2 step 1](../cut-bonds.md).

**⟨1⟩3.** PR95 (1) with power $p$, error $\varepsilon_n$, and detail cost $\gamma n$ would bound the squared distance above by
$$
             \varepsilon_n/((1+\gamma n)^p-1)
$$
on every fine zero vector of unit norm.

**Proof.** On the zero-detail subspace the left operator before compression in PR95 (1) is at least one. On its orthogonal complement it is at least $(1+\gamma n)^p$ by predecessor nonnegativity. The zero-detail subspace lies in the analysis image, so its orthogonal projection compressed to the fine space is the synthesis image projection. Test the inequality on the indicated vector.

**⟨1⟩QED.** For growing $k$ in the stated PR103 range the lower bound is $n^{-o(1)}$, contradicting step 3. In the row setting take e.g. $n=n_0 2^j$ with fixed $n_0$, and $q$ the least power of two at least $k+1$, so $q\le2(k+1)$ and the placement fits by starting at most one site earlier. If $k$ is sufficiently small compared with $2^j$, then $2Nq=n$ with $N$ even and at least four. Otherwise the claimed width bound already holds. Step 2 and a polynomial upper bound force $6q^2\log\kappa+k\log d\ge a\log n-O(1)$. This gives the stated necessity. For a fixed local width one can take a fixed divisible subsequence of any full multiples schedule.

**The cut-crossing qualification.** In step 2 a local isometric truncation followed by local unitaries leaves a missing projection on the enlarged support. For the specific flat isometry of S4, $X_A(C'_A)^{-1/2}$ factors on the disjoint pairs of bundles because $D_A,J,C'_A$ all do so. If $Z$ is a proper subobject of $Y^q$, those pair isometries are proper. Hence this case is covered on supports of $2q$ fine sites before any further circuit. A general isometric tensor network with no bounded local projection annihilating the image is outside S6b. The estimates in S1–S3 exhibit the different regime of increasing width and increasing boundary dimension on a Hamiltonian. For exact tiling there is no projection loss at all, at the price of boundary dimension $d^q$ and its iterates.

## 7. A strictly positive heat fixed point with two low unit levels

**Inputs.** Take $F_0,W_0$ of S5 with $d>2$, on a literal symmetrically self-dual generating site containing the unit. This is available on every nontrivial input by allowing multiplicities. Take even fine size $M$. Use [PR24 §1](../cup-cylinders.md) with its [PR22](../hyperbolic-row.md) and [PR23](../massive-count.md) inputs. The following extension only needs the *scalar loop* conclusion of PR24.1. The simple-half-cell conclusion PR24.2 does not apply directly. The graph lift also appears in [PR119 E(b)](../clock/opus.md#6-theorem-e-the-canonical-balanced-rule-and-where-it-stops).

**Output S7.** The genuine square fixed point of S5 at $F_0$ has $S(\log F_0)>0$, yet the continuous Hamiltonian $-\sum_j(\log F_0)_j$ has a second unit level within $O(e^{-c M})$ of its minimum for some $c>0$. Thus the scaled gap in PR1 fails even with exact two-direction blocking and a positive turn for the logarithmic generator.

**⟨1⟩1.** There is a finite connected simple bipartite graph of Perron value $d$.

**Proof.** Put a copy of every simple on each side and $\dim\operatorname{Hom}(b,aY)$ edges between $a,b$. The simple dimensions give a positive eigenvector by tensor multiplicativity and rigidity. Choose an integer $k$ at least the maximum multiplicity. For each vertex make copies indexed modulo $k$, and for each pair with $m$ edges join copy $i$ to copies $i+s$ of its neighbour for $0\le s<m$. Lift the positive eigenvector unchanged on each fibre and take a connected component. This lift serves only the auxiliary graph hypothesis.

**⟨1⟩2.** In the cup expansion of $\exp(T\sum U_j)$ a torus diagram with $l$ contractible and $e$ essential curves has puncture trace $d^l m_z$ when $e=0$, with $m_z=\dim\operatorname{Hom}(Fz,1)$, and absolute trace at most $C d^{l+e}$ in general.

> **⟨2⟩1.** Each contractible curve removes a factor $d$ and the remaining curves when present are parallel copies of one primitive slope.
>
> **Proof.** Work in the one-category unoriented calculus of the common symmetric cup. A1–A2 and A52.1 step 1 allow local disk removal and moving the cut. For disjoint essential simple curves the annular-complement argument is [PR24.1 step 2](../cup-cylinders.md). The empty word has trace $m_z$. This uses the fine strand itself at both cuts. In particular there is no separate exterior-colour multiplicity here.
>
> **⟨2⟩QED.** For vertical curves the trace is $\dim\operatorname{Hom}(Fz,Y^e)\le d_z d^e$ by the simple dimensions. A horizontal shear can be concentrated into an empty horizontal band and carries the whole crossing word once around the spatial period. Its action is the full bend of A1 §2 item 4, a phase per puncture. A quarter turn acts by the unitary torus matrix of [A52 §1](../../turned-ring.md), [A78 §1](../../present-dimensions.md) and [L90 §1](../../coherent-loops.md). These operations and their inverses take any primitive slope to the vertical by the Euclidean algorithm. Thus the Euclidean norm of the finite trace vector is bounded independently of slope by $(\sum_z d_z^2)^{1/2}d^e$ after the contractible factors. Equivalently the rank-one estimate follows from [A47 §§1–3](../../torus-words.md) as in PR24.2 steps 1–2.

**⟨1⟩3.** For the unit, with the $f$ of PR22 §3, the trace divided by $e^{TMf}$ is $2+O(e^{-c M})$ for $T=M,2M,3M$.

**Proof.** Apply PR24.1 on the graph of step 1 to the ordered lists of bond indices with loop value $d$. It gives this total for the contractible-only lists and an exponentially small total for all other lists weighted by $d^{l+e}$. Use step 2 with $m_1=1$.

**⟨1⟩QED.** For the unit eigenvalues $\lambda_i$ of $\sum U_j$ set $x_i=e^{M(\lambda_i-M f)}$. Step 3 gives $\sum_i x_i(1-x_i)^2=O(e^{-c M})$. Entries at most $1/2$ have exponentially small total. The others have bounded count and differ exponentially little from one. The first moment forces exactly two such entries. Take logarithms and use $\log F_0=(\log(1+d)/d)U$ with S5. This says nothing about a uniform perturbation radius or the gap for a general nearby branching solution of (10).

## 8. A second family with spatial scale two and actual fusion branches

**Inputs.** Use $Y=1\oplus A$, write $v$ for the vacancy inclusion, $i=v\otimes v$, $p_v=vv^*$, $p_A=1-p_v$, $r=i+R$, $\rho=d_A$. Work with a symmetric $A$ without the unit and a real isometry $K:A\to AA$. For the exceptional order-two input below this condition is imposed before forgetting a finite grading. Write $H$ for the Hermitian identity hop between $A1$ and $1A$. Let
$$
 C=(K^*\otimes1)(1\otimes R):A\to AA,\qquad
 C'=(1\otimes K^*)(R\otimes1):A\to AA,
$$
and let $B$ be the sum of the two maps from $A1$ and $1A$ to $AA$ given by $C,C'$ respectively *and their adjoints*. Use the actual ordered splitting spaces. Fix $0<g<1/\sqrt 2$, and define $u=\sqrt{1-g^2}$, $b_*=\sqrt{1-2g^2}/g$, $h_*=2u/(g\sqrt\rho)$.

**Output S8.** For every sufficiently small $t>0$ there is an exactly turn-invariant face $F_t>0$ and one real isometry $W_t:Y\to YY$ such that
$$
                R_{2,W_t}(F_t)=\lambda_t F_t,\qquad \lambda_t>0 .
                                                                    \tag{17}
$$
With $\epsilon=t^2$ the entries of $F_t$ are analytic in $\epsilon$ at zero and in the decomposition $11,\ (A1\oplus1A),\ AA$ they have the form
$$
 F_t=
 \begin{pmatrix}
 1 & 0 & \epsilon R^*\\
 0 & \epsilon 1 + \epsilon^2 h_* H+O(\epsilon^3)&
                             \epsilon^2 b_* B_{12}+O(\epsilon^3)\\
 \epsilon R &\epsilon^2 b_* B_{21}+O(\epsilon^3)&
                             \epsilon^2(1+RR^*)+O(\epsilon^3)
 \end{pmatrix} .                                                     \tag{18}
$$
Here $B_{21}=(C,C')$ and $B_{12}=B_{21}^*$ refer to the one- and two-occupied components, with $11$ identified with the unit. This family uses a vacancy bias. It is a counterexample to selecting dynamics by (17), not a critical candidate.

**⟨1⟩1.** The inputs for $A,K$ can be arranged for every nontrivial input, including a branch with competing outcomes when the category is nonpointed.

> **⟨2⟩1.** If there are at least two distinct nonunit simples, every nonunit simple $a$ occurs in a product of two nonunit simples.
>
> **Proof.** For nonunit $x\ne a$ choose a summand $y$ of $\bar x a$. It is nonunit and $a\subset xy$ by rigidity. For only one nonunit simple $x$ of dimension above one, $x^2$ contains $x$ because its unit multiplicity is one and its dimension exceeds one.
>
> **⟨2⟩2.** One explicit choice in these cases uses $A=V\oplus\bar V$ with $V$ the sum of the nonunit simples, and paired cups as in PR61 §1 step 1.
>
> **Proof.** Choose an isometry $V\to VV$ separately on each simple by ⟨2⟩1 or its one-simple case. Add its bar-conjugate on $\bar V$ into $\bar V\bar V$. The ranges are orthogonal. Bending identifies an entry $x\to a\bar y$ of $K$ with an entry $a\to xy$ of $C$, an invertible linear or antilinear change of the indicated splitting spaces by the zigzags. For nonpointed data take $x$ noninvertible, $y=\bar x$ and $a\ne1$ a summand of $x\bar x$. Such $a$ exists and the pair has also the unit outcome. Select that entry, using the dual copy of the $y$ leg in the bend. The construction permits arbitrary initial channels and does not assume multiplicity one. On pointed inputs with more than two simples take a nontrivial product with nonunit output.
>
> **⟨2⟩QED.** If the only nonunit simple is invertible, use for this construction just pairs $(x,c)$, $c\in\mathbb Z_2$, with the original tensor and associators and addition of the auxiliary colour. Morphisms preserve the colour. This is a unitary fusion category by the original axioms and the group law. Apply ⟨2⟩1–2 to its three nonunit labels, selecting the product of the original nonunit in the two different colours into the coloured unit. Forget colour by direct sum on the original labels. This preserves all cup, operator and isometry equalities. There is now an occupied unit and the actual uncoloured ring uses the original category and its own punctures. No colour twist or sector-specific rule is imposed. The extra colour is a way to choose the finite coefficients in this example. The same duplication is unnecessary in many other cases, for instance $A=x$ for a symmetric simple with $x\subset x^2$ that generates.

**⟨1⟩2.** For $L=L^*$ near $g1_A$ define
$$
 W_L v=g i+u R/\sqrt{\rho},\qquad
 W_L|_A=(L\otimes v)+(v\otimes\bar L)
             +K(1-L^2-\bar L^2)^{1/2}.
                                                                    \tag{19}
$$
It is a real isometry, analytic in $L$.

**Proof.** The radical is positive definite near the specified point and bar-invariant, and the three summands on $A$ are orthogonal in placement. The vacuum is orthogonal by the absence of an occupied unit in the working category. Reality follows by reversal and $\bar K=K$. After forgetting a colour the same identities still hold.

**⟨1⟩3.** Put $D_t=p_v+t p_A$ and set $F=(D_t\otimes D_t)G(D_t\otimes D_t)$ with $G\in E$ normalised by $i^*G i=1$. Divide the four *external* factors $D_t$ out of $R_{2,W_L}(F)$ and normalise the resulting face by its $11$ entry. This produces a real-analytic map $\mathcal R_t(G,L)$ near
$$
                   t=0,\qquad G_0=1+rr^*-ii^*,\qquad L_0=g1_A .
$$

> **⟨2⟩1.** In this expression each internal edge carries $D_t^2$ and each side carries the replacement of $W_L$ in (19) by
> $$
> v\longmapsto g i+t^2 u R/\sqrt\rho,\qquad
> A\longmapsto L\otimes v+v\otimes\bar L+t K(1-L^2-\bar L^2)^{1/2}.
> $$
>
> **Proof.** For nonzero $t$ this is precisely $(D_t\otimes D_t)W_L D_t^{-1}$. On an internal edge two consecutive factors multiply. Reversal uses $D_t^\vee=D_t$, so the result remains in $E$. The displayed formulas extend across zero as polynomials in $t$ at fixed $G,L$. The vacuum normalisation at zero is $g^4$.
>
> **⟨2⟩2.** Fix the additional coordinate $G|_{A1\to A1}=1_A$. The vacuum entry and this coordinate fix every term with at most two occupied slots except the opposite-slot terms.
>
> **Proof.** A single occupied slot would carry a morphism between $1$ and $A$ and is zero. Adjacent pairs are the four rotated copies of a single block by the projection rule of PR61 §1 step 2. Arbitrary Hermitian choices of the block are allowed by turning the adjoint pair, using $S^2(X)=X^\vee$ and $S(X)^*=S^{-1}(X^*)$. The remaining slot patterns are disjoint by their orthogonal support projections.
>
> **⟨2⟩QED.** At $t=0$ all internal edges are vacant. The only possible boundary data of a fine corner are its zero and adjacent two-occupied entries. Consequently on the indicated affine slice $\mathcal R_0(G,L)$ is independent of every remaining entry of $G$. On the block $A1\to A1$ it equals $L^2/g^2$, from the two leftmost through legs at the left corner. At $L_0$ the two opposite-slot and all three-occupied terms vanish. With all four slots occupied, the only possibilities are the two disjoint adjacent pairings of coarse sides, with maps $1_{AA}$ and $RR^*$. Hence $\mathcal R_0(G,L_0)=G_0$. Positivity of $G_0$ follows by the Schur complement of its unit entry, leaving $1_{AA}$ and the two identity one-occupied blocks.

**⟨1⟩4.** There are analytic $G(t)$ in that affine slice and $L(t)$ near $L_0$ with $\mathcal R_t(G(t),L(t))=G(t)$.

**Proof.** In the adjacent coordinate of the fixed equation the derivative in $L$ is $2\,\delta L/g$ by step 3. In the remaining coordinates the derivative in the free entries of $G$ is minus the identity, and those entries have zero derivative in the first equation. Thus the derivative is invertible. Use S5 step 5. For $t>0$, set $W_t=W_{L(t)}$ and $F_t=(D_t\otimes D_t)G(t)(D_t\otimes D_t)$. This gives (17) with the vacuum normalisation as positive factor. $G(t)>0$ by continuity, so $F_t>0$. If $t$ changes sign, replace $G(t)$ by its conjugation on all four legs by $p_v-p_A$. In the diagram of step 3 / ⟨2⟩1 these signs cancel on internal edges, and on an occupied external side precisely the one-occupied placement is odd after also changing $t$ on the splitting term. Thus this conjugation gives the unique $G(-t)$ and $L(-t)=L(t)$. It follows that $F_t$ is even analytic in $t$.

**⟨1⟩5.** The first off-diagonal coefficients are those of (18).

> **⟨2⟩1.** In the divided-out face the $A1\to AA$ entry at order $t$ is $b_* C$, and $1A\to AA$ similarly gives $b_* C'$.
>
> **Proof.** At this order all interior edges remain vacant. The three occupied external sides require four occupied fine slots, with exactly one doubled side. In order around the perimeter of the square these three sides form a path, so only its middle side can be doubled. For $A1\to AA$ the lower left input goes straight through the left corner and the upper corner produces the pair $R$. At their common upper left side the adjoint of the split acts on the through leg and the nearest half of $R$. This is $(K^*\otimes1)(1\otimes R)$. The other three sides supply $g^3$ and the normalisation $g^{-4}$ gives $b_*$. The reversed reading gives $C'$. Changes in $G(t)$ at corners with both interior legs vacant have no effect by the two fixed coordinates.
>
> **⟨2⟩2.** For the opposite-side hop the order-$t^2$ coefficient in the divided-out face is $h_* H$.
>
> **Proof.** With all internal edges vacant, the two opposite occupied sides cannot connect directly. To spend two powers of $t$, use the pair part of one of the two vacant sides. Either choice yields a zigzag with factor $g^3 u/(g^4\sqrt{\rho})$ after normalisation. Using the split parts of both occupied sides instead leaves only half-pairs at the four corners and gives zero. With one occupied internal edge and no other positive powers of $t$, both its endpoint corners must use an adjacent external slot. For $G_0$ a slot opposite the internal edge has zero one-particle hop. The adjacent external slot at both ends belongs to the *same* coarse side, which cannot realise the requested opposite-side configuration. More explicitly the internal wire from the bottom gate to the left gate pairs at leading order only with incoming leg 2 and incoming leg 1 respectively in the four-letter formula (8). Rotation covers the other wires. This exhausts the possibilities.
>
> **⟨2⟩QED.** Insert the external factors back and use the even analyticity of step 4. The adjacent placements are fixed exactly by the affine slice. The leading four-occupied block is step 3.

**⟨1⟩QED.** Steps 1–5 give the stated fixed family and its oriented entries. Each chosen $t$ uses one and the same isometry on every side at every step. The construction picks the isometry along with the face.

## 9. Two massive readings and the logarithmic obstruction

**Inputs.** Use S8, with fixed small positive $t$. Distinguish the following three operations.

* The actual finite-width row is the positive $T$ of (9) with $F=F_t$ on $2N$ fine letters.
* The Euler choice of one local heat generator is $T_{\mathrm E}=F_t-1$. Its Euler step of width one is $F_t$. In the sum one can drop the scalar and use $F_t$ for the heat bond.
* The exact one-face logarithmic generator is $T_{\log}=\log F_t$. The width-one exponential is then exactly $F_t$ on a single bond.

Use even $N$ and the ordinary puncture traces of [PR10 T-A](../pressure.md) on pairs of letters. Put $m_z=\dim\operatorname{Hom}(Fz,1)$ for the original category.

**Output S9.** For the first two readings, at sufficiently small fixed $t>0$ the spectral band has ranks $m_z$. Specifically, relative to the common unit top, $m_z$ levels have deficits at most $C e^{-c N}/N$ in each puncture, and all others have deficits at least a constant $c'>0$ independent of large even $N$. The deficits are log-eigenvalue differences of the positive row in the first case, and unscaled energy differences in the second. Both thus fail the joint scaled gap. The Euler sum, after a scalar choice, has a strictly positive turned generator. The logarithmic generator fails even the **complementary** turn test for small positive $t$. No spectral conclusion for its sum is inferred from this failure.

**⟨1⟩1.** The vector $m$ satisfies the integer, turn and support conditions of [PR66 §1](../massive-certificate.md).

**Proof.** This is PR66 §4 step 1 with §2. The empty torus gives $Cm=m$, and the empty-word full bend gives trivial twist on its support. In particular $m_1=1$. The positive unit row gives $\sum_z d_z m_z=\dim\mathcal C>1$, so some other $m_z$ is positive.

**⟨1⟩2.** The Euler sum has the claimed band.

**Proof.** Use the unshifted heat bond $F_t$ with turn $F_t>0$. Centre it and pair as in S3b step 3, with one-letter blocks and zero internal term. This is the same sum and gives PR10 (R), also at $t=0$ by continuity. There the sum is the sum of commuting adjacent double-vacancy projections. Its top $2N$ has precisely the ranks $m_z$ and every remaining deficit is at least one, by simultaneous measurement of the individual vacancy projections. Fix one sufficiently large even $n$ and use $N=n,2n$. At the two times $s,2s$ the ordinary traces divided by $e^{2Ns}$ or $e^{4Ns}$ respectively converge to $m$ as $s\to\infty$ in this $t=0$ example. So do their turns. Both ratios in PR66 (2) tend to one, with the scalar factors cancelling. First fix $s$ with strict slack in that criterion. Then use continuity at these finitely many matrices for all sufficiently small $t>0$ and apply PR66.1.

**⟨1⟩3.** The positive row has the same band conclusion.

> **⟨2⟩1.** In PR66 §1 one may use traces of integer powers of the positive symmetric transfers in (9), with time restricted to positive integers, for the asserted spectral conclusion.
>
> **Proof.** For clarity check the inputs to that argument. The exact torus gives $G(N,s)=C F(N,s)=F(s,N)$ for the trace vectors by S4 step 4 and A52.1. The positive readings imply $F_z(N,s)\le d_z F_1(N,s)$ by the unit row and absolute-entry estimate of PR10 T-A step 3, in either reading. Sending the integer exponent to infinity gives the largest radius in the unit. Thus PR66 §1 step 1 holds immediately with $y(s)$ equal to the largest eigenvalue of the actual turned row at circumference $s$. For step 2 the numbers used in the interpolation are the normalised eigenvalues of that row to the power $n$, with no mesh limit. For step 3 use the normalised eigenvalues of the forward row to the power $s$. These two steps compare integer circumferences by real powers of nonnegative numbers. Steps 4–5 use only the exponents $s,2s,4s$ and the logarithmic slope at arbitrarily large integer time. Step 6 uses repeated doubling and circumference interpolation in $[n_j,2n_j)$, with $s_j$ still integer. This proves exactly the spectral statement with the top and levels replaced by logarithms of eigenvalues. All logarithms exist for $t>0$ by strictness.
>
> **⟨2⟩QED.** At $t=0$ the row is the all-vacancy projection with trace vector $m$ at every positive integer power. Fix both test sizes and a positive integer test time large enough for both readings. The PR66 comparisons hold with zero error at $t=0$ and hence with sufficiently small error at positive $t$. Apply ⟨2⟩1 using step 1.

**⟨1⟩4.** Write $P_j$ for the projections on $j$ occupied letters of a bond, $\ell=\log(1/\epsilon)$. In the full operator norm,
$$
 \log F_t=-\ell(P_1+2P_2)+\epsilon\ell
            \{2(R i^*+iR^*)+b_* B\}+O(\epsilon).                    \tag{20}
$$

> **⟨2⟩1.** The three eigenvalue groups have orders $1,\epsilon,\epsilon^2$ with the respective ordinary ranks of $P_0,P_1,P_2$ in each block.
>
> **Proof.** S8 gives a uniformly bounded positive $G(t)$ with uniformly bounded inverse. Thus $F_t$ lies in order between fixed positive multiples of $P_0+\epsilon P_1+\epsilon^2 P_2$. Apply min–max separately in every simple block.
>
> **⟨2⟩2.** The eigenvalues of the three groups divided by their respective orders are $1+O(\epsilon)$. Their first two spectral projections are
> $$
>      P_0+\epsilon(R i^*+iR^*)+O(\epsilon^2),
>      \qquad P_1+\epsilon b_* B+O(\epsilon^2).
> $$
>
> **Proof.** Write a normalised eigenvector as $(x_0,x_1,x_2)$ in (18), in its simple block. For the first group the second and third rows give $x_2=O(\epsilon)$ and $x_1=O(\epsilon^3)$, then the first row gives eigenvalue $1+O(\epsilon^2)$ and $x_2=\epsilon R x_0+O(\epsilon^2)$. For the middle group the first row gives $x_0=O(\epsilon)\|x_2\|$, and substitution in the last gives $x_2=O(\epsilon)$ by the middle eigenvalue lower bound. Now the second row gives eigenvalue $\epsilon+O(\epsilon^2)$ and the last gives $x_2=\epsilon b_* B_{21} x_1+O(\epsilon^2)$. These expansions of orthonormal eigenbases with the stated ranks give the projection formulas by summing their outer products. In the last group $x_0=-\epsilon R^*x_2+O(\epsilon^3)$ and $x_1=O(\epsilon)$ by the first two rows. In the last row the resulting $-\epsilon^2 RR^*x_2$ cancels the same positive term, giving eigenvalue $\epsilon^2+O(\epsilon^3)$.
>
> **⟨2⟩QED.** The logarithms differ from the three values $0,-\ell,-2\ell$ by $O(\epsilon)$. Use minus twice $\ell$ times the identity plus twice $\ell$ times the first spectral projection and $\ell$ times the second. The $O(\epsilon^2\ell)$ remainder fits the bound in (20).

**⟨1⟩5.** The compression of $S_Y(\log F_t)$ off $p_0=rr^*/d$ has a negative direction for all sufficiently small positive $t$.

**Proof.** The first term of (20) is a sum of endpoint terms and drops out by A24.1. The pair conversion turns to $P_1$ by the vacancy zigzags. $B$ has exactly one vacant slot, so its turn is a nonzero Hermitian off-diagonal map between the one- and two-occupied components, with no unit-channel block by S5's branching check. Thus this turn acts entirely off $p_0$. In the exceptional coloured construction the same conclusion follows first in the graded calculation and then on forgetting, since it is annihilation of the actual cup that is needed. The leading compressed term divided by $\epsilon\ell$ is $2P_1+b_* S_Y(B)$. It cannot be positive since its $P_2$ diagonal is zero but its $P_2$ row is nonzero. Its negative expectation on some fixed vector persists under the $O(1/\ell)$ error.

**⟨1⟩QED.** Steps 1–3 give the two spectral failures. For the Euler bond the scalar choice $F_t$ suffices for strict positivity, and $S_Y(1+s(F_t-1))=(1-s)rr^*+sF_t>0$ for $0<s\le1$. For the logarithmic reading step 5 and the infinitesimal test of A24 §5 show that the turned small-time exponential is not positive, even though its width-one face is fixed by the turn. No scalar shift can change step 5.

## 10. The Euler obstruction has an extensive fusion cost

**Inputs.** Take (18) on even $M=2N$ fine sites, with fixed microscopic bias $t>0$. For this section drop the Euler scalar. Write $L(x,y)$ for the heat sum of the same $F_t$ after multiplying the entire one-to-two block and its adjoint by $x$ and the entire vacancy hop and its adjoint by $y$. Leave all other blocks unchanged. The labels refer to the marked vacancy even after forgetting a colour. Use the joint maximum $\Lambda(x,y)$ in the original punctures.

**Output S10.** Uniformly for sufficiently large even $M$, $x,y\in[0,1]$,
$$
 \frac{\Lambda(x,y)-\Lambda(0,0)}M
           = \frac{\rho}{9}(x^2 b_*^2+y^2 h_*^2)\epsilon^6
              +O(\epsilon^7),\qquad \epsilon=t^2 .                    \tag{21}
$$
In particular deleting either type of transition alone costs a positive energy per site at small fixed bias. This is stronger than nonvanishing of the entries. It coexists with loss of the joint scaled gap by S9.

**⟨1⟩1.** The coefficients through degree six in ordinary perturbation theory for the simple unit top at $\epsilon=0$ give the joint top up to $O(M\epsilon^7)$ uniformly in $M$.

> **⟨2⟩1.** At $\epsilon=0$ the heat sum is $L_0=\sum_j (p_v)_j (p_v)_{j+1}$. Its deficit $M-L_0$ dominates the occupation number $\sum_j(p_A)_j$ by the simultaneous occupancy projections.
>
> **Proof.** Every occupied site breaks at least the link starting there. The all-vacancy range has one copy in the unit by the A1 definition and can have additional copies in other labels.
>
> **⟨2⟩2.** One can remove each successive coefficient's vacuum-creating and vacuum-annihilating parts by a local unitary conjugation modulo local terms annihilating the local vacuum on both sides.
>
> **Proof.** At order $j=1,\ldots,6$, decompose the coefficient into translates of finitely many Hermitian local words of bounded length. Subtract their scalar vacuum expectations. For each word take the column from the all-vacancy vector to every nonempty occupancy pattern on its support. Pad it on both ends by one vacant-site projection. On that padded support the column $C$ satisfies $[C,L_0]=k C$ where $k>0$ counts the links broken by the pattern, including those touching the two padded sites. Bonds going outside commute with the padding. Add $(-C+C^*)/k$ to a skew-adjoint generator $S_j$ for every such column and translate. Conjugation by $e^{\epsilon^j S_j}$ adds $[S_j,L_0]$ at order $j$, cancelling the padded columns and rows. The difference between padded and original columns annihilates the enlarged vacuum on both sides. All remaining words at this degree have the same property. Earlier degrees are unchanged.
>
> **⟨2⟩3.** The construction has size-independent local bounds and an $O(M\epsilon^7)$ total norm remainder.
>
> **Proof.** There are only six orders and each commutator of two sums can retain only overlapping intervals. At any fixed depth this gives a bounded number of translates per site of bounded norm and bounded support, by A1–A2 also across the seam. Take $M$ larger than twice the largest resulting support through the first omitted commutators. For the Taylor remainder of each unitary conjugation integrate its next nested commutator conjugated by the same unitary, which preserves the norm. The input analytic Taylor remainder of (18) has the same total bound by summing the bonds. All bounds are uniform on the compact $x,y$ range.
>
> **⟨2⟩QED.** A resulting nonscalar residual word killing the local vacuum on both sides is bounded in absolute quadratic form by its norm times the sum of the occupation projections on its support. Through order six their sum costs at most $C\epsilon(M-L_0)$ by ⟨2⟩1. For small $\epsilon$ the truncated conjugated sum has its joint maximum on the all-vacancy range, including the unit. The omitted error gives the asserted uniform remainder. For each fixed size the unit top is simple at zero and the six coefficients agree with its Taylor coefficients, e.g. by the scalar resolvent expansion in step 2.

**⟨1⟩2.** The first dependence on $x,y$ through degree six comes only from a four-step excursion out of the vacuum with degrees $1,2,2,1$.

> **⟨2⟩1.** In the unit copy put $P=|\Omega_0\rangle\langle\Omega_0|$ for the all-vacancy state and $Q=1-P$. With $V=L(x,y)-L_0$, the unit top at fixed size obeys, near $\epsilon=0$,
> $$
> \lambda=M+\langle \Omega_0,V\Omega_0\rangle+
>   \langle\Omega_0,V Q(\lambda- Q L(x,y) Q)^{-1}_{Q}Q V\Omega_0\rangle.
> $$
>
> **Proof.** Solve the complementary equation for the eigenvector with vacuum coefficient one. At zero the inverse exists on $Q$ by ⟨1⟩1. The scalar equation has derivative one in $\lambda$ after moving the right side to the left. S5 step 5 or the convergent finite resolvent series gives the Taylor expansion at fixed size.
>
> **⟨2⟩2.** Apart from the selected blocks, each link conserves the staggered occupation $\sum_j(-1)^j(p_A)_j$. A branch changes it by $\pm1$ and a hop by $\pm2$.
>
> **Proof.** The only other occupancy change in (18) creates or annihilates two neighbours and has staggered sum zero. This also applies at the even periodic seam. Each selection is between two definite marked patterns.
>
> **⟨2⟩QED.** The two exterior factors in the resolvent term require a pair creation and its adjoint, of degree one each. In the middle at least two selected transitions are necessary by ⟨2⟩2, and each costs degree at least two. At total degree six only two branches or two hops can cancel their staggered changes. Any scalar re-entry of $\lambda-M$ depending on $x,y$ would have to come from an earlier such term. Induction on degree in ⟨2⟩1 excludes it.

**⟨1⟩3.** The order-one pair state has a copy of $R$ at every adjacent pair with all other sites vacant. Its deficit is three. At order two the selected blocks send this state to two orthogonal types of pattern of deficit four.

> **⟨2⟩1.** The branch output on each consecutive triple is
> $$
>              2x b_* (1\otimes K^*\otimes1)(R\otimes R)
> $$
> on the three occupied sites.
>
> **Proof.** At the edge of a pair the single site can split left or right. For a fixed target triple the two initial pairs give $(C'\otimes1_A)R$ and $(1_A\otimes C)R$, with the evident unit identifications, both equal to the displayed common tensor before doubling. More explicitly the first starts with a vacancy followed by the pair, the second with the pair followed by a vacancy. A collapse inside the initial pair would leave a single occupied unit and vanishes by the working simple support, including before forgetting a colour. The squared norm of the common tensor is $\operatorname{tr}_{AA}(K K^*)=\rho$ by closing its two exterior legs.
>
> **⟨2⟩QED.** A hop gives a pair separated by a single vacancy, in two ways, with tensor $2y h_* R$ after omitting the vacancy. Each pattern is orthogonal to the others by its site projections. The local vacuum insertions give identical amplitudes across the periodic seam by the unit recut of A1. A consecutive triple and a pair separated by one vacancy both break four links, whereas an adjacent pair breaks three.

**⟨1⟩QED.** In the fourth-order resolvent product specified in step 2 the three inverses at zero contribute $1/3,1/4,1/3$ along these excursions. Sum the squared amplitudes of step 3 over all $M$ translates and divide by $M$. The result is (21) by step 1. Comparing $(1,1)$ with either deletion and using the variational bound also gives a positive lower bound on the mean selected heat term per site in any state of $o(M)$ mean deficit. The proof does not identify a propagating charged mode.

## 11. What remains of the proposed selection rule?

**A finite-width check.** Use S7 on a site $Y=1\oplus A$ with symmetric cup $r=i+R$, and write $A_o,A_e$ for sums of $U=rr^*$ over the two matchings. On the unit ring at every even $M\ge6$,
$$
 e^{s A_o/2}e^{s A_e}e^{s A_o/2}
              \quad\text{is not proportional to}\quad
 e^{s(A_o+A_e)}\qquad (s>0).
$$
This includes $s=\log(1+d)/d$, the exact self-dual face width.

**⟨1⟩1.** $[A_o,A_e]\ne0$ on this ring.

**Proof.** Apply both products to the all-vacancy state. Project on the pattern of one occupied pair on a given odd link. In $A_o A_e$ every even link contributes the vacuum coefficient one followed by creation of $R$ at that odd link. In $A_e A_o$ exactly two even links are lost because a cup projection across a single occupied end gives zero, and every disjoint even link retains that pair with coefficient one. No pair on a distinct link matches the required pattern. Thus the difference is twice the nonzero insertion of $R$.

**⟨1⟩QED.** The trace inequality proved in S1 step 2 / ⟨2⟩1 is strict here. At its first dyadic comparison the difference equals $\|XY-YX\|_2^2/2$ for $X=e^{s A_o/2}$ and $Y=e^{s A_e/2}$. These cannot commute since their Hermitian logarithms do not. Both operators in the displayed claim have equal positive determinant by multiplicativity, so proportionality would mean equality. The infinitesimal product limit still gives the prescribed summed Hamiltonian. This calculation rules out replacing the whole finite row by that exponential merely because the individual face is self-dual. It makes no claim that a general row logarithm has a specified range.

**A one-sided test for a return to the same Hamiltonian.** Under S1–S2 let $D_m=m(H_m-e_m)$ be the desired predecessor with the **original** fixed density, on a scheduled $m$. Let
$$
   \delta_{n,m}(V)
      =\max\left(0,\sup_{\|\xi\|=1}
                \frac{\langle\xi,(D_m-V^*D_nV)\xi\rangle}
                     {1+\langle V\xi,D_n V\xi\rangle}\right).
                                                                    \tag{22}
$$
This number is computable by finite Hermitian matrix inequalities and uses the joint spaces. The denominator is positive by S1. It is a one-sided comparison of compressed quadratic forms.

**Output S11.** For the open-energy maps of S1, the [PR95 §1](../refinement-energy.md) first-power comparison for the *original* density and a prescribed $V$ requires error at least $\delta_{n,m}(V)$. It is sufficient to take
$$
         (1+\delta_{n,m}(V))(1+C/q^2+\eta)-1 ,
                     \qquad \eta=Cn^2 e^{-c q},                     \tag{23}
$$
with $U,\gamma,\mathcal N$ of S2. Thus for these synthesis maps the discarded states introduce a controlled additive loss. The actual density comparison remains to be made.

**⟨1⟩1.** The lower bound holds for every analysis isometry with the prescribed zero-detail synthesis.

**Proof.** Compress the proposed first-power inequality by $V$. Since the zero-detail subspace is in the image of the analysis, the result is $1+D_m\le(1+\varepsilon)(1+V^*D_n V)$. Optimise the scalar inequality on vectors.

**⟨1⟩QED.** Conversely (22) gives this compressed inequality with $\varepsilon=\delta_{n,m}(V)$. Tensor with the detail identity, add the nonnegative detail cost on both sides, and enlarge its right coefficient to $1+\varepsilon$. Compress by $U$ and apply (2) with $V^*D_n V=D'_m+\Delta$. Since $D_n\ge0$, the resulting loss is bounded by (23).

**Open.** Neither smallness of (22) at all sizes nor the required base margins have been established. S11 addresses only the first-power spectral comparison. It does not control the full generator defect, a high moment on excited outputs, or preparation of physical products. A plausible next test is to choose the retained basis *inside* the low open-energy space to reduce (22), with small crossing unitaries allowed if their effect on (2) is estimated. A fixed real-space iteration needs an independent estimate deriving this comparison or an alternative cylinder comparison for its own choice of side maps. Simplicity at each size, real turns, nonzero hopping, extensive branching and exact finite-face fixedness can coexist with failure of the scaled joint gap. The short-window and spectral tests of [PR68 §§1–3](../neutral-reconstruction.md) still need their own proofs. In particular S4's exchange of axes gives no linear dispersion in a regime without charged survival, and the hypotheses of [A98 §§1–2](../../isotropic-scale.md) cannot be omitted. No universal selection for PR0 or PR1 is claimed.
