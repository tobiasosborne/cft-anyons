# Referee questions for L18

*16 December 2026. Writer’s record for [L18](../net-search.md). Independent review below.*

Check the quantifier order, uniform finite tolerances, existence of witnesses without effective density and extraction over a real closed field. Try to produce spurious local limits by exploiting test vectors outside the label subspace. In the annular test the offset roots must be dropped only on fixed-energy ket labels. Check angular collars, rational arcs and normality in every sector.

## Independent review — 17 December 2026

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `PLAN.md`, the register rows, [L18](../net-search.md), [L21](../net-interpolation.md), [L15](../sparse-sweep.md), [L16](../net-matrices.md) with its review, [L17](../net-annulus.md), [L22](../net-factors.md) with its review, [L27 review](net-product.md), [L49](../chiral-realisation.md) with its review, [HJ4](../haagerup-annulus.md) §3 and its review, [HJ18](../haagerup-vector.md) §1, [tests/test_net_search.py](../../tests/test_net_search.py). No external source was needed. L18 cites none, and the facts used are Tarski–Seidenberg elimination with transfer to the real algebraic numbers, Kaplansky density, normality on bounded sets and the L16 references checked in its review.*

### Verdict

**Accept L18 conditionally** as a termination result. The conditions are L15 (reviewed), L16 and L17 (conditionally reviewed) and the stated hypothesis of computable matrix entries. Both directions hold: some witness passes at every step, and any sequence of passing witnesses yields L17 (1)–(2). I found no substantial flaw. I made three small repairs, listed below. There is no runtime or size bound, and the study claims none.

### Checks

1. **Decision problem (§2).**
   - All coefficients are algebraic. The shift phases $e^{2\pi i(h-t_X)/n}$ are roots of unity because $h-t_X\in\mathbb Z$, the thresholds and $c_I$ are rational, and target entries are rational approximations.
   - A contraction is described by nonnegativity of all principal minors of $1-B^*B$. The text says principal minors, and leading minors alone would not do.
   - Item 3 is $\exists v\,\forall C\,(\text{contraction}\Rightarrow\bigvee_{l\le l_I})$, a first-order sentence. The tolerance arithmetic is correct. A pass at threshold $\epsilon/2$ with target error below $\epsilon/8$ implies the true inequality below $\epsilon$. A true witness below $\epsilon/4$ passes. The vector error from entry error $\delta$ is at most $\delta\sqrt{M_X}$, so the stated $\delta<\epsilon/(16\max M_X)$ suffices.
   - The existence witnesses of §3 are real, not algebraic, and include exact equalities: isometry, shift and $T_X^*v=e_{X,i}$. Openness is therefore not available. Transfer from $\mathbb R$ to the real algebraic numbers still gives algebraic witnesses, since the formula has algebraic parameters. Either extraction route in the text is valid.
2. **Termination (§3).**
   - Take $M_X=\operatorname{rank}1_{[0,n]}(D_X)$. Then the target $T_XP_X\pi_X(b)e_i$ coincides with the L16 comparison, whose error $n^{-1}+\|(1-P)bPe_i\|$ tends to zero for each fixed tested vector.
   - For the upper test, the normalised exterior flag bra satisfies $T_X^*v=e_{X,i}$ exactly. I recomputed $\langle T_Xe_k,v\rangle=\delta_{ki}$ from orthogonality of flag positions and isometry of $E_{X,j}$. Its norm is $\sqrt{n/\#\mathrm{ext}}\le\sqrt{2/(1-|I|)}\le c_I$.
   - Any contraction $C$ on the cells meeting $I$ has tested entries **exactly** $\langle e_i,\pi_X(f_C)e_k\rangle$. Here $f_C$ is the compression of $C$ between empty slots, a contraction in $\bigotimes F_j\subset\mathcal A(I^+)$. The ket flag must sit at the bra's exterior position. $U_{X,j}$ intertwines on the complement of $C_j$, which contains the window. All of this I rechecked.
   - The tested entries ($i,k\le m$) live in a fixed finite-dimensional space independent of $n$, $d$ and $M_X$. A finite $\epsilon/4$ cover by entries of the list therefore exists with $l_I$ depending only on $(I^+,m)$. This is the step that removes the need for an effective rate. It is correct. Weak density of the list in each sector suffices, and it follows from strong-star density in the vacuum and normality.
3. **Soundness (§4).**
   - Lower tests converge on the basis, hence everywhere, by uniform boundedness.
   - Upper, coarse version. Only $\|v\|\le c_I$, exact $T_X^*v=e_{X,i}$, a common $l$ for all sectors and the norm bound $\|b_{I^+,l}\|\le1$ are used. Then $\pi_X(b_m)\to a_X$ weakly on bounded sets, $b_m\to a_0$ in the vacuum, and normality on a fixed larger arc gives $a_X=\pi_X(a_0)$. I also checked that no flag structure of the searched $T_X$ is used anywhere.
   - Annular version. Exterior mark and offset orthogonality hold for any data word, so they do not depend on $T_X$. The bra is a constant offset sum, and roots are dropped only on fixed-energy **kets**. There they are uniformly small by the exact shift equality, whatever $T_X$ is. The pairing $\langle\text{bra},\Lambda\eta\rangle\to\langle e_i,\eta\rangle$ is uniform given the norm bound on $v$. Outputs $a_X e_k$ are first approximated by fixed finite-energy vectors. The identity $\langle\text{bra},a_N\Lambda e_k\rangle=\langle v,C\,T_Xe_k\rangle+o(1)$ follows with $C$ the offset average.
   - Heat. L16 §6 and L17 (1) need only isometry, (3), complete grades and $M_X\to\infty$. Every passing sequence has these.

### Attempted falsifications

- **Spurious limits via test vectors outside the label subspace.** None. Any $v$ with $T_X^*v=e_{X,i}$ and bounded norm reproduces label coefficients on $T_X$-images. Leakage of $C_mT_Xe_k$ outside $T_X(H_X)$ is already excluded by L16 (1). A $T_X$ that encodes sectors nonlocally would let some local $C$ act as a sector detector on the first $m$ labels. Item 3 then needs a **contraction** $b\in\mathcal A(I^+)$ with nearly the same table. By the cost obstruction of L21 this fails as $m\to\infty$, so such witnesses cannot pass at all large steps.
- **Quantifier order.** Fixing $v$ before $C$ is stronger than soundness needs, because $\forall C\,\exists v$ suffices. It is harmless, since the existence proof supplies it. The load-bearing features are these: all contractions $C$; a common $l$ for every sector; a uniform norm bound on the continuum side; exact $T_X^*v=e_{X,i}$ with $\|v\|\le c_I$. The order $\exists l\,\forall C$ would in general be unsatisfiable. The finite bound $l\le l_I$ is needed only to make the test first-order. The original sentence "reversing the order of quantifiers would lose this argument" did not say which reversal it meant, so I repaired it.
- **Angular collars and rational arcs.** Each triple is retained once it enters. $J^+$ is fixed per triple, so the supports are compact. For an arbitrary arc $I$ with proper closure, rational $J\Subset J^+\Subset I$ and rational test arcs between a compact support and $I$ suffice.
- **Normality in every sector.** It is used on a fixed arc and on bounded sequences only. That is legitimate.

### Repairs made to the study

1. §4, complementary energy. The example $(n+\log\dim V+\cdots)^2$ is transcendental. I replaced it by the integer $(n+nd+1+\max\lceil h\rceil)^2$, which dominates it. This matches the choice already made in HJ4.
2. §4, upper inclusion. I added a route that avoids Haag duality and outer continuity: test on a rational arc strictly between the support and $I$.
3. §4, quantifiers. I made explicit which changes would break soundness, namely exchanging the roles of lattice and continuum or dropping the norm bound, with a pointer to L21. I also noted that choosing $v$ after $C$ would not break it.

I left the status header to the coordinator.

### Strongest objections and scope

- The input "computable matrix elements of a strong-star dense list in all sectors, with energy bases and integral $h-t_X$" already presupposes the continuum net and its sectors. The search selects lattice matrices but recognises nothing. The study says this.
- Only matrix **entries** are needed, not Hilbert-norm computability of vectors, because no products of listed operators are ever computed. L22 needs the stronger form.
- Existence uses Haag duality and localisers through L16. Soundness does not, after repair 2.
- For products with a signed momentum (L27), the shift equality must use the momentum $p$ with $p-t_X\in\mathbb Z$, and the cutoffs must use whole grades of the energy. The search otherwise transfers unchanged. That reading is recorded in the L27 review and is not written into L18 itself.

### What the dependents need

- **HJ4** uses the whole of L18 (§§2–4) for its claim that the coarse spin step is fixed by a terminating finite search, with no supplied split factor or localiser. It also needs the L16 inputs for the Haagerup net (external) and L19 entries. Its integer complementary energy agrees with repair 1. With this review, HJ4's effective reading rests on L16 and L17 (conditional reviews) and L19 and L20 (reviewed).
- **L49** needs nothing from L18. Its review already records that the triple enumeration is a plain countable enumeration.
- **L22–L25.** L22 takes only the §1 input conventions from L18: ordered energy bases, rational lifts with integral differences, and the enumeration of triples with collars. L22 needs strictly more, namely Hilbert-norm computability. L23–L25 do not use L18.
- **HJ18** does not use L18.

### Diagnostics

I ran `python3 -B -m unittest tests.test_net_search` (5 tests, OK) and did not run the full suite. The exterior-bra test there checks the flag identity of §3 in a toy. I wrote no new script. All checks above are by hand.
