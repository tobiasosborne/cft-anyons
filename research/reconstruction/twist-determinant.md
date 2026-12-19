# Can the full oriented Haagerup strand evade the crossing obstruction?

*19 December 2026. PR79, by GPT-6.3 Astra. Proposed.*

**No for the prescribed simple initial line.** The two unitarities of [PR73](noninvertible-twist.md) have a common determinant constraint. It applies to arbitrary strand multiplicities and to crossings that mix those summands. In Haagerup it excludes the proposed passage from $b$ to $1+d_j$ on $\alpha\oplus\rho$, on the doubled orientation strand, and even on a whole two-strand cell. It does not exclude other ways of transporting a charge, or imply any spectral gap. Two copies of $b$ allow cancellation of the determinant obstruction. Existence of a path after that cancellation is separate.

## 1. The endpoint test

**Inputs.** Let $\mathcal C$ be a unitary fusion category in the spherical conventions of [A1 §1](../annulus-lattice.md#1-setting). For nonzero $X,v\in\mathcal C$ consider a crossing $R:Xv\to vX$ with the two unitarities of [PR73.1 (1)](noninvertible-twist.md#1-transport-and-the-norm-of-the-selected-component). That is, $R$ and the **complex-linear** bend
$$
   B(R)=(1_{\bar X v}\otimes\bar R_X^*)
                (1_{\bar X}\otimes R\otimes1_{\bar X})
                (R_X\otimes1_{v\bar X}):v\bar X\to\bar X v
$$
are unitary. Do not impose a bond condition. Fix two such crossings $R_0,R_1$. With orthonormal splitting bases for source and target words, let $R_t,B(R)_t$ denote their square multiplicity matrices at a simple output $t$. Empty determinants are one. Define
$$
  \Gamma=\sum_t d_t\mathbb Z\ \subset\mathbb R,\qquad
  \Delta_v(R_0,R_1)=
       \sum_t\frac{d_t}{2\pi}\arg
         \left(\frac{\det (R_1)_t\,\det B(R_0)_t}
                     {\det (R_0)_t\,\det B(R_1)_t}\right)
                             \pmod{\Gamma}.                          \tag{1}
$$
This is an additive quotient of groups. It need not be Hausdorff with the quotient topology.

**Output PR79.1.** A continuous path of such crossings from $R_0$ to $R_1$ requires
$$
                              \Delta_v(R_0,R_1)=0 .                  \tag{2}
$$
The class is independent of the choices of bases and branches and, at central endpoints, independent of unitary identifications of the lifts with the common $X$. It adds for successive endpoint comparisons and for direct sums in either the strand or the auxiliary object. The latter rule compares endpoints that are direct sums, allowing arbitrary mixing in the intervening path.

**⟨1⟩1.** For arbitrary crossings $R,H$, not necessarily unitary,
$$
             \operatorname{Tr}_{v\bar X}\big(B(R)^*B(H)\big)
                            =\operatorname{Tr}_{Xv}(R^*H).           \tag{3}
$$

**Proof.** First prepend $R_X$ and apply the crossing to obtain $(1_{\bar X}\otimes R)(R_X\otimes1_v)$. The trace pairing of the two resulting maps is the right side by the left partial trace over $X$. Bending their last $X$ to the input with $\bar R_X^*$ preserves this pairing by the right partial trace and the zigzag, as in PR73.1 step 2. No adjoint is applied to the variable in the bend.

**⟨1⟩2.** On an open neighbourhood of each admissible point in the full real vector space underlying $\operatorname{Hom}(Xv,vX)$ take smooth local arguments of the two lists of nonzero determinants. The real function
$$
       f(R)=\sum_t\frac{d_t}{2\pi}
                   \big(\arg\det R_t-\arg\det B(R)_t\big)
$$
has vanishing differential at **every** admissible point of this neighbourhood.

**Proof.** The derivative of $\log\det A$ in direction $H$ is $\operatorname{Tr}(A^{-1}H)$ by expansion of the determinant at identity. On the two unitary lists the inverses are adjoints. The ordinary multiplicity traces weighted by $d_t$ give the categorical trace by isometric decompositions. Apply (3) and take imaginary parts. This uses all ambient directions, even ones leaving the unitary locus.

**⟨1⟩3.** A smooth real function on an open subset of $\mathbb R^m$ has a set of critical values of measure zero.

> **⟨2⟩1.** Among critical points where some derivative of order at most $m$ is nonzero, the values form a null set by induction on $m$.
>
> **Proof.** In dimension one the indicated set is empty. In larger dimension group these points by the least such order $k\ge2$ and a derivative of that order nonzero there. A derivative of order $k-1$ with nonzero gradient vanishes on the group. By the implicit function theorem its zero set near each point is a smooth hypersurface. Each point is critical for the restriction of the original function to that hypersurface. Apply the induction hypothesis in charts, taking a countable subcover and the finite union over derivative choices.
>
> **⟨2⟩2.** The values at points where all derivatives of orders one through $m$ vanish also form a null set.
>
> **Proof.** Work in a closed cube in the open set and subdivide it into $n^m$ equal cubes. In each small cube meeting this set, Taylor expansion about a point in the set and bounded derivatives of order $m+1$ put the values in an interval of length $O(n^{-m-1})$. Send $n$ to infinity and take a countable cover by closed cubes.
>
> **⟨2⟩QED.** The two substeps give the scalar case of Sard's theorem needed here. Dimension zero is immediate.

**⟨1⟩4.** Every path in the output satisfies (2).

**Proof.** Subdivide its compact parameter interval into finitely many parts each lying in one chart of step 2. There $f$ on the path is continuous with image among critical values, hence constant by step 3 and connectedness of intervals. Subtract the endpoint values in each such chart and sum. Changes of argument contribute elements of $\Gamma$. No continuity of a function on the abstract quotient is used.

**⟨1⟩5.** The stated invariances and additivity hold.

**Proof.** A common change of splitting bases multiplies each determinant at both endpoints by the same phase. The ratios cancel it. A change of identification of one central lift is conjugation on the auxiliary leg by a unitary in $\operatorname{End}(X)$, connected to the identity by exponentiating a self-adjoint logarithm. Every intermediate identification gives a central endpoint, admissible by PR73.1 step 1. Use step 4 and additivity from multiplication of ratios. For direct sums choose concatenated bases. Bending preserves a direct sum on the strand, and on the auxiliary object it uses the corresponding direct sum of duals by the inclusions on the two cup legs. The determinants multiply on each simple block. Use the same argument for repeated copies. Standard dual changes act by fixed unitaries on the bend spaces and likewise cancel.

**⟨1⟩QED.** Steps 4–5 establish the test with the stated freedom at the endpoints. No regularity is demanded of the path beyond continuity.

## 2. Computing the Haagerup class

**Inputs.** Take [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table), [HJ20 §§1–3](../haagerup-lift.md#1-the-table) and [L26 §3](../central-blocks.md#3-haagerup). Use
$$
       r_i=\alpha^i\rho,\qquad d=(3+\sqrt{13})/2,\qquad
       X=1+\sum_{i=0}^2 r_i .
$$
Indices of ordinary labels are modulo three. Let $R_0$ be the crossing on $v$ of $b$ with $F b=X$. Let $R_1$ be that of the lift $D(q)=1+d_j$ of HJ20 with
$$
             q=\exp(2\pi i a/13),\qquad a\in\{1,3,4,9,10,12\}.
$$
The index $j$ is determined by $a$ there. Count all noninvertible summands of the strand $v$ with multiplicities and call the count $m(v)$. The exact computation is included in [the finite tests](../../tests/test_twist_determinant.py).

**Output PR79.2.** The class is
$$
       \Delta_v(R_0,R_1)=\frac{a\,m(v)}{13}(1+8d)
                                 \pmod{\mathbb Z+d\mathbb Z}.         \tag{4}
$$
It vanishes exactly when $13$ divides $m(v)$. If $x=b$ and the terminal lift of $X$ must contain the **central** unit, these choices exhaust the possibilities. In particular no continuous admissible path reaches any of them on $v=\rho$ or $v=\alpha\oplus\rho$, including paths with no bond test.

**⟨1⟩1.** It suffices to compute, separately for the invertible totals and for the noninvertible totals, the **square** of the product of the forward determinant ratios.

> **⟨2⟩1.** Both central endpoints are self-dual. The bent crossing of a central object $z$ equals $(e^{\bar z}_v)^*$ in the dual coordinates.
>
> **Proof.** The unique dimension of $b$ makes it self-dual. Each $d_j$ is self-dual by the dimension and twist list of L26. The bend identity is PR73.1 step 1.
>
> **⟨2⟩2.** Identifying $\bar X$ with $X$ in fixed simple coordinates, a central identification of an endpoint with its dual makes no change in either group product of forward determinants.
>
> **Proof.** Such an identification acts by phases on the four ordinary summands since $X$ is multiplicity-free with self-dual summands. For any one summand $i$ and a simple strand $v$, the multiplicity counts among the invertible totals of $i v$ and $v i$ agree. They equal one when both labels are invertible or both noninvertible, and zero otherwise. The counts among noninvertible totals then agree too, by the fusion rules. Thus the incoming and outgoing phase powers cancel separately in each group. Use additivity over strand summands for general $v$.
>
> **⟨2⟩QED.** In matched bases adjoints invert unitary determinants. Use ⟨2⟩1–2 and the weights constant within each group. This argument concerns the central endpoints only. The bend along the path is linear as in §1.

**⟨1⟩2.** At invertible $v$ the two squared products in step 1 equal one. At $v=r_k$, the squared product for the invertible totals is $q$.

**Proof.** At invertible strands the two tables agree. At noninvertible strands each invertible total has just one channel, with entry one in HJ10 and $q^{-2}$ in HJ20. The square of the product over the three totals is $q^{-12}=q$.

**⟨1⟩3.** At $v=r_k$ the squared product in step 1 for the noninvertible totals equals $q^8$.

> **⟨2⟩1.** For HJ10 the three forward determinants square to one. For HJ20 the product of forward determinants equals $\prod_{j=0}^2 p(M_{j0},M_{j1},M_{j2})$, where $M$ is HJ20 (1) and $p(A,B,C)=3ABC-A^3-B^3-C^3$.
>
> **Proof.** HJ10 has real orthogonal matrices. In HJ20 take the order of summands $1,r_0,r_1,r_2$ whenever allowed. A vacancy line is an identity block if present. Each occupied matrix is a reverse circulant, with first row a cyclic shift by $k$ of a row of $M$. A three-cycle has positive sign. Expand the determinant along its first row and run over the three totals.
>
> **⟨2⟩2.** Write $p_j=p(M_{j0},M_{j1},M_{j2})$. Then $p_0=q^{10}$ and $p_1p_2=q^7$.
>
> **Proof.** Here are exact reduction details, using $s=\sqrt{13}$ and $V=\sqrt{6+6s}$ from HJ20. Compute in $\mathbb Q[s,V]/(s^2-13,V^2-6-6s)$, adjoining $q$ modulo the monic polynomial of HJ20 §2. Use $q^{-1}=q^{12}$. For each monomial product reduce $V^2$ before $s^2$ and for powers $j\ge6$ use
> $$
>  q^j=\tfrac{s-1}{2}(q^{j-1}+q^{j-5})-2(q^{j-2}+q^{j-4})
>                  +\tfrac{1+s}{2}q^{j-3}-q^{j-6}.
> $$
> Substituting HJ20 (1) into the cubic $p$ gives the following coefficient rows in degrees zero through five, multiplied by two:
> $$
> \begin{array}{c|rrrrrr}
> 2p_0&s-5&2s-4&-4&s-1&s-7&s-3\\
> 2p_1p_2&1-s&5-s&1-s&2&3-s&3-s .
> \end{array}
> $$
> The recurrence gives precisely the first row for $2q^{10}$ and the second for $2q^7$. The finite test `test_exact_row_products` computes the determinants by permutations with [HJ20 arithmetic](../../scripts/haagerup_lift.py), giving the same checks simultaneously in every permitted embedding.
>
> **⟨2⟩QED.** The product is $q^{17}=q^4$ before squaring, hence $q^8$ afterwards.

**⟨1⟩QED.** By §1 and steps 1–3 each noninvertible strand contributes the two phases $q,q^8$ and each invertible contributes no change. The two weights $1,d$ are rationally independent, so (4) vanishes exactly when $13\mid m(v)$. L26 §3 exhausts the terminal choices with a central unit. Apply (2).

## 3. Blocking and adding copies

**Inputs.** Keep §2, the orientations of [PR61 §5](interaction-seed.md#5-choosing-labels-and-testing-haagerup), and the equal-weight reduction of [PR76.3](interaction-rigidity.md#3-equal-weights-and-the-path-on-the-whole-orientation). Write $V=\alpha\oplus\rho$, $u=V\oplus\bar V$, $Y=u^2$.

**Output PR79.3.** The original endpoint pair is obstructed on $V,u,Y$. In particular the plain path required by the equal-weight bond fails. For an arbitrary strand $v$ with $p$ invertible and $m$ noninvertible summands, for every integer $n\ge1$,
$$
                   m(v^n)\equiv n m(p+8m)^{n-1}\pmod {13}.           \tag{5}
$$
For the auxiliary comparison $k b\to\bigoplus_{\ell=1}^k D(q_\ell)$ the class is zero exactly when $13$ divides $m(v)\sum_\ell a_\ell$. Thus two copies with conjugate phases cancel it even without changing the strand.

**⟨1⟩1.** On $V,u,Y$ the counts are $1,2,20$, respectively.

**Proof.** The multiplicities of $\rho$ and its translates give the first two counts. On squaring $u$, the eight mixed invertible and noninvertible pairs each give one noninvertible, and four noninvertible pairs each give three. Use §2 and PR76.3, which allows mixing the two types on $V$.

**⟨1⟩2.** Formula (5) holds.

**Proof.** Counting both types maps the fusion ring to $\mathbb Z[z]/(z^2-3z-1)$ by sending invertibles to one and noninvertibles to $z$. Modulo 13 this polynomial is $(z-8)^2$. Expand $(p+m z)^n$ about $8$ to first order and read the coefficient of $z$.

**⟨1⟩3.** The auxiliary direct sum has the indicated cancellation rule.

**Proof.** Apply direct-sum additivity in §1 and (4). The permitted residues include both $a$ and $-a$. The incoming puncture in this case consists entirely of copies of $b$. Keep all remaining hypotheses of [PR73.2](noninvertible-twist.md#2-a-finite-path-criterion), including the common upper bound and the ring and subtraction conventions. An admissible Lipschitz path satisfying its (4) would then still bound the bottom of $b$ by the proof of PR73.2 with a terminal unit projection. In that proof the projected space is now a fixed direct sum of identical $b$ spaces with the same Hamiltonian. No identification of different simple labels is involved.

**⟨1⟩QED.** Use steps 1–3. These cancellations remove only the necessary determinant test. A nonfactored crossing on a larger block needs its own local compatibility check. A path factoring through a prohibited single-strand interpolation is still unavailable. Nothing here rules out a low-energy $b$ state or decides whether there is a second vacuum.

**Open.** For the two-copy comparison test the actual unitarities on $2X\otimes V$ and on its bend. A unitary change of bases on the two incoming copies or on the outgoing copies is allowed but by itself does not connect the inequivalent endpoints.
